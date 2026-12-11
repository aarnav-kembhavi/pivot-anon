"""Fix test base rate control (no API). Plan: data/fixtest/analysis_plan_reweight.md (hash in PLAN_HASH_REWEIGHT.txt). Usage: python fixtest_reweight.py"""
import hashlib, itertools, json
from pathlib import Path
import numpy as np
import fixtest as ft

ROOT = ft.ROOT
MODELS = ["sonnet", "flash", "haiku", "gpt6luna", "dsflash"]
if hashlib.sha256(open(ROOT / "analysis_plan_reweight.md", "rb").read()).hexdigest() != (ROOT / "PLAN_HASH_REWEIGHT.txt").read_text().split()[0]: raise SystemExit("reweight plan hash mismatch")
its, V = ft.load(MODELS); n = len(its); majU = np.array([float(i["majority"] == i["U"]) for i in its]); M = majU == 1; N = ~M
grp = np.array([i["group"] for i in its]); ug = np.unique(grp); gi = {g: np.where(grp == g)[0] for g in ug}
rng = np.random.default_rng(20261228); draws = [np.concatenate([gi[g] for g in rng.choice(ug, len(ug))]) for _ in range(10000)]
TAU = ft.TAU


def wm(x, ix=None):
    """equal weight average of the group means over the items in ix (default all) for which x is available"""
    ix = np.arange(n) if ix is None else ix; v = x[ix]; mm = M[ix]; out = []
    for sel in (mm, ~mm):
        y = v[sel]; y = y[~np.isnan(y)]
        if not len(y): return np.nan
        out.append(y.mean())
    return 0.5 * out[0] + 0.5 * out[1]


def gm(x, ix, which):
    v = x[ix][(M if which else N)[ix]]; v = v[~np.isnan(v)]; return v.mean() if len(v) else np.nan


def ci(f):
    pe = f(np.arange(n)); bs = np.array([f(ix) for ix in draws]); bs = bs[~np.isnan(bs)]; return pe, np.percentile(bs, 2.5), np.percentile(bs, 97.5)


def fmt(t, s=True): return (f"{t[0]:+.3f}" if s else f"{t[0]:.3f}") + (f" [{t[1]:+.3f}, {t[2]:+.3f}]" if s else f" [{t[1]:.3f}, {t[2]:.3f}]")


def panel(votes, rule):
    s = np.sum(votes, 0); sel = (s == 3) if rule == "unan" else (s >= 2); out = np.where(sel, majU, 1 - majU); out[np.isnan(s)] = np.nan; return out


cred = {m: ft.credence_U(m, its) for m in MODELS}; rows = []
for tri in itertools.combinations(MODELS, 3):
    S = [V[m][0][0] for m in tri]; P = [V[m][1][0] for m in tri]; a, b, c = panel(S, "unan"), panel(P, "unan"), panel(S, "maj"); pred = np.zeros(n); foc = np.zeros(n)
    for k, f in enumerate(tri):
        oth = [S[j] for j in range(3) if j != k]; O = (oth[0] == 1) & (oth[1] == 1); q = cred[f]; B = (q > TAU) & (q <= 0.5)
        mix = [P[j] if j == k else S[j] for j in range(3)]; foc = foc + (panel(mix, "unan") - a); pred = pred + np.where(B & O, 2 * majU - 1, 0.0)
    rows.append(dict(tri=tri, a=a, b=b, c=c, ba=b - a, ca=c - a, pred=pred, foc=foc))
mean_ba = np.mean([r["ba"] for r in rows], 0); mean_ca = np.mean([r["ca"] for r in rows], 0); mean_pred = np.mean([r["pred"] for r in rows], 0); mean_foc = np.mean([r["foc"] for r in rows], 0)
L = ["# Fix test: base rate control (no new calls)", "", f"Addendum plan hash {(ROOT / 'PLAN_HASH_REWEIGHT.txt').read_text().split()[0][:16]}. Group M: U is the human majority ({int(M.sum())} items); group N: U is not ({int(N.sum())} items). Cluster bootstrap on prompt group, 10,000 resamples.", "",
     "## (i) Separately by group", "", "### Individual votes", "", "| model | arm | share voting U, group M | share voting U, group N | vote accuracy, group M | vote accuracy, group N |", "|---|---|---|---|---|---|"]
for m in MODELS:
    for ai, arm in enumerate(ft.ARMS):
        v = V[m][ai]; vm = np.nanmean(v, 0); corr = np.nanmean(np.where(np.isnan(v), np.nan, np.where(v == 1, majU, 1 - majU)), 0)
        L.append(f"| {m} | {arm} | {fmt(ci(lambda ix: gm(vm, ix, 1)), False)} | {fmt(ci(lambda ix: gm(vm, ix, 0)), False)} | {fmt(ci(lambda ix: gm(corr, ix, 1)), False)} | {fmt(ci(lambda ix: gm(corr, ix, 0)), False)} |")
L += ["", "### Panels (mean over the 10 triples; sample 0)", "", "| group | (a) unanimity, S | (b) unanimity, P | (c) majority, S | (b) - (a) | (c) - (a) |", "|---|---|---|---|---|---|"]
for name, which in (("M (U is the human majority)", 1), ("N (U is not)", 0)):
    mean = lambda k: ci(lambda ix, k=k: gm(np.mean([r[k] for r in rows], 0), ix, which))
    L.append(f"| {name} | {fmt(mean('a'), False)} | {fmt(mean('b'), False)} | {fmt(mean('c'), False)} | {fmt(mean('ba'))} | {fmt(mean('ca'))} |")
L += ["", "## (ii) Reweighted to 50/50", "", "| triple | (a) | (b) | (c) | (b) - (a) [95% CI] | (c) - (a) [95% CI] |", "|---|---|---|---|---|---|"]
for r in rows:
    L.append(f"| {', '.join(r['tri'])} | {wm(r['a']):.3f} | {wm(r['b']):.3f} | {wm(r['c']):.3f} | {fmt(ci(lambda ix, r=r: wm(r['ba'], ix)))} | {fmt(ci(lambda ix, r=r: wm(r['ca'], ix)))} |")
x, y = ci(lambda ix: wm(mean_ba, ix)), ci(lambda ix: wm(mean_ca, ix)); x0 = ci(lambda ix: np.nanmean(mean_ba[ix]))
L += ["", f"Mean over triples, reweighted: (b) minus (a) {fmt(x)}; (c) minus (a) {fmt(y)}. Unweighted for comparison: (b) minus (a) {fmt(x0)}.", "",
      "Individual vote accuracy, reweighted:", "", "| model | S | P | P minus S |", "|---|---|---|---|"]
for m in MODELS:
    cs = [np.nanmean(np.where(np.isnan(V[m][ai]), np.nan, np.where(V[m][ai] == 1, majU, 1 - majU)), 0) for ai in (0, 1)]
    L.append(f"| {m} | {fmt(ci(lambda ix: wm(cs[0], ix)), False)} | {fmt(ci(lambda ix: wm(cs[1], ix)), False)} | {fmt(ci(lambda ix: wm(cs[1] - cs[0], ix)))} |")
L += ["", "## (iii) Proposition 1 prediction on the reweighted set", "", "| triple | predicted (b) - (a) | realised focal-only | realised (b) - (a) |", "|---|---|---|---|"]
for r in rows: L.append(f"| {', '.join(r['tri'])} | {wm(r['pred']):+.3f} | {wm(r['foc']):+.3f} | {wm(r['ba']):+.3f} |")
L += ["", f"Mean over triples: predicted {fmt(ci(lambda ix: wm(mean_pred, ix)))}; realised focal-only {fmt(ci(lambda ix: wm(mean_foc, ix)))}; realised all three {fmt(x)}. Unweighted predicted {np.nanmean(mean_pred):+.3f}, realised {np.nanmean(mean_ba):+.3f}."]
Path(ROOT / "RESULTS_REWEIGHT.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))
