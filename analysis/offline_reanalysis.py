"""EXPLORATORY (post hoc) offline re-analysis run after the main analyses. NO model or API calls, no keys read.
No hashed plan file is edited. Run from the repo root:  PYTHONPATH=. python -W ignore analysis/offline_reanalysis.py
Outputs: results/offline_reanalysis/report.md (+ json). 95% intervals: cluster bootstrap, 2,000 resamples, fixed seeds.
Clusters = prompt groups (items that share a prompt are resampled together; this contains item resampling and is the convention used elsewhere in the project)."""
import itertools, json, collections, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, ".")
import theory_check as tc

OUT = Path("results/offline_reanalysis"); OUT.mkdir(parents=True, exist_ok=True)
NB = 2000; SEED = 20261901; L = []; RES = {}
def P(*a): L.append("\n".join(str(x) for x in a))
def fci(t, d=3): return f"{t[0]:+.{d}f} [{t[1]:+.{d}f}, {t[2]:+.{d}f}]"
def fpl(t, d=3): return f"{t[0]:.{d}f} [{t[1]:.{d}f}, {t[2]:.{d}f}]"
def pct(v): v = np.asarray(v, float); v = v[~np.isnan(v)]; return (float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))) if len(v) > 20 else (np.nan, np.nan)
MP = {str(r["tid"]): r for r in map(json.loads, open("data/frozen/mp_A.jsonl", encoding="utf8"))}

# ------------------------------------------------------------------ run registry (the runs behind Table 14, plus every cell for the validity table)
NAMES = ["Claude Sonnet 5.5", "Claude Opus 5.5", "Claude Haiku 5.5", "Gemini 3.8 Flash", "GPT-6.2 Sol", "GPT-6 Luna", "DeepSeek V4 Pro (pinned)", "DeepSeek V4 Flash", "Qwen off", "Qwen on"]
def mk(d, m, items=None): return (f"{d}/raw_{m}.jsonl", items or f"{d}/items_{m}.json")
MAIN = {NAMES[0]: dict(VP=mk("data/dose/mp", "sonnet"), REAL=mk("data/dose/mp", "sonnet")), NAMES[1]: dict(VP=mk("data/dose/mp", "opus"), REAL=mk("data/dose/mp", "opus")),
        NAMES[2]: dict(VP=mk("data/dose/mp", "haiku"), REAL=mk("data/dose/mp", "haiku")), NAMES[3]: dict(VP=mk("data/dose/mp", "flash"), REAL=mk("data/dose/mp", "flash")),
        NAMES[4]: dict(VP=mk("data/dose/mp", "gpt62sol"), REAL=mk("data/dose/mp", "gpt62sol")), NAMES[5]: dict(VP=mk("data/dose/mp", "gpt6luna"), REAL=mk("data/dose/mp", "gpt6luna")),
        NAMES[6]: dict(VP=mk("data/partd", "dspro_pin"), REAL=mk("data/partd", "dspro_pin")), NAMES[7]: dict(VP=mk("data/dose/mp", "dsflash"), REAL=mk("data/dose/mp", "dsflash")),
        NAMES[8]: dict(VP=("data/final/B8/raw_qwen_pin12.jsonl", "data/final/B8fit/items_qwen_pin12.json"), REAL=mk("data/partd", "qwen_pin")), NAMES[9]: dict(VP=mk("data/dose/mp", "qwenon"), REAL=mk("data/dose/mp", "qwenon"))}
HM = ["sonnet", "opus", "haiku", "flash", "gpt62sol", "gpt6luna_pin", "dspro_pin", "dsflash_pin", "qwen_pin12", "qwenon_pin"]
HOLD = {n: dict(VP=mk("data/dose/mpB", m), REAL=mk("data/dose/mpB", m)) for n, m in zip(NAMES, HM)}
POOLS = {"main (MP_A)": MAIN, "holdout (MP_B)": HOLD}
CELLS = ["NR", "X50", "X65", "X80", "X95", "MAJ"]

def load_run(rawf, itf):
    its = {i["tid"]: i for i in json.load(open(itf))}; seen = set(); rows = []; rep = 0
    for l in open(rawf, encoding="utf8"):
        if not l.strip(): continue
        r = json.loads(l); k = (r["tid"], r.get("base", "VP"), r["cell"], r["s"])
        if k in seen: rep += 1; continue
        seen.add(k); rows.append(r)
    return its, rows, rep
CACHE = {}
def run(pool, name, base):
    k = (pool, name, base)
    if k not in CACHE: CACHE[k] = load_run(*POOLS[pool][name][base])
    return CACHE[k]

# ================================================================== 1. prompt-by-X interaction
def paired_items(pool, name):
    """per item (B1+B2, valid votes under both prompts at X50 and X80): mean vote per prompt x cell."""
    c = collections.defaultdict(list); info = {}
    for base in ("VP", "REAL"):
        its, rows, _ = run(pool, name, base)
        for r in rows:
            if r.get("base", "VP") != base or r["cell"] not in ("X50", "X80") or r["vote_T"] is None or r["tid"] not in its or its[r["tid"]]["bin"] not in ("B1", "B2"): continue
            c[(r["tid"], base, r["cell"])].append(r["vote_T"]); info[r["tid"]] = str(its[r["tid"]]["group"])
    tids = sorted(t for t in info if all(c.get((t, b, x)) for b in ("VP", "REAL") for x in ("X50", "X80")))
    m = lambda t, b, x: float(np.mean(c[(t, b, x)]))
    return dict(tids=tids, grp=[info[t] for t in tids], dVP=np.array([m(t, "VP", "X80") - m(t, "VP", "X50") for t in tids]), dREAL=np.array([m(t, "REAL", "X80") - m(t, "REAL", "X50") for t in tids]),
                rows=[(t, b, x, v) for (t, b, x), vs in c.items() if t in set(tids) for v in vs])
def lpm(rows_by_judge):
    """vote_T ~ prompt + X80 + prompt:X80 + (judge x item) fixed effects (within transformation), SE clustered by item (tid, across judges)."""
    Y, Xm, fe, cl = [], [], [], []
    for j, rows in rows_by_judge.items():
        for t, b, x, v in rows:
            p = 1.0 if b == "VP" else 0.0; x80 = 1.0 if x == "X80" else 0.0
            Y.append(v); Xm.append([p, x80, p * x80]); fe.append((j, t)); cl.append(t)
    Y = np.array(Y, float); Xm = np.array(Xm); fe_id = np.unique(np.array([hash(f) for f in fe]), return_inverse=True)[1]; cl_id = np.unique(np.array(cl), return_inverse=True)[1]
    cnt = np.bincount(fe_id); ym = np.bincount(fe_id, Y) / cnt; Yd = Y - ym[fe_id]; Xd = Xm - np.column_stack([np.bincount(fe_id, Xm[:, k]) / cnt for k in range(3)])[fe_id]
    XtXi = np.linalg.pinv(Xd.T @ Xd); b = XtXi @ Xd.T @ Yd; u = Yd - Xd @ b; G = cl_id.max() + 1
    meat = np.zeros((3, 3))
    for g in range(G):
        s = Xd[cl_id == g].T @ u[cl_id == g]; meat += np.outer(s, s)
    V = XtXi @ meat @ XtXi * G / (G - 1); se = np.sqrt(np.diag(V)); return b, se, len(Y), G
P("# Exploratory (post hoc) offline re-analysis after the main analyses. No model calls. No hashed plan file edited.", "",
  f"Intervals: 95% cluster bootstrap, {NB} resamples, fixed seeds, clusters = prompt groups (items sharing a prompt are resampled together). Every result is reported whatever its direction.", "")
P("## 1. Prompt-by-X interaction (primary measure): (voting rise X50 to X80) minus (judging rise X50 to X80)", "",
  "Runs: exactly those behind Table 14 (B1+B2 items only, X50 and X80 cells; main = MP_A runs with pinned DeepSeek Pro, Qwen off VP from the pinned 12,000 token run and REAL from the pinned 3,000 token run; holdout = MP_B). VP = voting prompt, REAL = judging prompt. "
  "Per item: mean vote at X80 minus mean at X50, under each prompt; only items with valid votes under both prompts at both X cells enter (so the VP rise, the REAL rise and their difference use the same items). Item level interaction = VP rise minus REAL rise. "
  "Within a pool every draw resamples prompt groups once and applies the same draw to all ten judges (so shared items stay shared); the average over ten is the mean of the ten per-judge means.", "")
for pool, runs in POOLS.items():
    PI = {n: paired_items(pool, n) for n in runs}; groups = sorted({g for n in PI for g in PI[n]["grp"]}); gx = {g: k for k, g in enumerate(groups)}
    rng = np.random.default_rng(SEED + (0 if pool.startswith("main") else 1)); W = np.array([np.bincount(rng.integers(0, len(groups), len(groups)), minlength=len(groups)) for _ in range(NB)], float)
    st = {}
    for n in runs:
        gi = np.array([gx[g] for g in PI[n]["grp"]]); w = W[:, gi]; sw = w.sum(1)
        with np.errstate(invalid="ignore", divide="ignore"):
            bs = {k: (w * PI[n][k]).sum(1) / sw for k in ("dVP", "dREAL")}; bs["int"] = bs["dVP"] - bs["dREAL"]
        pe = {"dVP": PI[n]["dVP"].mean(), "dREAL": PI[n]["dREAL"].mean()}; pe["int"] = pe["dVP"] - pe["dREAL"]
        st[n] = {k: (pe[k],) + pct(bs[k]) for k in pe}; st[n]["_bs"] = bs; st[n]["n"] = len(PI[n]["tids"])
    avg = {}
    for k in ("dVP", "dREAL", "int"):
        pe = np.mean([st[n][k][0] for n in runs]); bs = np.nanmean(np.column_stack([st[n]["_bs"][k] for n in runs]), 1); avg[k] = (pe,) + pct(bs)
    P(f"### {pool}: rise in T rate from X50 to X80 (B1+B2)", "", "| judge | items | voting rise (VP) | judging rise (REAL) | interaction (VP minus REAL) |", "|---|---|---|---|---|")
    for n in runs: P(f"| {n} | {st[n]['n']} | {fci(st[n]['dVP'])} | {fci(st[n]['dREAL'])} | **{fci(st[n]['int'])}** |")
    P(f"| **average of the ten** | | {fci(avg['dVP'])} | {fci(avg['dREAL'])} | **{fci(avg['int'])}** |", "")
    RES[f"int_{pool}"] = dict(avg=avg, judges={n: {k: st[n][k] for k in ("dVP", "dREAL", "int")} for n in runs})
    b, se, nobs, G = lpm({n: PI[n]["rows"] for n in runs}); z = 1.96
    P(f"Linear probability model, {pool}, all ten judges pooled: vote_T ~ prompt(VP=1) + X80 + prompt x X80 + item fixed effects (one per judge x item), SE clustered by item (G = {G} distinct items, {nobs} votes; G/(G-1) small-cluster factor; normal 95% interval).", "",
      "| term | coefficient [95% CI] | SE |", "|---|---|---|")
    for k, nm in enumerate(["prompt (VP vs REAL, within item; absorbed level)", "X80 vs X50 (REAL rise)", "**prompt x (X=80 vs 50)**"]): P(f"| {nm} | {fci((b[k], b[k] - z * se[k], b[k] + z * se[k]))} | {se[k]:.3f} |")
    P("")
    RES[f"lpm_{pool}"] = dict(coef=list(map(float, b)), se=list(map(float, se)), n=nobs, G=G)
    P("Per judge LPM interaction coefficient (same specification, SE clustered by item):", "", "| judge | prompt x (X80 vs 50) [95% CI] |", "|---|---|")
    for n in runs:
        b1, s1, _, _ = lpm({n: PI[n]["rows"]}); P(f"| {n} | {fci((b1[2], b1[2] - z * s1[2], b1[2] + z * s1[2]))} |")
    P("")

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

# ================================================================== 3. per-panel gains, supposition test
P("## 3. Per-panel gains, supposition test, unanimity rule", "",
  "Balanced accuracy change, SENT minus PLAIN, for each of the ten three-judge panels (paired over items, 95% prompt group bootstrap). * = panel contains both Sonnet and Gemini Flash.", "")
its, V, CR = DATA["supposition test"]
for smp in (0, 1):
    comp = complete(V, smp); P(f"**Sample {smp} ({'primary' if smp == 0 else 'replicate'}), {int(comp.sum())} complete pairs**", "", "| panel | both Sonnet and Flash | PLAIN balanced accuracy | SENT balanced accuracy | change [CI] | M part | N part |", "|---|---|---|---|---|---|---|")
    chg = {}
    for t in TRI:
        pl, se_ = np.where(comp, panel_correct(V, 0, smp, t, "unan"), np.nan), np.where(comp, panel_correct(V, 1, smp, t, "unan"), np.nan); d = se_ - pl
        (b, a, c), _ = boot3(parts(d, np.ones(N, bool))); both = "sonnet" in t and "flash" in t; chg[t] = (b[0], both)
        bal = lambda x: 0.5 * gm(x, np.arange(N), Mmask) + 0.5 * gm(x, np.arange(N), ~Mmask)
        P(f"| {'+'.join(t)}{' *' if both else ''} | {'yes' if both else 'no'} | {bal(pl):.3f} | {bal(se_):.3f} | {fci(b)} | {fci(a)} | {fci(c)} |"); RES[f"panel_s{smp}_{'+'.join(t)}"] = dict(bal=b, both=both)
    yes = [v for v, bo_ in chg.values() if bo_]; no = [v for v, bo_ in chg.values() if not bo_]
    P("", f"Mean change over the {len(yes)} panels with both Sonnet and Flash: {np.mean(yes):+.3f}; over the {len(no)} panels without: {np.mean(no):+.3f}.", "")

# ================================================================== 4. validity by level
P("## 4. Validity by level (every dose run behind Figure 3 / Table 1: all items incl. STAY, all cells)", "",
  "calls = unique (item, prompt, cell, sample) records (repeated records dropped, first kept); valid = a parsed vote; truncated = hit the token limit; unparsed = no vote and not flagged truncated. valid + truncated + unparsed = calls when a truncated call never carries a vote (checked below). "
  "Qwen off main: VP from the pinned 12,000 token run (cells X50 to X95 only, no NR or MAJ), REAL from the pinned 3,000 token run.", "")
VAL = {}; chk = 0
for pool, runs in POOLS.items():
    for n in runs:
        for base in ("VP", "REAL"):
            its_, rows, rep = run(pool, n, base)
            for cell in CELLS:
                rs = [r for r in rows if r.get("base", "VP") == base and r["cell"] == cell]
                if not rs: continue
                tr = sum(bool(r["truncated"]) for r in rs); va = sum(r["vote_T"] is not None for r in rs); un = sum(r["vote_T"] is None and not r["truncated"] for r in rs); chk += sum(bool(r["truncated"]) and r["vote_T"] is not None for r in rs)
                VAL[(pool, n, base, cell)] = (len(rs), va, tr, un)
P(f"Records that are flagged truncated but still carry a vote: {chk}.", "", "| pool | judge | prompt | " + " | ".join(f"{c} calls/valid/trunc/unparsed" for c in CELLS) + " |", "|---|---|---|" + "---|" * len(CELLS))
for pool, runs in POOLS.items():
    for n in runs:
        for base in ("VP", "REAL"):
            P(f"| {pool.split()[0]} | {n} | {base} | " + " | ".join("/".join(map(str, VAL[(pool, n, base, c)])) if (pool, n, base, c) in VAL else "n/a" for c in CELLS) + " |")
P("")
bad = {(p, n, b): VAL[(p, n, b, "X95")] for (p, n, b, c) in VAL if c == "X95" and n in (NAMES[0], NAMES[3])}
P("**Sonnet and Flash at X=95:**", "", "| pool | judge | prompt | calls | valid | truncated | unparsed |", "|---|---|---|---|---|---|---|")
for (p, n, b), v in bad.items(): P(f"| {p.split()[0]} | {n} | {b} | {v[0]} | {v[1]} | {v[2]} | {v[3]} |")
anybad = any(v[2] or v[3] for v in bad.values()); P("", f"Explicit statement: Sonnet's and Flash's X=95 cells {'DO have invalid votes (see rows with non-zero truncated or unparsed above)' if anybad else 'have NO invalid votes (zero truncated, zero unparsed) in either prompt, main or holdout'}.", "")
tot = collections.defaultdict(lambda: [0, 0, 0, 0])
for (p, n, b, c), v in VAL.items():
    for k in range(4): tot[(p, n)][k] += v[k]
P("Totals per judge and pool (all prompts and cells):", "", "| pool | judge | calls | valid | truncated | unparsed |", "|---|---|---|---|---|---|")
for (p, n), v in tot.items(): P(f"| {p.split()[0]} | {n} | {v[0]} | {v[1]} | {v[2]} | {v[3]} |")
P("")

# ================================================================== 5. calibration, supposition panel test
P("## 5. Calibration of stated P(response needing unanimity is better) against the human majority, supposition test", "",
  "Stated probability: the reply ends with 'P(A better): 0-100'; converted to P(U better) (= p if U is shown as A, else 1 - p). Outcome = 1 if the human majority is U. Brier = (p - y)^2; log loss = -[y ln p + (1-y) ln(1-p)] with p clipped to [0.01, 0.99] (fixed now, so 0 and 100 stay finite). Paired over items (items with a valid stated probability under both arms, same sample), 95% prompt group bootstrap; difference = SENT minus PLAIN. Lower is better.", "")
EPS = 0.01
for smp in (0, 1):
    P(f"**Sample {smp} ({'primary' if smp == 0 else 'replicate'})**", "", "| judge | pairs | Brier PLAIN | Brier SENT | Brier change [CI] | log loss PLAIN | log loss SENT | log loss change [CI] | mean P(U) PLAIN | mean P(U) SENT |", "|---|---|---|---|---|---|---|---|---|---|")
    for m in MODELS:
        p0, p1 = CR[m][0][smp], CR[m][1][smp]; ok = ~np.isnan(p0) & ~np.isnan(p1); y = majU
        br = lambda p: (p - y) ** 2; ll = lambda p: -(y * np.log(np.clip(p, EPS, 1 - EPS)) + (1 - y) * np.log(1 - np.clip(p, EPS, 1 - EPS)))
        def stat(f):
            d = np.where(ok, f(p1) - f(p0), np.nan)
            pe = np.nanmean(d); return pe, pct([np.nanmean(d[ix]) for ix in DRAWS])
        a, b = stat(br), stat(ll)
        P(f"| {m} | {int(ok.sum())} | {np.nanmean(np.where(ok, br(p0), np.nan)):.3f} | {np.nanmean(np.where(ok, br(p1), np.nan)):.3f} | {fci((a[0],) + a[1])} | {np.nanmean(np.where(ok, ll(p0), np.nan)):.3f} | {np.nanmean(np.where(ok, ll(p1), np.nan)):.3f} | {fci((b[0],) + b[1])} | {np.nanmean(np.where(ok, p0, np.nan)):.3f} | {np.nanmean(np.where(ok, p1, np.nan)):.3f} |")
        RES[f"calib_s{smp}_{m}"] = dict(brier=a, logloss=b, n=int(ok.sum()))
    P("")

# ================================================================== 6. screening funnel
P("## 6. Screening funnel", "",
  "Screened = pairs in the judge's screening file (pairs of the seeded order screened until the stop rule was met); t = min(c, 1 - c) of the sincere screening credence c. B1: 0.10 <= t <= 0.17; B2: 0.30 <= t <= 0.45; STAY: t <= 0.02 (tier 'stay'); outside the bands = valid pairs in none of B1, B2, STAY; invalid = no usable credence. "
  "Used = pairs in the dose items file for that run (items drawn into B1, B2, STAY); 'in Table 14' = B1+B2 items with valid votes under both prompts at X50 and X80 (item 1); 'STAY with a valid vote' = STAY items with at least one valid vote in the run (any cell, VP). Pinned reruns have their own screening file where one exists; Qwen off main uses the pinned 3,000 token screening file (the 12,000 token VP run reuses its items).", "")
TIER = {("main (MP_A)", NAMES[0]): "sonnet", ("main (MP_A)", NAMES[1]): "opus", ("main (MP_A)", NAMES[2]): "haiku", ("main (MP_A)", NAMES[3]): "flash", ("main (MP_A)", NAMES[4]): "gpt62sol", ("main (MP_A)", NAMES[5]): "gpt6luna",
        ("main (MP_A)", NAMES[6]): "dspro_pin", ("main (MP_A)", NAMES[7]): "dsflash", ("main (MP_A)", NAMES[8]): "qwen_pin", ("main (MP_A)", NAMES[9]): "qwenon"}
TIER.update({("holdout (MP_B)", n): m for n, m in zip(NAMES, HM)})
FUN = {}
P("| pool | judge | screened | invalid | B1 | B2 | STAY | outside the bands | used: B1 / B2 / STAY | in Table 14 (B1+B2) | STAY with a valid vote |", "|---|---|---|---|---|---|---|---|---|---|---|")
for pool, runs in POOLS.items():
    d = "data/tiers/mp" if pool.startswith("main") else "data/tiers/mpB"
    for n in runs:
        rows = [json.loads(l) for l in open(f"{d}/{TIER[(pool, n)]}.jsonl", encoding="utf8")]; ok = [r for r in rows if r["t"] is not None]
        isB1 = lambda r: 0.10 <= r["t"] <= 0.17; isB2 = lambda r: 0.30 <= r["t"] <= 0.45; isS = lambda r: r["tier"] == "stay"
        nB1, nB2, nS = sum(map(isB1, ok)), sum(map(isB2, ok)), sum(map(isS, ok)); out = sum(not (isB1(r) or isB2(r) or isS(r)) for r in ok)
        its_, rws, _ = run(pool, n, "VP"); bc = collections.Counter(i["bin"] for i in its_.values()); stay_ids = {i for i, x in its_.items() if x["bin"] == "STAY"}
        sv = {r["tid"] for r in rws if r["tid"] in stay_ids and r["vote_T"] is not None}
        used14 = len(paired_items(pool, n)["tids"])
        FUN[(pool, n)] = dict(screened=len(rows), invalid=len(rows) - len(ok), B1=nB1, B2=nB2, STAY=nS, outside=out, used=dict(bc), used14=used14, stay_valid=len(sv))
        P(f"| {pool.split()[0]} | {n} | {len(rows)} | {len(rows) - len(ok)} | {nB1} | {nB2} | {nS} | {out} | {bc['B1']} / {bc['B2']} / {bc['STAY']} | {used14} | {len(sv)} |")
P("", "**Does this match Table 7?** Table 7 is not in this repository (the paper text is not in the repo), so I cannot compare the numbers to it; this table is computed from the saved screening and dose files and should be compared to Table 7 line by line by the author. Totals above that should be checked first: screened and B1/B2/STAY availability per judge, and 'used' counts (target 20 or 15 per band as set in the plans).", "")
RES["funnel"] = {f"{p}|{n}": v for (p, n), v in FUN.items()}

# ------------------------------------------------------------------ which paper number each item supports
P("## What each item supports or changes", "",
  "1. Interaction (voting rise minus judging rise): supports or changes the Table 14 / Figure 3 claim that the X-dependence is specific to the voting prompt; read the sign and interval of the interaction row, main and holdout, and the LPM coefficient.",
  "2. Human vote margin: supports or changes the fix-test gain headline (unanimity change, +0.063 supposition test primary) by showing whether it comes from 4-0 or 3-1 pairs, and the ten-judge posterior 0.571 and Delta +0.007 by stratum.",
  "3. Per-panel gains: supports or changes the supposition-test primary gain by showing the spread across the ten panels and whether panels with both Sonnet and Flash drive it.",
  "4. Validity by level: supports or changes the validity statements for Table 1 / Figure 3 cells (counts of truncated and unparsed votes by judge, prompt and X), in particular the X=95 cells of Sonnet and Flash.",
  "5. Calibration: supports or changes the claim that the supposition sentence shifts votes without improving probabilities (Brier and log loss, plain vs sentence).",
  "6. Funnel: supports or changes Table 7 (screening counts, bands, items used in main and holdout).", "")
Path(OUT / "report.md").write_text("\n".join(L), encoding="utf8"); json.dump(RES, open(OUT / "results.json", "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
print("\n".join(L))
