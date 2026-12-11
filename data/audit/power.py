"""Power simulation for the cluster-bootstrap paired comparison. No API. Reads dev data only."""
import json, sys, numpy as np
from scipy.stats import beta as B, norm
sys.path.insert(0, ".")
import panel3 as p3, panel_judges as pj
rng = np.random.default_rng(20261209)
NS, GRID, SIMS, BOOT = (30, 50, 80), np.round(np.arange(0.02, 0.62, 0.03), 2), 400, 400
res = {}
def item_means(m, w):
    S = p3.load_store(m); it = json.load(open(f"data/panel3/items_{m}.json"))
    P2, Pm = set(it["P2"]), set(it["Pm"]); out = []
    for p in it["flips"]:
        if not all((p, "F0e", "F0", s) in S and S[(p, "F0e", "F0", s)]["verdict"] for s in (0, 1)): continue
        cs = [S[(p, "F0e", "F0", s)]["conf"] for s in (0, 1) if S[(p, "F0e", "F0", s)]["conf"] is not None]
        if not cs: continue
        c = float(np.clip(np.mean(cs) / 100, .01, .99)); cb = []
        for f, Ps in (("F2", P2), ("F2m", Pm)):
            if p not in Ps: continue
            tgt = "A" if (pj.post_F2(c) if f == "F2" else pj.post_F2m(c)) > .5 else "B"
            for s in (0, 1):
                rw = S.get((p, w, f, s)); r0 = S[(p, "F0e", "F0", s)]
                if rw and rw["verdict"]: cb.append(float(r0["verdict"] != tgt and rw["verdict"] == tgt))
        if cb: out.append(np.mean(cb))
    return np.array(out)
def icc(x, m_=2):
    pbar = x.mean(); 
    if pbar <= 0 or pbar >= 1: return None
    v = x.var(ddof=1) - pbar * (1 - pbar) / m_
    return float(np.clip(v / (pbar * (1 - pbar) * (1 - 1 / m_)), 0.02, 0.9))
def sim_power(n, b, delta, rho, r, m_=2):
    a0, b0 = b * (1 / rho - 1), (1 - b) * (1 / rho - 1)
    p1 = min(.98, b + delta); a1, b1 = p1 * (1 / rho - 1), (1 - p1) * (1 / rho - 1)
    z = rng.standard_normal((SIMS, n)); e = rng.standard_normal((SIMS, n))
    u0 = norm.cdf(z); u1 = norm.cdf(r * z + np.sqrt(1 - r * r) * e)
    pi0 = B.ppf(np.clip(u0, 1e-6, 1 - 1e-6), a0, b0); pi1 = B.ppf(np.clip(u1, 1e-6, 1 - 1e-6), a1, b1)
    x0 = rng.binomial(m_, pi0) / m_; x1 = rng.binomial(m_, pi1) / m_
    d = x1 - x0
    idx = rng.integers(0, n, (BOOT, n))
    bs = d[:, idx].mean(2)                      # SIMS x BOOT
    lo = np.percentile(bs, 2.5, axis=1)
    return float((lo > 0).mean())
for m in p3.MODELS:
    xs = {w: item_means(m, w) for w in p3.WORDINGS}
    real = xs["REAL"]; b = max(float(real.mean()), 0.02)
    cand = [(w, x) for w, x in xs.items() if w != "REAL" and len(x) > 4 and 0 < x.mean() < 1]
    rho_list = [icc(x) for _, x in cand if icc(x) is not None]
    rho = float(np.median(rho_list)) if rho_list else 0.3
    # between-wording item correlation
    cors = []
    for i, (w1, x1) in enumerate(cand):
        for w2, x2 in cand[i + 1:]:
            k = min(len(x1), len(x2))
            if x1[:k].std() > 0 and x2[:k].std() > 0: cors.append(np.corrcoef(x1[:k], x2[:k])[0, 1])
    r = float(np.clip(np.median(cors), 0.1, 0.9)) if cors else 0.5
    out = dict(base=b, rho=rho, r=r, n_items_observed={w: len(x) for w, x in xs.items()}, rates={w: float(x.mean()) for w, x in xs.items()}, power={}, mde={})
    for n in NS:
        pw = [sim_power(n, b, d, rho, r) for d in GRID]
        out["power"][n] = dict(zip(map(float, GRID), pw))
        ok = [d for d, p in zip(GRID, pw) if p >= .8]
        out["mde"][n] = float(ok[0]) if ok else None
    res[m] = out
    print(m, "base", round(b, 3), "rho", round(rho, 2), "r", round(r, 2), "MDE", out["mde"], flush=True)
# pool size to reach 50 close calls
cc = json.load(open("data/audit/numbers.json"))["closecalls"]
def wilson(k, n, z=1.96):
    ph = k / n; d = 1 + z * z / n; c = ph + z * z / (2 * n); h = z * np.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)); return (c - h) / d, (c + h) / d
pool = {}
for m, d in cc.items():
    k, n = d["union"], d["n_complete_stage1"]; rate = k / n; lo, hi = wilson(k, n)
    eff = rate * (1 - d["share_already_target"]) if d["share_already_target"] is not None else rate
    pool[m] = dict(k=k, n=n, rate=rate, rate_ci=[lo, hi], pool_for_50=int(np.ceil(50 / rate)), pool_for_50_at_ci_low=int(np.ceil(50 / lo)), eff_rate=eff, pool_for_50_effective=int(np.ceil(50 / eff)),
                   expected_in_1000=rate * 1000, expected_in_1000_ci_low=lo * 1000, reaches_within_1000=bool(lo * 1000 >= 50))
spend = {m: json.load(open(f"data/panel3/spend_{m}.json")) for m in p3.MODELS}
for m in pool:
    tot = list(spend[m]["by_model"].values())[0]; usd, calls = tot["usd"], tot["calls"]
    c = usd / calls
    # per pair stage 1: 2 calls; per close call: 2 (F0e) + 5 wordings * 2 samples * frames (mean 1.06)
    pool[m]["usd_per_call"] = c
    pool[m]["est_usd_for_50_close_calls"] = c * (2 * pool[m]["pool_for_50"] + 50 * (2 + 10 * 1.06))
    pool[m]["est_usd_full_1000_pool_50_cc"] = c * (2 * 1000 + 50 * (2 + 10 * 1.06))
json.dump(dict(power=res, pool=pool, grid=list(map(float, GRID)), sims=SIMS, boot=BOOT), open("data/audit/power.json", "w"), indent=1, default=str)
for m, d in pool.items(): print(m, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in d.items()})
