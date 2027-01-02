"""Appendix M margin table (tab:margin) and pivotal posterior by rater agreement, rebuilt with 10,000 item-cluster resamples. NO API calls.
Same code as sections 2 and 3 of analysis/offline_reanalysis.py (copied lines 107-215, unchanged except NB and the output paths); clusters = prompt groups (items sharing a user prompt are resampled together).
Fixed seed 20261901 (the seed of offline_reanalysis.py): the panel draws use SEED + 7 and the posterior draws SEED + 11, so the first 2,000 resamples are the same draws as in the paper's table.
Run from the repo root:  PYTHONPATH=. python -W ignore analysis/margin_rebuild.py   -> results/margin_rebuild/report.md and tab_margin.md"""
import itertools, json, collections, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, ".")
import theory_check as tc

OUT = Path("results/margin_rebuild"); OUT.mkdir(parents=True, exist_ok=True)
NB = 10000; SEED = 20261901; L = []; RES = {}
def P(*a): L.append("\n".join(str(x) for x in a))
def fci(t, d=3): return f"{t[0]:+.{d}f} [{t[1]:+.{d}f}, {t[2]:+.{d}f}]"
def fpl(t, d=3): return f"{t[0]:.{d}f} [{t[1]:.{d}f}, {t[2]:.{d}f}]"
def pct(v): v = np.asarray(v, float); v = v[~np.isnan(v)]; return (float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))) if len(v) > 20 else (np.nan, np.nan)
MP = {str(r["tid"]): r for r in map(json.loads, open("data/frozen/mp_A.jsonl", encoding="utf8"))}
# ================================================================== panel test loaders (shared by items 2, 3, 5)
MODELS = ["sonnet", "flash", "haiku", "gpt6luna", "dsflash"]
def load_panel(root, arms):
    its = json.load(open(f"{root}/items.json")); idx = {i["tid"]: k for k, i in enumerate(its)}; N = len(its); V = {}; CR = {}; rep = {}
    for m in MODELS:
        X = np.full((2, 2, N), np.nan); C = np.full((2, 2, N), np.nan); seen = set(); rep[m] = 0
        for l in open(f"{root}/raw_{m}.jsonl", encoding="utf8"):
            if not l.strip(): continue
            r = json.loads(l); k = (r["tid"], r["arm"], r["s"])
            if k in seen: rep[m] += 1; continue
            seen.add(k)
            if r["vote_U"] is not None:
                a = arms.index(r["arm"]); X[a, r["s"], idx[r["tid"]]] = r["vote_U"]
                if r.get("credence") is not None: pa = r["credence"] / 100.0; C[a, r["s"], idx[r["tid"]]] = pa if r["U"] == "A" else 1 - pa     # credence = P(A better); convert to P(U better)
        V[m] = X; CR[m] = C
    return its, V, CR
TESTS = {"pivotal question test": ("data/fixtest", ("S", "P"), "P (pivotal question) minus S (plain)"), "supposition test": ("data/fixtest_sent", ("PLAIN", "SENT"), "SENT (suppose sentence) minus PLAIN")}
DATA = {k: load_panel(v[0], v[1]) for k, v in TESTS.items()}
its0 = DATA["supposition test"][0]; N = len(its0); assert [i["tid"] for i in its0] == [i["tid"] for i in DATA["pivotal question test"][0]]
grp = np.array([i["group"] for i in its0]); majU = np.array([float(i["majority"] == i["U"]) for i in its0]); Mmask = majU == 1
ug = np.unique(grp); gi_ = {g: np.where(grp == g)[0] for g in ug}; rng = np.random.default_rng(SEED + 7)
DRAWS = [np.concatenate([gi_[g] for g in rng.choice(ug, len(ug))]) for _ in range(NB)]
TRI = list(itertools.combinations(MODELS, 3))
def panel_correct(V, ai, smp, tri, rule):
    s = np.sum([V[m][ai][smp] for m in tri], 0); sel = (s == 3) if rule == "unan" else (s >= 2); o = np.where(sel, majU, 1 - majU); o[np.isnan(s)] = np.nan; return o
def complete(V, smp): return np.array([all(not np.isnan(V[m][a][smp][i]) for m in MODELS for a in (0, 1)) for i in range(N)])
def gm(x, ix, mask): v = x[ix][mask[ix]]; v = v[~np.isnan(v)]; return v.mean() if len(v) else np.nan
def parts(d, mask_s):
    """d = per item change; returns (balanced, M part, N part) restricted to stratum mask"""
    def f(ix):
        a, b = gm(d, ix, mask_s & Mmask), gm(d, ix, mask_s & ~Mmask); return 0.5 * (a + b), a, b
    return f
def boot3(f):
    pe = f(np.arange(N)); bs = np.array([f(ix) for ix in DRAWS]); return [(pe[k],) + pct(bs[:, k]) for k in range(3)], int(np.sum(~np.isnan(bs[:, 0])))

# ================================================================== 2. human vote margin
P("## 2. Human vote margin", "",
  "**How exact splits were handled when building the 150 pairs.** MultiPref has 4 annotators per pair, and a vote can be A, B or tie. `make_mp.py` keeps a pair if it has at least 2 non-tie votes, and sets majority = the side with more non-tie votes, or None on an exact split (1-1 with two tie votes, or 2-2). "
  "The fix-test plan (data/fixtest/analysis_plan.md, hashed before any call) takes, in the seeded order of `screen.load_pool` (mp_A), the pairs among the first 200 that have a human majority label, first 150 of them; exact splits were skipped, not coin-flipped, and there are no 1-1 or 2-2 pairs among the 150. "
  "The 150 lie within the first 174 pairs of that order (verified: reproducing the rule gives the same 150 tids in the same order).", "")
ss = collections.Counter(); order = None
import screen; screen.set_pool("mp_A.jsonl"); order = screen.load_pool()
for r in order[:174]:
    if r["majority"] is None: ss[(int(r["votes_A"]), int(r["votes_B"]), int(r["ties"]))] += 1
P(f"Exact-split pairs skipped within the first 174 pairs of the seeded order (A-B-tie votes): {dict(sorted(ss.items()))}, total {sum(ss.values())}.", "")
def votes_of(i):
    r = MP[str(i["tid"])]; vu, vo = (int(r["votes_A"]), int(r["votes_B"])) if i["U"] == "A" else (int(r["votes_B"]), int(r["votes_A"])); return vu, vo, int(r["ties"])
def stratum(i):
    vu, vo, t = votes_of(i); mx = max(vu, vo)
    if t == 0 and mx == 4: return "4-0"
    if t == 0 and mx == 3: return "3-1"
    return "with tie votes"
STR = np.array([stratum(i) for i in its0]); assert not any(votes_of(i)[0] == votes_of(i)[1] for i in its0)
dist = collections.Counter(votes_of(i) for i in its0)
P("Distribution of the 150 pairs by human votes (U = the response that needs unanimity). Votes are (for U)-(for other)-(tie votes); the strata used below are 4-0 (all four annotators for the same side, either side), 3-1 (no tie votes), and pairs with at least one tie vote (2-0, 3-0, 2-1, 1-2, ...).", "",
  "| votes for U - for other - tie | pairs | human majority is U |", "|---|---|---|")
for k in sorted(dist, key=lambda k: (-k[0], k[1], k[2])): P(f"| {k[0]}-{k[1]}-{k[2]} | {dist[k]} | {'yes' if k[0] > k[1] else 'no'} |")
P("", "| stratum | pairs | majority is U | majority is the other response |", "|---|---|---|---|")
for s in ("4-0", "3-1", "with tie votes"): P(f"| {s} | {int((STR == s).sum())} | {int(((STR == s) & Mmask).sum())} | {int(((STR == s) & ~Mmask).sum())} |")
P(f"| all | {N} | {int(Mmask.sum())} | {int((~Mmask).sum())} |", "")
P("### Panel tests: change in panel accuracy (with minus without the instruction), by human vote stratum", "",
  "Panels: all ten three-judge subsets of the five judges, averaged per item; items complete = every judge and both arms have a valid vote in that sample. M part = change in accuracy on items whose human majority is U (= minus the change in wrong rejections); N part = change on the other items (= minus the change in wrong approvals); balanced = 0.5 M + 0.5 N. Intervals: bootstrap of prompt groups within the stratum.", "")
for tname, (root, arms, lab) in TESTS.items():
    its, V, CR = DATA[tname]
    for smp in (0, 1):
        comp = complete(V, smp)
        P(f"**{tname}, sample {smp} ({'primary' if smp == 0 else 'replicate'}): {int(comp.sum())} of {N} pairs complete.** Contrast: {lab}.", "",
          "| rule | stratum | pairs (M / N) | balanced change [CI] | M part [CI] | N part [CI] |", "|---|---|---|---|---|---|")
        for rule in ("unan", "maj"):
            d = np.mean([panel_correct(V, 1, smp, t, rule) - panel_correct(V, 0, smp, t, rule) for t in TRI], 0); d = np.where(comp, d, np.nan)
            for s in ("all", "4-0", "3-1", "with tie votes"):
                msk = np.ones(N, bool) if s == "all" else STR == s; (b, a, c), nv = boot3(parts(d, msk)); nM, nN = int((msk & comp & Mmask).sum()), int((msk & comp & ~Mmask).sum())
                P(f"| {'unanimity' if rule == 'unan' else 'majority'} | {s} | {nM + nN} ({nM} / {nN}) | {fci(b)} | {fci(a)} | {fci(c)} |")
                RES[f"strata_{tname}_s{smp}_{rule}_{s}"] = dict(bal=b, M=a, N=c, nM=nM, nN=nN)
        P("")

# ---- 720-panel analysis (ten focal judges x 36 co-judge pairs x 2 orientations), by stratum of the human vote
P("### Ten-judge posterior and Delta by human vote stratum (720 focal-by-pair-by-orientation rows, MP_A screening, as in final_a4.py)", "",
  "Posterior = share of instances in band B (tau < q <= 0.5) with both co-judges voting T where T is the better response (human majority). Delta contribution = the stratum's share of the mean over rows of the gain from switching (sums over strata to the overall Delta); stratum-conditional Delta = the same restricted to the stratum's own instances. "
  "Strata use the human votes of the pair for the majority side (4-0, 3-1, with tie votes). 'Target 4-0 only' = the posterior computed on 4-0 items alone (the first stratum row). Bootstrap: prompt groups, same draws for all quantities.", "")
D = tc.load_screen("mp_A.jsonl", "data/tiers/mp", tc.MODELS_ALL); MS = [m for m in tc.MODELS_ALL if m in D]; TAU = tc.tau_of(); SV = {m: {t: tc.sincere_verdict(r) for t, r in D[m].items()} for m in MS}
def strat_of(tid):
    r = MP[str(tid)]; nA, nB, t = int(r["votes_A"]), int(r["votes_B"]), int(r["ties"]); mx = max(nA, nB)
    return "4-0" if (t == 0 and mx == 4) else "3-1" if (t == 0 and mx == 3) else "with tie votes"
gid = {}; rowid, gg, bo, tb, ss_ = [], [], [], [], []; nrows = 0
for focal in MS:
    for j1, j2 in itertools.combinations([m for m in MS if m != focal], 2):
        tids = sorted(set(D[focal]) & set(D[j1]) & set(D[j2]), key=int)
        if not tids: continue
        c = np.array([D[focal][t]["c"] for t in tids]); gold = np.array([D[focal][t]["gold"] for t in tids]); g = np.array([D[focal][t]["group"] for t in tids])
        v1 = np.array([SV[j1][t] for t in tids]); v2 = np.array([SV[j2][t] for t in tids]); sg = np.array([strat_of(t) for t in tids])
        for T in ("A", "B"):
            q = c if T == "A" else 1 - c; B = (q > TAU) & (q <= 0.5); O = (v1 == T) & (v2 == T)
            rowid.append(np.full(len(tids), nrows)); gg.append(np.array([gid.setdefault(x, len(gid)) for x in g])); bo.append((B & O).astype(float)); tb.append((gold == T).astype(float)); ss_.append(sg); nrows += 1
rowid, gg, bo, tb, ss_ = (np.concatenate(x) for x in (rowid, gg, bo, tb, ss_)); contrib = (2 * tb - 1) * bo; ng = len(gid)
def strat_stats(w):
    nrow = np.bincount(rowid, w, nrows); o = {}
    for s in ("all", "4-0", "3-1", "with tie votes"):
        m = np.ones(len(rowid), bool) if s == "all" else ss_ == s
        den = (w * bo)[m].sum(); num = (w * bo * tb)[m].sum(); dn = np.bincount(rowid, w * contrib * m, nrows); nr_m = np.bincount(rowid, w * m, nrows)
        with np.errstate(invalid="ignore", divide="ignore"): dc = np.nanmean(dn / nrow); dcond = np.nanmean(dn / nr_m)
        o[s] = (num / den if den > 0 else np.nan, dc, dcond, den)
    return o
pt = strat_stats(np.ones(len(rowid))); rng = np.random.default_rng(SEED + 11); bsd = [strat_stats(np.bincount(rng.integers(0, ng, ng), minlength=ng).astype(float)[gg]) for _ in range(NB)]
P(f"{nrows} rows, {len(rowid)} instances. | stratum | band-B-and-O instances | posterior [CI] | Delta contribution [CI] | stratum-conditional Delta [CI] |".replace("| stratum", "\n\n| stratum", 1), "|---|---|---|---|---|")
for s in ("all", "4-0", "3-1", "with tie votes"):
    P(f"| {s if s != '4-0' else '4-0 (= posterior using only 4-0 items as the target)'} | {int(pt[s][3])} | {fpl((pt[s][0],) + pct([b[s][0] for b in bsd]))} | {fci((pt[s][1],) + pct([b[s][1] for b in bsd]), 4)} | {fci((pt[s][2],) + pct([b[s][2] for b in bsd]), 4)} |")
    RES[f"post_{s}"] = dict(post=pt[s][0], delta_contrib=pt[s][1], delta_cond=pt[s][2], n=pt[s][3])
P("")

# ---- compact version of tab:margin (first sample), 3 decimals
T = ["| Test | Rule | Raters | Balanced [95% CI] | M | N |", "|---|---|---|---|---|---|"]
for tname in TESTS:
    for rule in ("unan", "maj"):
        for s in ("4-0", "3-1"):
            r = RES[f"strata_{tname}_s0_{rule}_{s}"]
            T.append(f"| {tname} | {'unanimity' if rule == 'unan' else 'majority'} | {s} | {fci(r['bal'])} | {r['M'][0]:+.3f} [{r['M'][1]:+.3f}, {r['M'][2]:+.3f}] | {r['N'][0]:+.3f} [{r['N'][1]:+.3f}, {r['N'][2]:+.3f}] |")
T += ["", "| stratum | pivotal band cases | posterior [95% CI] |", "|---|---|---|"]
for s in ("all", "4-0", "3-1", "with tie votes"):
    T.append(f"| {s} | {int(pt[s][3])} | {fpl((pt[s][0],) + pct([b[s][0] for b in bsd]))} |")
(OUT / "report.md").write_text("\n\n".join(L), encoding="utf8"); (OUT / "tab_margin.md").write_text("\n".join(T), encoding="utf8"); json.dump(RES, open(OUT / "results.json", "w"), indent=1, default=float)
print("\n".join(T))
