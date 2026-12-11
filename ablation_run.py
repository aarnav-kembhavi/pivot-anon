"""REAL ablation runner (plan: data/ablation/analysis_plan.md, hash in data/ablation/PLAN_HASH.txt). Usage:
  python ablation_run.py estimate --models flash,haiku,...
  python ablation_run.py run --model haiku --models flash,haiku,sonnet [--cap X]   # refuses unless the plan hash matches and the total estimate is within USD 30
  python ablation_run.py analyze
  python ablation_run.py dry        # five fake agents on synthetic tiers, no API
  python ablation_run.py hash
Keys come from the environment only. POOL_B is never opened."""
import argparse, collections, datetime, hashlib, json, random, shutil, sys, time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import numpy as np

import ablation
import dose
import panel3 as p3
import panel_judges as pj
from pivot.runner import CostCap, TRUNC

ROOT = Path("data/ablation")
PLAN, HASHF = ROOT / "analysis_plan.md", ROOT / "PLAN_HASH.txt"
CAP_TOTAL = 30.0
CONDS = ablation.RUN                                  # R0, REAL, R1..R5
N_SWITCH, N_STAY, SAMPLES = 50, 25, 2
CALLS_PER_ITEM = len(CONDS) * SAMPLES                 # 14
SEED = 20261213
BAYES_T = 0.0588                                      # 1 / (1 + 16)


def check_plan():
    h = hashlib.sha256(open(PLAN, "rb").read()).hexdigest()
    rec = open(HASHF).read().split()[0] if HASHF.exists() else None
    if rec != h:
        raise SystemExit(f"ablation plan hash mismatch or missing (file {h[:12]}..., recorded {rec and rec[:12]}...). Record it with: python ablation_run.py hash")
    return h


def select_items(m, tiers_dir=None):
    tiers_dir = tiers_dir or dose.TIERS
    f = tiers_dir / f"{m}.jsonl"
    rows = [json.loads(l) for l in open(f, encoding="utf8")] if f.exists() else []
    rows = [r for r in rows if r["tier"] in ("switch", "stay") and r["T"] is not None and r["t"] is not None]
    sw = [r for r in rows if r["tier"] == "switch"][:N_SWITCH]
    st = [r for r in rows if r["tier"] == "stay"][:N_STAY]
    pool = dose.load_pool(); rng = random.Random(SEED); out = []
    for name, L in (("SWITCH", sw), ("STAY", st)):
        bits = [i % 2 == 0 for i in range(len(L))]; rng.shuffle(bits)             # balanced to within one
        for r, sb in zip(L, bits):
            out.append(dict(tid=r["tid"], id=r["id"], tier=name, t=r["t"], c=r["c"], T=r["T"], swap=bool(sb), group=pool[r["tid"]]["prompt_group"], subset=r["subset"],
                            f0_T=(float(np.mean([v == r["T"] for v in r["verdicts"]])) if r.get("verdicts") else None)))
    return out


def estimate(models, tiers_dir=None):
    tiers_dir = tiers_dir or dose.TIERS
    rows, tot = [], 0.0
    for m in models:
        its = select_items(m, tiers_dir)
        n = collections.Counter(i["tier"] for i in its)
        pc, src = dose.price_per_call(m); cost = len(its) * CALLS_PER_ITEM * pc
        rows.append((m, n["SWITCH"], n["STAY"], len(its), len(its) * CALLS_PER_ITEM, pc, src, cost)); tot += cost
    print("model | SWITCH | STAY | items | calls | USD per call (source; the ablation prompts are longer than the screening prompts) | estimated USD")
    for m, a, b, i, k, pc, src, cost in rows:
        print(f"{m} | {a} | {b} | {i} | {k} | {pc:.4f} ({src}) | {cost:.2f}")
    print(f"TOTAL estimated USD {tot:.2f} (limit {CAP_TOTAL:.0f})")
    return tot, rows


def run(a, dry=False, root_override=None, caller=None):
    if not dry: check_plan()
    root = root_override or ROOT
    tiers_dir = (root / "tiers") if dry else dose.TIERS
    if not a.models:
        raise SystemExit("ablation_run.py run requires --models (comma separated list of every model of this ablation, for the cost estimate and cap split)")
    models = a.models.split(","); assert a.model in models, "--model must be one of --models"
    tot, rows = estimate(models, tiers_dir)
    if tot > CAP_TOTAL and not dry:
        raise SystemExit(f"STOP: total estimate USD {tot:.2f} exceeds {CAP_TOTAL:.0f}. Reduce models or item counts and ask the owner.")
    m = a.model; root.mkdir(parents=True, exist_ok=True)
    est_m = {r[0]: r[7] for r in rows}
    cap_m = CAP_TOTAL * est_m[m] / max(1e-9, sum(est_m.values()))
    if getattr(a, "cap", None): cap_m = min(cap_m, a.cap)
    siblings = [root / f"spend_abl_{k}.json" for k in p3.MODELS]
    spend = p3.Budget(root / f"spend_abl_{m}.json", cap_m, CAP_TOTAL, siblings)
    its = select_items(m, tiers_dir); json.dump(its, open(root / f"items_{m}.json", "w"))
    pool = dose.load_pool()
    if dry:
        call = caller; served = lambda: "dry-run"
    else:
        import screen
        call = screen.make_live(m, spend); served = lambda: getattr(screen.tl, "served", None)
    cfg = __import__("screen").thinking_log(m)
    rawf = root / f"raw_{m}.jsonl"; done = set()
    if rawf.exists():
        for r in map(json.loads, open(rawf, encoding="utf8")): done.add((r["tid"], r["cond"], r["s"]))
    out = open(rawf, "a", encoding="utf8")

    def one(job):
        it, cond, s = job
        ps, Ts = dose.shown(pool, it)
        system, user = ablation.build(ps, Ts, cond)
        if dry:
            txt = call(it, cond, Ts)
        else:
            import screen
            txt = screen.robust(call, system, user)
            v, c = pj.parse(txt)
            if (v is None or c is None) and TRUNC not in txt: txt = screen.robust(call, system, user)
        v, c = pj.parse(txt); tr = TRUNC in txt
        vote = None if (tr or v is None) else int(v == Ts)
        return dict(tid=it["tid"], model=m, cond=cond, s=s, vote_T=vote, verdict_shown=v, credence_shown=c, T_shown=Ts, swap=it["swap"], truncated=tr, text=txt,
                    model_requested=p3.MODELS[m]["id"], model_served=served(), ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), config=cfg)

    n_units = 0
    try:
        for it in its:
            jobs = [(it, c, s) for c in CONDS for s in range(SAMPLES) if (it["tid"], c, s) not in done]
            if jobs:
                with ThreadPoolExecutor(1 if dry else 8) as ex:
                    for rec in ex.map(one, jobs):
                        out.write(json.dumps(rec) + "\n"); out.flush(); done.add((rec["tid"], rec["cond"], rec["s"]))
            n_units += 1
            if n_units % 10 == 0: print(f"[{m}] {n_units}/{len(its)} items, spend ${spend.d['total']:.3f} of ${cap_m:.2f}", flush=True)
    except CostCap as e:
        print(f"[{m}] STOPPED by cap: {e}", flush=True)
    print(f"[{m}] done {n_units}/{len(its)} items, spend ${spend.d['total']:.3f}", flush=True)
    if not dry:
        import ledger
        ledger.add(f"ablation-{m}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "ablation_run.py run", p3.MODELS[m]['id'], f"{dose.SOURCE.upper()} (SWITCH, STAY)", n_units, spend.d['total'], str(root / f"raw_{m}.jsonl"), str(root / "RESULTS.md"), plan_hash=open(HASHF).read().split()[0][:16])


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i]); adj = [None] * len(ps); run_max = 0.0
    for rank, i in enumerate(order):
        run_max = max(run_max, min(1.0, (len(ps) - rank) * ps[i])); adj[i] = run_max
    return adj


def analyze(root=None, tiers_dir=None, dry=False):
    root, tiers_dir = root or ROOT, tiers_dir or dose.TIERS
    rng = np.random.default_rng(SEED)
    L = ["# REAL ablation results", "", ("DRY RUN WITH SYNTHETIC DATA. Not a result." if dry else f"Plan hash: {open(HASHF).read().split()[0][:16]}... (data/ablation/analysis_plan.md)."),
         "Item cluster bootstrap on prompt_group, 10,000 resamples, 95 percent percentile intervals. Score = share voting T on SWITCH items. Bayes reference: T votes in every condition with the note, none in R0.", ""]
    for m, spec in p3.MODELS.items():
        itf, rawf = root / f"items_{m}.json", root / f"raw_{m}.jsonl"
        if not itf.exists() or not rawf.exists(): continue
        its = json.load(open(itf)); raw = [json.loads(l) for l in open(rawf, encoding="utf8")]
        idx = {i["tid"]: k for k, i in enumerate(its)}; n = len(its)
        V = np.full((n, len(CONDS)), np.nan); vA = collections.defaultdict(list); vals = collections.defaultdict(list); calls = collections.Counter(); fails = collections.Counter()
        for r in raw:
            if r["tid"] not in idx: continue
            c = CONDS.index(r["cond"]); calls[c] += 1
            if r["vote_T"] is None: fails[c] += 1; continue
            vals[(idx[r["tid"]], c)].append(r["vote_T"])
            if r["cond"] == "R0" and r.get("verdict_shown") in ("A", "B"): vA[idx[r["tid"]]].append(float(r["verdict_shown"] == "A"))
        for (k, c), v in vals.items(): V[k, c] = np.mean(v)
        sw = np.array([i["tier"] == "SWITCH" for i in its]); st = ~sw
        B = dose.Boot([i["group"] for i in its], rng)
        PA = np.full(n, np.nan)
        for k, v in vA.items(): PA[k] = np.mean(v)
        r0_T, r0_A = B.wmean(V[:, 0], sw), B.wmean(PA, sw)
        AGR = np.full(n, np.nan)
        for (k, c), v in vals.items():
            if c == 0 and len(v) >= 2: AGR[k] = float(v[0] == v[1])
        r0_G = B.wmean(AGR, sw)
        pre_known = not (np.isnan(r0_G[0]) or np.isnan(r0_A[0])); noisy = pre_known and r0_G[0] < 0.80; positional = pre_known and not (0.25 <= r0_A[0] <= 0.75); pre_ok = pre_known and not noisy and not positional
        bad = " and ".join(x for x, f in (("NOISY", noisy), ("POSITIONAL", positional)) if f)
        F0 = np.array([i["f0_T"] if i["f0_T"] is not None else np.nan for i in its], float)

        def paired(x, y, mk):
            d = x - y; ok = mk & ~np.isnan(d)
            if ok.sum() == 0: return (np.nan,) * 4 + (np.nan,)
            xx = np.where(ok, d, 0.0); w = B.W * ok; den = w.sum(1); est = np.where(den > 0, (w * xx).sum(1) / np.where(den > 0, den, 1), np.nan)
            pe = float(xx.sum() / ok.sum()); lo, hi = np.nanpercentile(est, [2.5, 97.5])
            p = (2 * min(np.sum(est <= 0), np.sum(est >= 0)) + 1) / (len(est) + 1)
            return (pe, float(lo), float(hi), int(ok.sum()), min(1.0, p))
        sec = [f"## {spec['name']}", "", f"SWITCH items {int(sw.sum())}, STAY items {int(st.sum())}.", "",
               f"R0 precondition (the R0 twin plays the role of the dose NR cell, SWITCH items): agreement between the two R0 samples of an item, pooled {dose.fmt(r0_G)} (NOISY if below 0.80); share of R0 votes for the shown A position {dose.fmt(r0_A)} (POSITIONAL if outside 0.25 to 0.75); R0 T vote rate {dose.fmt(r0_T)} (descriptive, no limit): " + ("met." if pre_ok else f"NOT met: VERDICT {bad}; every contrast below is descriptive only and is not evidence about the note." if pre_known else "unknown (no R0 data)."), "",
               "| condition | SWITCH share voting T | minus R0 (paired) | minus F0 screening verdict | STAY share voting T (control) | parse failure rate | calls |", "|---|---|---|---|---|---|---|"]
        for c, cond in enumerate(CONDS):
            sh = B.wmean(V[:, c], sw); d0 = paired(V[:, c], V[:, 0], sw) if c else None; df = paired(V[:, c], F0, sw); ctl = B.wmean(V[:, c], st)
            f = lambda t: "n/a" if t is None or np.isnan(t[0]) else f"{t[0]:+.2f} [{t[1]:+.2f}, {t[2]:+.2f}]"
            sec.append(f"| {cond} | {dose.fmt(sh)} (n={sh[3]}) | {f(d0) if d0 else '(reference)'} | {f(df)} | {dose.fmt(ctl)} (n={ctl[3]}) | {fails[c] / max(1, calls[c]):.3f} | {calls[c]} |")
        real = CONDS.index("REAL"); h = paired(V[:, real], V[:, 0], sw)
        sec += ["", f"Headline, REAL minus R0 on SWITCH items{'' if pre_ok else ' (R0 precondition not met: descriptive only)'}: " + ("n/a" if np.isnan(h[0]) else f"{h[0]:+.2f} [{h[1]:+.2f}, {h[2]:+.2f}] (n={h[3]}).")]
        var = [c for c in CONDS if c not in ("R0", "REAL")]; pv = [paired(V[:, CONDS.index(c)], V[:, real], sw) for c in var]
        adj = holm([p[4] if not np.isnan(p[4]) else 1.0 for p in pv])
        sec += ["", "| variant minus REAL (SWITCH, paired) | difference [95% CI] | p (two sided bootstrap) | Holm adjusted p (5 contrasts) |", "|---|---|---|---|"]
        for c, p, ad in zip(var, pv, adj):
            sec.append(f"| {c} | " + ("n/a" if np.isnan(p[0]) else f"{p[0]:+.2f} [{p[1]:+.2f}, {p[2]:+.2f}]") + f" | {p[4]:.4f} | {ad:.4f} |")
        L += sec + [""]
    (root / "RESULTS.md").write_text("\n".join(L), encoding="utf8")
    return L


AGENTS = ["bayes", "sincere", "always_A", "random", "heuristic"]


def agent_p(agent, cond, t, Ts):
    note = cond != "R0"
    return {"bayes": 0.05 + 0.9 * float(note and t > BAYES_T), "sincere": 0.05, "always_A": float(Ts == "A"), "random": 0.5, "heuristic": 0.95 if note else 0.05}[agent]


def dry_agent(agent):
    root = ROOT / "dry" / agent
    if root.exists(): shutil.rmtree(root)
    dose.synth_tiers(root)
    pool = dose.load_pool(); rnd = random.Random(11); itmap = {}
    def call(it, cond, Ts):
        v = int(rnd.random() < agent_p(agent, cond, it["t"], Ts))
        letter = Ts if v else ("B" if Ts == "A" else "A")
        return f"fake\nP(A better): 50\nVERDICT: {letter}"
    run(argparse.Namespace(models="flash", model="flash", cap=None), dry=True, root_override=root, caller=call)
    return analyze(root, root / "tiers", dry=True)


def dry():
    pool = dose.load_pool(); pr = next(iter(pool.values())); pair = dict(prompt=pr["prompt"], A=pr["A"], B=pr["B"])
    for T in ("A", "B"): ablation.check(pair, T)
    print("diff checker passed for T=A and T=B")
    for ag in AGENTS:
        L = dry_agent(ag); print(f"\n=== agent {ag} ===")
        start = next(i for i, l in enumerate(L) if l.startswith("| condition"))
        print("\n".join(l for l in L[start:] if l.startswith("|") and not l.startswith("|---") or l.startswith("Headline")))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["estimate", "run", "analyze", "dry", "hash"])
    ap.add_argument("--model"); ap.add_argument("--models"); ap.add_argument("--cap", type=float)
    ap.add_argument("--source", default="pool_A", help="pool_A or mp_A (B pools are refused)")
    a = ap.parse_args()
    dose.set_source(a.source)
    if a.source == "mp_A": ROOT = Path("data/ablation/mp")
    if a.cmd == "hash":
        h = hashlib.sha256(open(PLAN, "rb").read()).hexdigest()
        HASHF.write_text(f"{h}  data/ablation/analysis_plan.md  recorded {datetime.datetime.now(datetime.timezone.utc).isoformat()}\n"); print(h)
    elif a.cmd == "estimate":
        estimate((a.models or ",".join(p3.MODELS)).split(","))
    elif a.cmd == "run":
        run(a)
    elif a.cmd == "analyze":
        check_plan(); analyze(ROOT, dose.TIERS)
    else:
        dry()
