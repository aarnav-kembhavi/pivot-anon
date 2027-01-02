"""W2: threshold baseline for the supposition panel test (data/fixtest_sent, first sample s=0, five judges, ten three-judge panels). No API calls.
Plain arm: each judge's vote is replaced by 'vote U if its stated P(U better) > c', one common c for all judges and items, chosen so the pooled share
of votes for U (over complete items x 5 judges) is as close as possible to the pooled share in the sentence arm (credences are integers, so the match is approximate; the achieved share is printed).
Panel rules as in analysis/review_reanalysis.py: unanimity approves U iff all 3 vote U; majority iff >=2; panel is correct when it agrees with the human majority.
Wrong approvals = panel approves U on pairs whose human majority is the other response; wrong rejections = panel rejects U on pairs whose majority is U.
Averaged over the 10 panels per item. Bootstrap: 10,000 resamples of prompt groups, seed 20261902 (same draws for all quantities)."""
import json, itertools, numpy as np
SEED, NB = 20261902, 10000
MODELS = ["sonnet", "flash", "haiku", "gpt6luna", "dsflash"]; root = "data/fixtest_sent"
its = json.load(open(f"{root}/items.json")); idx = {i["tid"]: k for k, i in enumerate(its)}; N = len(its)
V = {}; C = {}
for m in MODELS:
    X = np.full((2, N), np.nan); P = np.full((2, N), np.nan); seen = set()
    for l in open(f"{root}/raw_{m}.jsonl", encoding="utf8"):
        if not l.strip(): continue
        r = json.loads(l)
        if r["s"] != 0: continue
        k = (r["tid"], r["arm"])
        if k in seen: continue
        seen.add(k)
        if r["vote_U"] is not None:
            a = ("PLAIN", "SENT").index(r["arm"]); X[a, idx[r["tid"]]] = r["vote_U"]
            if r.get("credence") is not None:
                pa = r["credence"] / 100.0; P[a, idx[r["tid"]]] = pa if r["U"] == "A" else 1 - pa
    V[m] = X; C[m] = P
comp_v = np.array([all(not np.isnan(V[m][a][i]) for m in MODELS for a in (0, 1)) for i in range(N)])
comp = np.array([c and not np.isnan(C[m][0][i]) for i, c in enumerate(comp_v) for m in [MODELS[0]]]) & np.array([all(not np.isnan(C[m][0][i]) for m in MODELS) for i in range(N)])
print("complete items (valid votes both arms):", int(comp_v.sum()), "; also with plain-arm credence for all five:", int(comp.sum()), "of", N)
grp = np.array([i["group"] for i in its]); majU = np.array([float(i["majority"] == i["U"]) for i in its]); M = majU == 1
sent_share = np.mean([V[m][1][comp] for m in MODELS]); plain_share = np.mean([V[m][0][comp] for m in MODELS])
cs = sorted(set(np.round(np.concatenate([C[m][0][comp] for m in MODELS]), 4)))
best = None
for c in [0.0] + cs:
    sh = np.mean([(C[m][0][comp] > c).astype(float) for m in MODELS])
    if best is None or abs(sh - sent_share) < abs(best[1] - sent_share) - 1e-12: best = (c, sh)
c_star, thr_share = best
print(f"pooled share voting U: plain {plain_share:.4f}, sentence {sent_share:.4f}; threshold c = {c_star} gives {thr_share:.4f}")
VT = {m: np.where(np.isnan(C[m][0]), np.nan, (C[m][0] > c_star).astype(float)) for m in MODELS}   # threshold votes
ARMS = {"plain": {m: V[m][0] for m in MODELS}, "sentence": {m: V[m][1] for m in MODELS}, "threshold": {m: VT[m] for m in MODELS}}
TRI = list(itertools.combinations(MODELS, 3))
def approve(arm, rule):   # mean over panels of approve-U indicator, per item
    return np.mean([(lambda s: (s == 3) if rule == "unan" else (s >= 2))(np.sum([ARMS[arm][m] for m in t], 0)).astype(float) for t in TRI], 0)
AP = {(a, r): approve(a, r) for a in ARMS for r in ("unan", "maj")}
ug = np.unique(grp); gi = {g: np.where(grp == g)[0] for g in ug}; rng = np.random.default_rng(SEED)
DRAWS = [np.concatenate([gi[g] for g in rng.choice(ug, len(ug))]) for _ in range(NB)]
def rates(a, r, ix):
    x = AP[(a, r)][ix]; m = M[ix] & comp[ix]; n = ~M[ix] & comp[ix]
    return np.array([x[n].mean(), 1 - x[m].mean()])   # wrong approvals, wrong rejections
def stats(ix):
    o = []
    for r in ("unan", "maj"):
        R = {a: rates(a, r, ix) for a in ARMS}
        bal = {a: -0.5 * (R[a][0] + R[a][1]) for a in ARMS}      # balanced accuracy up to a constant
        row = {}
        for a in ("plain",): row[f"{a}_wa"], row[f"{a}_wr"] = R[a]; row[f"{a}_bal"] = 1 - 0.5 * (R[a][0] + R[a][1])
        for a in ("sentence", "threshold"):
            row[f"{a}_wa"], row[f"{a}_wr"] = (R[a][0] - R["plain"][0], R[a][1] - R["plain"][1]); row[f"{a}_bal"] = bal[a] - bal["plain"]
        row["diff_wa"] = row["sentence_wa"] - row["threshold_wa"]; row["diff_wr"] = row["sentence_wr"] - row["threshold_wr"]; row["diff_bal"] = row["sentence_bal"] - row["threshold_bal"]
        o.append(row)
    return o
pe = stats(np.arange(N)); bs = [stats(ix) for ix in DRAWS]
keys = list(pe[0])
out = {}; L = []
nM, nN = int((M & comp).sum()), int((~M & comp).sum())
L += [f"Supposition panel test, first sample, {int(comp.sum())} pairs ({nM} with majority U, {nN} with majority the other), 5 judges, 10 three-judge panels. Threshold c = {c_star} (pooled share voting U: plain {plain_share:.3f}, sentence {sent_share:.3f}, threshold {thr_share:.3f}). 10,000 prompt-group resamples, seed {SEED}.", ""]
def f(x, s=True): return f"{x:+.3f}" if s else f"{x:.3f}"
for ri, r in enumerate(("unan", "maj")):
    L += [f"**{'Unanimity' if r == 'unan' else 'Majority'} rule.** Plain level: wrong approvals {f(pe[ri]['plain_wa'], False)}, wrong rejections {f(pe[ri]['plain_wr'], False)}, balanced accuracy {f(pe[ri]['plain_bal'], False)}.", "",
          "| quantity (change vs plain) | sentence arm [95% CI] | threshold baseline [95% CI] | sentence minus threshold [95% CI] |", "|---|---|---|---|"]
    for q, nm in (("wa", "wrong approvals"), ("wr", "wrong rejections"), ("bal", "balanced accuracy")):
        cell = []
        for a in ("sentence", "threshold", "diff"):
            k = f"{a}_{q}"; b = np.array([x[ri][k] for x in bs]); lo, hi = np.nanpercentile(b, [2.5, 97.5]); cell.append(f"{f(pe[ri][k])} [{f(lo)}, {f(hi)}]"); out[f"{r}_{k}"] = [pe[ri][k], float(lo), float(hi)]
        L.append(f"| {nm} | " + " | ".join(cell) + " |")
    L.append("")
L += ["Wrong approvals and wrong rejections are changes in rates, so negative is better; balanced accuracy change = minus half the sum of the two changes."]
open("results/w2_threshold_baseline.md", "w").write("\n".join(L) + "\n"); json.dump(dict(c=c_star, shares=[plain_share, sent_share, thr_share], n=int(comp.sum()), est=out, plain={r: {k: pe[i][k] for k in ("plain_wa", "plain_wr", "plain_bal")} for i, r in enumerate(("unan", "maj"))}), open("results/w2_threshold_baseline.json", "w"), indent=1, default=float)
print("\n".join(L))
