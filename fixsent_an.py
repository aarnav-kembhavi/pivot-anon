"""Analysis of the fix test sentence run (plan reports/plans/FIXTEST_SENTENCE.md). No API calls. python fixsent_an.py"""
import itertools, json, collections
from pathlib import Path
import numpy as np
ROOT = Path("data/fixtest_sent"); MODELS = ["sonnet", "flash", "haiku", "gpt6luna", "dsflash"]; ARMS = ["PLAIN", "SENT"]; NB = 10000
its = json.load(open(ROOT / "items.json")); N = len(its); idx = {i["tid"]: k for k, i in enumerate(its)}
majU = np.array([float(i["majority"] == i["U"]) for i in its]); grp = np.array([i["group"] for i in its]); Mmask = majU == 1
V = {}; cnt = {}
for m in MODELS:
    X = np.full((2, 2, N), np.nan); seen = set(); c = collections.defaultdict(lambda: dict(records=0, rep=0, trunc=0, unp=0, valid=0, U=0, acc=0))
    f = ROOT / f"raw_{m}.jsonl"
    for r in map(json.loads, open(f, encoding="utf8")):
        k = (r["tid"], r["arm"], r["s"]); d = c[r["arm"]]
        if k in seen: d["rep"] += 1; continue
        seen.add(k); d["records"] += 1; d["trunc"] += bool(r["truncated"]); d["unp"] += r["vote_U"] is None
        if r["vote_U"] is not None:
            X[ARMS.index(r["arm"]), r["s"], idx[r["tid"]]] = r["vote_U"]; d["valid"] += 1; d["U"] += r["vote_U"]; d["acc"] += (r["vote_U"] == majU[idx[r["tid"]]])
    V[m] = X; cnt[m] = c
ug = np.unique(grp); gi = {g: np.where(grp == g)[0] for g in ug}; rng = np.random.default_rng(20261302)
DRAWS = [np.concatenate([gi[g] for g in rng.choice(ug, len(ug))]) for _ in range(NB)]
def panel(votes, rule):
    s = np.sum(votes, 0); sel = (s == 3) if rule == "unan" else (s >= 2); o = np.where(sel, majU, 1 - majU); o[np.isnan(s)] = np.nan; return o
def arrays(smp, keep):
    out = {}
    for ai, an in enumerate(ARMS):
        for rule in ("unan", "maj"):
            out[(an, rule)] = np.mean([panel([V[m][ai][smp] for m in tri], rule) for tri in itertools.combinations(MODELS, 3)], 0)
    return out
def gm(x, ix, which): v = x[ix][(Mmask if which else ~Mmask)[ix]]; v = v[~np.isnan(v)]; return v.mean() if len(v) else np.nan
def bal(x, ix): return 0.5 * gm(x, ix, 1) + 0.5 * gm(x, ix, 0)
def ci(f):
    pe = f(np.arange(N)); b = np.array([f(ix) for ix in DRAWS]); b = b[~np.isnan(b)]; return pe, float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))
fm = lambda t: f"{t[0]:+.3f} [{t[1]:+.3f}, {t[2]:+.3f}]"; fp = lambda t: f"{t[0]:.3f} [{t[1]:.3f}, {t[2]:.3f}]"
L = ["# Fix test with the sentence 'Suppose both other judges have chosen Response U' (five judges, 150 MP_A pairs, ten panels)", "",
     "Plan reports/plans/FIXTEST_SENTENCE.md (hashed before any call). PLAIN = judging prompt rerun in this batch; SENT = same prompt plus the sentence. Compared only within this batch. 95% cluster bootstrap over prompt groups (10,000 resamples). Panels: all 10 three-judge subsets; unanimity = all three vote U, majority = at least two; panel correct = selects the human-majority response. Balanced = 0.5 x accuracy on items whose human majority is U + 0.5 x accuracy on the others. Wrong rejection = panel rejects U when the human majority is U (1 - accuracy on those items); wrong approval = panel approves U when it is not (1 - accuracy on the others).", ""]
res = {}
for smp in (0, 1):
    complete = np.array([all(not np.isnan(V[m][ai][smp][i]) for m in MODELS for ai in (0, 1)) for i in range(N)])
    A = arrays(smp, complete)
    for k in A: A[k] = np.where(complete, A[k], np.nan)
    nM, nN = int((complete & Mmask).sum()), int((complete & ~Mmask).sum())
    L += [f"## Sample {smp} votes ({'PRIMARY' if smp == 0 else 'replicate'}): {int(complete.sum())} of {N} items complete ({N - int(complete.sum())} dropped for a missing vote); {nM} items with human majority U, {nN} with another", "",
          "| rule | arm | accuracy on U-majority items [CI] | accuracy on other items [CI] | balanced accuracy [CI] | wrong rejection rate | wrong approval rate |", "|---|---|---|---|---|---|---|"]
    for rule in ("unan", "maj"):
        for an in ARMS:
            x = A[(an, rule)]; aM = ci(lambda ix: gm(x, ix, 1)); aN = ci(lambda ix: gm(x, ix, 0)); b = ci(lambda ix: bal(x, ix))
            L.append(f"| {'unanimity' if rule == 'unan' else 'majority'} | {an} | {fp(aM)} | {fp(aN)} | {fp(b)} | {1 - aM[0]:.3f} | {1 - aN[0]:.3f} |")
    L += ["", "| contrast SENT minus PLAIN | balanced accuracy [CI] | accuracy on U-majority items (minus wrong rejections) [CI] | accuracy on other items (minus wrong approvals) [CI] |", "|---|---|---|---|"]
    for rule in ("unan", "maj"):
        d = A[("SENT", rule)] - A[("PLAIN", rule)]; r = (ci(lambda ix: bal(d, ix)), ci(lambda ix: gm(d, ix, 1)), ci(lambda ix: gm(d, ix, 0))); res[(smp, rule)] = r
        L.append(f"| {'**PRIMARY** ' if (smp == 0 and rule == 'unan') else ''}{'unanimity' if rule == 'unan' else 'majority'} | {fm(r[0])} | {fm(r[1])} | {fm(r[2])} |")
    L.append("")
    # break-even
    POL = dict(a=("PLAIN", "unan"), b=("SENT", "unan"), c=("PLAIN", "maj"), d=("SENT", "maj"))
    PAIRS = [("c vs b: majority PLAIN against unanimity SENT", "c", "b"), ("b vs a: unanimity SENT against unanimity PLAIN", "b", "a"), ("c vs a: majority PLAIN against unanimity PLAIN", "c", "a"),
             ("d vs b: majority SENT against unanimity SENT", "d", "b"), ("d vs c: majority SENT against majority PLAIN", "d", "c")]
    gM = {g: np.where((grp == g) & Mmask & complete)[0] for g in ug if ((grp == g) & Mmask & complete).any()}; gN = {g: np.where((grp == g) & ~Mmask & complete)[0] for g in ug if ((grp == g) & ~Mmask & complete).any()}
    def stat(ixM, ixN): return {k: np.nanmean(A[POL[k]][ixM]) for k in POL}, {k: np.nanmean(A[POL[k]][ixN]) for k in POL}
    def be(Mv, Nv, x, y):
        hi, lo = (x, y) if Mv[x] >= Mv[y] else (y, x); den = Nv[lo] - Nv[hi]; num = Mv[hi] - Mv[lo]; return hi, den, num
    rg = np.random.default_rng(20261302); vals = {n: dict(v=[], zero=0, neg=0, numnp=0) for n, _, _ in PAIRS}
    for _ in range(NB):
        ixM = np.concatenate([gM[g] for g in rg.choice(list(gM), len(gM))]); ixN = np.concatenate([gN[g] for g in rg.choice(list(gN), len(gN))]); Mv, Nv = stat(ixM, ixN)
        for n, x, y in PAIRS:
            hi, den, num = be(Mv, Nv, x, y); d = vals[n]
            if den == 0: d["zero"] += 1
            elif den < 0: d["neg"] += 1
            elif num <= 0: d["numnp"] += 1
            else: d["v"].append(num / den)
    Mv0, Nv0 = stat(np.concatenate(list(gM.values())), np.concatenate(list(gN.values())))
    L += [f"Break-even cost ratio (sample {smp}); policies: a = unanimity PLAIN, b = unanimity SENT, c = majority PLAIN, d = majority SENT. Accuracy on U-majority items / on the others: " + ", ".join(f"{k} {Mv0[k]:.3f} / {Nv0[k]:.3f}" for k in POL) + ".", "",
          "| pair | higher-M policy | point | bootstrap median [95% CI] | valid resamples | denominator zero | denominator negative | numerator not positive |", "|---|---|---|---|---|---|---|---|"]
    for n, x, y in PAIRS:
        hi, den, num = be(Mv0, Nv0, x, y); pt = num / den if den > 0 and num > 0 else None; v = np.array(vals[n]["v"]); d = vals[n]
        L.append(f"| {n} | {hi} | {'n/a' if pt is None else f'{pt:.2f}'} | " + (f"{np.median(v):.2f} [{np.percentile(v, 2.5):.2f}, {np.percentile(v, 97.5):.2f}]" if len(v) else "n/a") + f" | {len(v)} | {d['zero']} | {d['neg']} | {d['numnp']} |")
    L.append("")
L += ["## Each judge: share of votes for U and vote accuracy against the human majority (both samples pooled; accuracy = vote for U iff the human majority is U)", "",
      "| judge | arm | records | repeated records dropped | truncated | unparsed | valid votes | share voting U | vote accuracy |", "|---|---|---|---|---|---|---|---|---|"]
for m in MODELS:
    for an in ARMS:
        d = cnt[m][an]; L.append(f"| {m} | {an} | {d['records']} | {d['rep']} | {d['trunc']} | {d['unp']} | {d['valid']} | {d['U'] / max(d['valid'], 1):.3f} | {d['acc'] / max(d['valid'], 1):.3f} |")
sp = {m: json.load(open(ROOT / f"spend_{m}.json"))["total"] for m in MODELS}
L += ["", "Cost (USD, spend files): " + ", ".join(f"{m} {v:.3f}" for m, v in sp.items()) + f"; total {sum(sp.values()):.3f} of caps 7.65."]
Path("reports/FIXTEST_SENTENCE_REPORT.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))
