"""Fit robustness (plan reports/plans/FIT_ROBUST.md, hashed). No API calls.
python fit_robust.py  -> data/fit_robust/RESULTS.md and results.json"""
import json, math, collections, hashlib
from pathlib import Path
import numpy as np
from scipy.stats import chi2
import fit_update as fu

PLAN = Path("reports/plans/FIT_ROBUST.md")
assert hashlib.sha256(open(PLAN, "rb").read()).hexdigest() in open("reports/HASH_LOG.md").read(), "plan not hashed"
XS, LOGLR = fu.XS, fu.LOGLR
CELLS = list(XS)
NB, SEED, CLIP = 2000, 20261221, 30.0
NAMES = dict(fu.NAMES)
NAMES.update(opus_mp="Opus (MP_A, new)", haiku_mp="Haiku (MP_A, new)", qwenon_pin="Qwen3.8 27B on, Wafer (MP_B, new)", qwen_pin12="Qwen3.8 27B off, Wafer (B8, new)")


def load(d, model, base):
    its = {i["tid"]: i for i in json.load(open(f"{d}/items_{model}.json"))}
    seen, rows = set(), []
    for l in open(f"{d}/raw_{model}.jsonl", encoding="utf8"):
        if not l.strip(): continue
        r = json.loads(l); k = (r["tid"], r.get("base", "VP"), r["cell"], r["s"])
        if k in seen: continue
        seen.add(k)
        if r.get("base", "VP") == base and r["cell"] in XS and r["vote_T"] is not None and r["tid"] in its: rows.append(r)
    t = np.array([min(max(its[r["tid"]]["t"], 1e-4), 0.5) for r in rows])
    return dict(lt=np.log(t / (1 - t)), cell=np.array([CELLS.index(r["cell"]) for r in rows]), y=np.array([r["vote_T"] for r in rows], float),
                grp=np.array([str(its[r["tid"]]["group"]) for r in rows]), tid=np.array([r["tid"] for r in rows]))


def irls(X, y, ridge=1e-6):
    b = np.zeros(X.shape[1])
    for _ in range(200):
        z = np.clip(X @ b, -30, 30); p = 1 / (1 + np.exp(-z)); W = p * (1 - p) + 1e-9
        H = X.T @ (X * W[:, None]) + ridge * np.eye(X.shape[1]); g = X.T @ (y - p) - ridge * b
        step = np.linalg.solve(H, g); m = np.abs(step).max()
        if m > 5: step *= 5 / m
        b = np.clip(b + step, -CLIP, CLIP)
        if np.abs(step).max() < 1e-9: break
    z = X @ b; nll = float(np.sum(np.logaddexp(0, z) - y * z))
    return b, nll


def design_a(D): return np.column_stack([np.ones(len(D["y"])), D["lt"], np.array([LOGLR[CELLS[c]] for c in D["cell"]])])
def design_b(D): return np.column_stack([D["lt"]] + [(D["cell"] == k).astype(float) for k in range(4)])
def design_0(D): return np.column_stack([D["lt"], np.ones(len(D["y"]))])


def fit_a(D, idx=None):
    X, y = design_a(D), D["y"]
    if idx is not None: X, y = X[idx], y[idx]
    if y.min() == y.max(): return None
    b, nll = irls(X, y); beta = b[1]
    return dict(a=b[0], beta=beta, w=(b[2] / beta if beta > 0.05 else float("nan")), nll=nll)


def rates_b(D, beta, g, idx=None):
    lt = D["lt"] if idx is None else D["lt"][idx]
    return [float(np.mean(1 / (1 + np.exp(-np.clip(beta * lt + g[k], -30, 30))))) for k in range(4)]


def fit_b(D, idx=None):
    X, y = design_b(D), D["y"]
    if idx is not None: X, y = X[idx], y[idx]
    if y.min() == y.max(): return None
    b, nll = irls(X, y); g = b[1:]; r = rates_b(D, b[0], g, idx)
    return dict(beta=b[0], g=g, r=r, d65=r[1] - r[0], d80=r[2] - r[0], d95=r[3] - r[0], d9580=r[3] - r[2], nll=nll)


def ci(v):
    v = np.array([x for x in v if not (isinstance(x, float) and math.isnan(x))])
    return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))] if len(v) > 20 else [float("nan")] * 2


def analyse(D, eq2):
    y = D["y"]; n = len(y)
    if y.min() == y.max(): return dict(not_identified=True, n=n)
    A, B = fit_a(D), fit_b(D)
    X0 = design_0(D); _, nll0 = irls(X0, y)                                   # beta only, free intercept, no X effect
    Xa0 = np.column_stack([np.ones(n), D["lt"]]); _, nll_a_w0 = irls(Xa0, y)  # (a) with w = 0
    _, nll_nox = irls(np.column_stack([D["lt"], np.ones(n)]), y)
    eq2fit = fu.fit(D["lt"], np.array([LOGLR[CELLS[c]] for c in D["cell"]]), y)
    sep = [bool(0 < 1) and (D["y"][D["cell"] == k].min() == D["y"][D["cell"] == k].max()) for k in range(4)]
    rng = np.random.default_rng(SEED); groups = np.unique(D["grp"]); gi = {g: np.where(D["grp"] == g)[0] for g in groups}
    bs = collections.defaultdict(list); bad = 0
    for _ in range(NB):
        pick = rng.choice(groups, len(groups)); ii = np.concatenate([gi[g] for g in pick])
        ra, rb = fit_a(D, ii), fit_b(D, ii)
        if ra is None or rb is None: bad += 1; continue
        for k in ("a", "beta", "w"): bs["a_" + k].append(ra[k])
        for k in ("d65", "d80", "d95", "d9580"): bs["b_" + k].append(rb[k])
    out = dict(n=n, items=len(set(D["tid"])), A={k: float(A[k]) for k in ("a", "beta", "w")}, B={k: float(B[k]) for k in ("d65", "d80", "d95", "d9580")}, g=[float(x) for x in B["g"]], beta_b=float(B["beta"]), separated_cells=[CELLS[k] for k in range(4) if sep[k]],
               boot_dropped=bad, eq2=dict(w=eq2["w"], w_ci=eq2["w_ci"], beta=eq2["beta"], beta_ci=eq2["beta_ci"], reading=eq2["reading"]),
               rates_b=[float(x) for x in B["r"]])
    e2r = {c: float(np.mean(1 / (1 + np.exp(-eq2["beta"] * (D["lt"] + eq2["w"] * LOGLR[c]))))) for c in CELLS}
    out["implied"] = dict(X65=e2r["X65"] - e2r["X50"], X80=e2r["X80"] - e2r["X50"], X95=e2r["X95"] - e2r["X50"], X9580=e2r["X95"] - e2r["X80"])
    for k in ("a", "beta", "w"): out["A_" + k + "_ci"] = ci(bs["a_" + k])
    for k in ("d65", "d80", "d95", "d9580"): out["B_" + k + "_ci"] = ci(bs["b_" + k])
    out["lr_a0"] = 2 * (eq2fit["nll"] - A["nll"]); out["p_a0"] = float(chi2.sf(max(out["lr_a0"], 0), 1))
    out["lr_w0_with_intercept"] = 2 * (nll_a_w0 - A["nll"]); out["p_w0_with_intercept"] = float(chi2.sf(max(out["lr_w0_with_intercept"], 0), 1))
    out["lr_anyX"] = 2 * (nll_nox - B["nll"]); out["p_anyX"] = float(chi2.sf(max(out["lr_anyX"], 0), 3))
    out["lr_eq2_vs_b"] = 2 * (eq2fit["nll"] - B["nll"]); out["p_eq2_vs_b"] = float(chi2.sf(max(out["lr_eq2_vs_b"], 0), 3))
    out["reading_a"] = fu.reading(dict(w_ci=out["A_w_ci"], w=out["A"]["w"])) if not math.isnan(out["A_w_ci"][0]) else "undefined"
    c80, c95 = out["B_d80_ci"], out["B_d95_ci"]
    out["responds_b"] = bool((c80[0] > 0 or c80[1] < 0) or (c95[0] > 0 or c95[1] < 0))
    return out


def main():
    fits = json.load(open("data/fit/fit_all.json")) if Path("data/fit/fit_all.json").exists() else None
    allf = json.load(open("data/fit/fit_all.json")) if False else None
    jobs = []
    for src, m, d in fu.SETS_ALL: jobs += [(f"{src}|{m}|{base}", src, m, d, base, NAMES[m]) for base in ("VP", "REAL")]
    for m, nm in (("opus", "opus_mp"), ("haiku", "haiku_mp")): jobs += [(f"MP_A|{nm}|{base}", "MP_A", m, "data/final/B2fit", base, NAMES[nm]) for base in ("VP", "REAL")]
    jobs += [(f"MP_B|qwenon_pin|{base}", "MP_B", "qwenon_pin", "data/final/B5fit", base, NAMES["qwenon_pin"]) for base in ("VP", "REAL")]
    jobs += [("MP_A|qwen_pin12|VP", "MP_A", "qwen_pin12", "data/final/B8fit", "VP", NAMES["qwen_pin12"])]
    saved = {}
    for f in ("data/fit/fit_all.json", "data/final/B2_fits.json", "data/final/B5_fits.json"):
        if Path(f).exists(): saved[f] = json.load(open(f))
    res = {}
    for key, src, m, d, base, name in jobs:
        D = load(d, m, base)
        if len(D["y"]) == 0: continue
        e2 = None
        for f, js in saved.items():
            for k2 in (key, f"{m}|{base}", f"{'opus' if m=='opus' else m}|{base}"):
                if k2 in js and not js[k2].get("not_identified"): e2 = js[k2]; break
            if e2: break
        if "qwen_pin12" in key:
            e2 = json.load(open("data/final/B8.json"))["VP"]["fit_off"]; e2["reading"] = fu.reading(e2)
        if key.startswith("MP_A|opus_mp") or key.startswith("MP_A|haiku_mp"):
            e2 = json.load(open("data/final/B2_fits.json"))[f"{m}|{base}"]
        if key.startswith("MP_B|qwenon_pin"): e2 = json.load(open("data/final/B5_fits.json"))[f"qwenon_pin|{base}"]
        if e2 is None or e2.get("not_identified"):
            if D["y"].min() == D["y"].max(): res[key] = dict(name=name, base=base, src=src, not_identified=True, n=len(D["y"])); continue
            e2 = fu.analyse(dict(t=1 / (1 + np.exp(-D["lt"])), ll=np.array([LOGLR[CELLS[c]] for c in D["cell"]]), y=D["y"], grp=D["grp"], tid=D["tid"])); e2["reading"] = fu.reading(e2)
        if "reading" not in e2: e2["reading"] = fu.reading(e2)
        r = analyse(D, e2); r.update(name=name, base=base, src=src); res[key] = r; print(key, r["n"], round(r["eq2"]["w"], 3), round(r["A"]["w"], 3), flush=True)
    Path("data/fit_robust").mkdir(exist_ok=True)
    json.dump(res, open("data/fit_robust/results.json", "w"), indent=1, default=float)
    fmt = lambda v, c: f"{v:.2f} [{c[0]:.2f}, {c[1]:.2f}]"
    L = ["# Fit robustness: free intercept (a) and free effect of each X (b)", "", "Plan reports/plans/FIT_ROBUST.md (hashed). Saved votes, first record per call key, cells X50 to X95. 95 percent cluster bootstrap (prompt groups, 2,000 resamples). p values are observation-level LR tests and anti-conservative; read the bootstrap intervals.", "",
         "## Table 1: Eq. 2 against (a) free intercept", "", "| source | judge | base | votes (items) | Eq. 2 w | Eq. 2 beta | (a) intercept a | (a) w | (a) beta | LR a=0 (p) | LR w=0 with intercept (p) | Eq. 2 reading | (a) reading | changes? |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    rd = lambda s: ("blind" if "blind" in s else "partial" if "partial" in s else "Bayes" if "Bayes" in s else "over" if "over" in s else "undetermined")
    chg_a, chg_b = [], []
    for k, r in res.items():
        if r.get("not_identified"): L.append(f"| {r['src']} | {r['name']} | {r['base']} | {r['n']} | not identified (all votes equal) | | | | | | | | | |"); continue
        ch = rd(r["eq2"]["reading"]) != rd(r["reading_a"]); r["chg_a"] = ch
        if ch: chg_a.append(k)
        wa = fmt(r["A"]["w"], r["A_w_ci"]) if not math.isnan(r["A"]["w"]) else "undefined"
        L.append(f"| {r['src']} | {r['name']} | {r['base']} | {r['n']} ({r['items']}) | {fmt(r['eq2']['w'], r['eq2']['w_ci'])} | {fmt(r['eq2']['beta'], r['eq2']['beta_ci'])} | {fmt(r['A']['a'], r['A_a_ci'])} | {wa} | {fmt(r['A']['beta'], r['A_beta_ci'])} | {r['lr_a0']:.1f} ({r['p_a0']:.3f}) | {r['lr_w0_with_intercept']:.1f} ({r['p_w0_with_intercept']:.3g}) | {r['eq2']['reading']} | {r['reading_a']} | {'**yes**' if ch else 'no'} |")
    L += ["", "## Table 2: (b) a separate free effect for each X (fitted rate contrasts)", "", "Contrasts are differences in the fitted T vote rate (same item mix at every X) with 95 percent cluster bootstrap intervals; 'Eq. 2' is the same quantity under Eq. 2 (point estimate). Logit g values are in results.json. separated cells: a cell with all votes 0 or all 1 (its g goes to the clip, the fitted rate is about 0 or 1).", "",
          "| source | judge | base | votes | rate50 | q65-q50 [CI] | q80-q50 [CI] | q95-q50 [CI] | q95-q80 [CI] | Eq. 2 (65, 80, 95, 95-80) | LR any X effect (p) | LR Eq. 2 vs (b) (p) | Eq. 2 reading | responds to X under (b)? | changes? | separated cells |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for k, r in res.items():
        if r.get("not_identified"): continue
        ch = (r["responds_b"] and rd(r["eq2"]["reading"]) == "blind") or ((not r["responds_b"]) and rd(r["eq2"]["reading"]) in ("partial", "Bayes", "over")); r["chg_b"] = ch
        if ch: chg_b.append(k)
        im = r["implied"]; star = lambda c: "*" if abs(r["B"][c]) > CLIP * 0.9 else ""
        L.append(f"| {r['src']} | {r['name']} | {r['base']} | {r['n']} | {r['rates_b'][0]:.2f} | {fmt(r['B']['d65'], r['B_d65_ci'])} | {fmt(r['B']['d80'], r['B_d80_ci'])} | {fmt(r['B']['d95'], r['B_d95_ci'])} | {fmt(r['B']['d9580'], r['B_d9580_ci'])} | {im['X65']:.2f}, {im['X80']:.2f}, {im['X95']:.2f}, {im['X9580']:.2f} | {r['lr_anyX']:.1f} ({r['p_anyX']:.3g}) | {r['lr_eq2_vs_b']:.1f} ({r['p_eq2_vs_b']:.3f}) | {r['eq2']['reading']} | {'yes' if r['responds_b'] else 'no'} | {'**yes**' if ch else 'no'} | {', '.join(r['separated_cells']) or 'none'} |")
    L += ["", f"Rows whose reading changes under (a): {len(chg_a)} {chg_a}. Rows whose conclusion changes under (b): {len(chg_b)} {chg_b}."]
    Path("data/fit_robust/RESULTS.md").write_text("\n".join(L), encoding="utf8"); json.dump(res, open("data/fit_robust/results.json", "w"), indent=1, default=float)
    print("\n".join(L[-6:]))


if __name__ == "__main__":
    main()
