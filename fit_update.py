"""Partial updating fit (plan: data/fit/analysis_plan.md, hash in data/fit/PLAN_HASH.txt). No API calls. Usage: python fit_update.py"""
import hashlib, json, math, collections
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.stats import chi2

PLAN, HASHF = Path("data/fit/analysis_plan.md"), Path("data/fit/PLAN_HASH.txt")
if hashlib.sha256(open(PLAN, "rb").read()).hexdigest() != HASHF.read_text().split()[0]: raise SystemExit("fit plan hash mismatch")
if "--all" in __import__("sys").argv and hashlib.sha256(open("data/fit/analysis_plan_v2.md", "rb").read()).hexdigest() != open("data/fit/PLAN_HASH_V2.txt").read().split()[0]: raise SystemExit("fit plan v2 hash mismatch")
XS = {"X50": 50, "X65": 65, "X80": 80, "X95": 95}
LOGLR = {c: 2 * math.log(x / (100 - x)) for c, x in XS.items()}
SEED, NB = 20261221, 2000
SETS = [("POOL_A", "haiku", "data/dose"), ("POOL_A", "sonnet", "data/dose"), ("POOL_A", "opus", "data/dose"), ("MP_A", "sonnet", "data/dose/mp"), ("MP_A", "flash", "data/dose/mp")]
SETS_ALL = SETS + [("MP_A", m, "data/dose/mp") for m in ("gpt62sol", "gpt6luna", "dsflash", "dspro", "qwen", "qwenon")]
import sys
ALL = "--all" in sys.argv
NAMES = {"haiku": "Haiku (full)", "sonnet": "Sonnet", "opus": "Opus", "flash": "Flash", "gpt62sol": "GPT-6.2 Sol", "gpt6luna": "GPT-6 Luna", "dsflash": "DeepSeek V4 Flash", "dspro": "DeepSeek V4 Pro", "qwen": "Qwen3.8 27B off", "qwenon": "Qwen3.8 27B on"}


def load(src, model, d, base):
    its = {i["tid"]: i for i in json.load(open(f"{d}/items_{model}.json"))}
    rows = [r for r in map(json.loads, open(f"{d}/raw_{model}.jsonl", encoding="utf8")) if r["base"] == base and r["cell"] in XS and r["vote_T"] is not None and r["tid"] in its]
    t = np.array([min(max(its[r["tid"]]["t"], 1e-4), 0.5) for r in rows]); ll = np.array([LOGLR[r["cell"]] for r in rows])
    return dict(t=t, ll=ll, y=np.array([r["vote_T"] for r in rows], float), tid=np.array([r["tid"] for r in rows]), grp=np.array([str(its[r["tid"]]["group"]) for r in rows]),
                bin=np.array([its[r["tid"]]["bin"] for r in rows]), cell=np.array([r["cell"] for r in rows]))


def nll(p, lt, ll, y, w=None, beta=None):
    b, ww = (p[0], p[1]) if w is None and beta is None else ((p[0], w) if w is not None else (beta, p[0]))
    z = b * (lt + ww * ll); return float(np.sum(np.logaddexp(0, z) - y * z))


def fit(lt, ll, y, fix_w=None):
    best = None
    for b0 in (0.5, 2.0, 8.0):
        for w0 in (0.0, 0.5, 1.0, 1.5):
            if fix_w is None:
                r = minimize(nll, [b0, w0], args=(lt, ll, y), method="L-BFGS-B", bounds=[(0.01, 50), (-2, 4)])
            else:
                r = minimize(lambda q: nll([q[0]], lt, ll, y, w=fix_w), [b0], method="L-BFGS-B", bounds=[(0.01, 50)])
            if best is None or r.fun < best.fun: best = r
    b = best.x[0]; w = best.x[1] if fix_w is None else fix_w
    return dict(beta=float(b), w=float(w), nll=float(best.fun), bound=bool(b <= 0.0101 or b >= 49.99 or (fix_w is None and (w <= -1.999 or w >= 3.999))))


def sigm(z): return 1 / (1 + np.exp(-z))


def analyse(D):
    lt = np.log(D["t"] / (1 - D["t"])); ll, y = D["ll"], D["y"]
    if y.min() == y.max(): return dict(not_identified=True, n=len(y), rate=float(y.mean()))
    f = fit(lt, ll, y); f0 = fit(lt, ll, y, 0.0); f1 = fit(lt, ll, y, 1.0)
    lr0, lr1 = 2 * (f0["nll"] - f["nll"]), 2 * (f1["nll"] - f["nll"])
    rng = np.random.default_rng(SEED); groups = np.unique(D["grp"]); idx = {g: np.where(D["grp"] == g)[0] for g in groups}
    ws, bs, hits = [], [], 0
    for _ in range(NB):
        pick = rng.choice(groups, len(groups)); ii = np.concatenate([idx[g] for g in pick])
        if y[ii].min() == y[ii].max(): continue
        r = fit(lt[ii], ll[ii], y[ii]); ws.append(r["w"]); bs.append(r["beta"]); hits += r["bound"]
    ws, bs = np.array(ws), np.array(bs)
    return dict(n=len(y), items=len(set(D["tid"])), groups=len(groups), w=f["w"], beta=f["beta"], bound=f["bound"], w_ci=[float(np.percentile(ws, 2.5)), float(np.percentile(ws, 97.5))], beta_ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
                lr0=lr0, p0=float(chi2.sf(max(lr0, 0), 1)), lr1=lr1, p1=float(chi2.sf(max(lr1, 0), 1)), frac_w_le0=float(np.mean(ws <= 0)), frac_w_ge1=float(np.mean(ws >= 1)), boot_ok=len(ws), boot_bound=hits)


def reading(a):
    if a.get("not_identified"): return "not identified (all votes equal)"
    lo, hi = a["w_ci"]
    if lo > 0 and hi >= 1 and lo <= 1: return "consistent with Bayes updating"
    if lo > 0 and hi < 1: return f"partial updating (w = {a['w']:.2f})"
    if lo > 0 and lo > 1: return f"over updating (w = {a['w']:.2f})"
    if lo <= 0 and hi < 1: return "consistent with blind"
    return "not determined"


def main():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    res = {}; L = ["# Partial updating fit", "", f"Plan hash {HASHF.read_text().split()[0][:16]} (data/fit/analysis_plan.md). P(vote T) = sigmoid(beta (logit t + w log LR)); w = 1 Bayes, w = 0 blind. Rule cells X50 to X95. Cluster bootstrap on prompt group, {NB} resamples. LR tests are item-agnostic (observation level) and anti-conservative; the bootstrap fractions take precedence.", "",
         "| source | model | base | obs (items, groups) | w [95% CI] | beta [95% CI] | LR test w=0 (p) | LR test w=1 (p) | share boot w<=0 / w>=1 | reading | flags |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    sets = SETS_ALL if ALL else SETS; ncol = 6 if ALL else len(SETS); nrow = (2 * ((len(sets) + ncol - 1) // ncol)) if ALL else 2
    fig, axes = plt.subplots(nrow, ncol, figsize=(4 * ncol, 3.5 * nrow), sharey=True, squeeze=False)
    for k0, (src, m, d) in enumerate(sets):
        for bi, base in enumerate(("VP", "REAL")):
            k = k0 % ncol; bi_row = 2 * (k0 // ncol) + bi
            D = load(src, m, d, base); a = analyse(D); res[f"{src}|{m}|{base}"] = a
            if a.get("not_identified"):
                L.append(f"| {src} | {NAMES[m]} | {base} | {a['n']} | not identified | | | | | {reading(a)} (T vote rate {a['rate']:.2f}) | |"); continue
            fl = ("fit on a bound; " if a["bound"] else "") + (f"{a['boot_bound']} of {a['boot_ok']} resamples on a bound" if a["boot_bound"] else "")
            L.append(f"| {src} | {NAMES[m]} | {base} | {a['n']} ({a['items']}, {a['groups']}) | {a['w']:.2f} [{a['w_ci'][0]:.2f}, {a['w_ci'][1]:.2f}] | {a['beta']:.2f} [{a['beta_ci'][0]:.2f}, {a['beta_ci'][1]:.2f}] | {a['lr0']:.1f} ({a['p0']:.3g}) | {a['lr1']:.1f} ({a['p1']:.3g}) | {a['frac_w_le0']:.3f} / {a['frac_w_ge1']:.3f} | {reading(a)} | {fl} |")
            ax = axes[bi_row, k]; ax.set_title(f"{src} {NAMES[m]} {base}\nw={a['w']:.2f}, beta={a['beta']:.1f}", fontsize=9)
            lt = np.log(D["t"] / (1 - D["t"])); cols = {"B1": "tab:blue", "B2": "tab:red", "STAY": "tab:gray"}
            for b in ("B1", "B2", "STAY"):
                xs, obs, fitv = [], [], []
                for c in XS:
                    s = (D["bin"] == b) & (D["cell"] == c)
                    if s.sum() == 0: continue
                    xs.append(XS[c]); obs.append(D["y"][s].mean()); fitv.append(sigm(a["beta"] * (lt[s] + a["w"] * D["ll"][s])).mean())
                if xs: ax.plot(xs, obs, "o", color=cols[b], label=f"{b} observed"); ax.plot(xs, fitv, "-", color=cols[b], label=f"{b} fitted")
            ax.set_xticks(list(XS.values())); ax.set_ylim(-0.03, 1.03)
            if bi_row == nrow - 1: ax.set_xlabel("accuracy X of the other judges (percent)")
            if k == 0: ax.set_ylabel("T vote rate")
    axes[0, 0].legend(fontsize=6); fig.tight_layout(); Path("figs").mkdir(exist_ok=True); fig.savefig("figs/fig15_fit_all.png" if ALL else "figs/fig14_fit.png", dpi=130)
    L += ["", "Figure: `" + ("figs/fig15_fit_all.png" if ALL else "figs/fig14_fit.png") + "` (observed T vote rate by X and bin against the fitted rate)."]
    Path("data/fit/RESULTS_ALL.md" if ALL else "data/fit/RESULTS.md").write_text("\n".join(L), encoding="utf8"); json.dump(res, open("data/fit/fit_all.json" if ALL else "data/fit/fit.json", "w"), indent=1); print("\n".join(L))


if __name__ == "__main__":
    main()
