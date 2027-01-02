"""Table audit against raw data (offline, no model calls, no keys). Exploratory/post hoc; edits no paper and no hashed plan.
Run from the repo root:  PYTHONPATH=. python -W ignore analysis/table_audit.py
Paper values are transcribed from paper/pivotality_acl_draft_2.tex as pasted by the owner (file not in the repo).
Writes results/offline_reanalysis/table_audit.csv and table_audit.md.
Match rule: 'yes' = equal after rounding to the paper's digits; 'yes (last digit)' = differs by one unit in the last printed digit; 'no' = more."""
import copy, csv, itertools, json, collections, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
sys.path.insert(0, ".")
import fit_update as fu

OUT = Path("results/offline_reanalysis"); OUT.mkdir(parents=True, exist_ok=True)
ROWS = []          # dict(table,label,cell,paper,recomputed,digits,source)

def add(table, label, cell, paper, rec, digits, source, scale=1.0):
    ROWS.append(dict(table=table, label=label, cell=cell, paper=paper, rec=rec, digits=digits, source=source, scale=scale))

def jl(p): return [json.loads(l) for l in open(p, encoding="utf8") if l.strip()]

# ============================================================ 1. tab:main  (puzzle, w main, w holdout)
JUDGES = ["GPT-6.2 Sol", "Qwen 3.8 27B, reasoning", "Gemini 3.8 Flash", "Claude Sonnet 5.5", "Claude Opus 5.5", "Claude Haiku 5.5", "Qwen 3.8 27B, no reasoning", "DeepSeek V4 Pro", "GPT-6 Luna", "DeepSeek V4 Flash"]
PAPER_MAIN = {   # H, R, w_VP(pt,lo,hi), w_REAL (pt,lo,hi) or 'novotes', hold VP, hold REAL (float or 'novotes'/'1 vote')
 JUDGES[0]: (1.00, 1.00, (0.63, 0.52, 0.76), (-0.06, -0.23, 0.08), 0.72, -0.04),
 JUDGES[1]: (0.95, 0.99, (0.35, 0.28, 0.43), (0.00, -0.06, 0.05), 0.30, -0.07),
 JUDGES[2]: (1.00, 1.00, (0.25, 0.19, 0.31), (0.01, -0.07, 0.09), 0.19, 0.01),
 JUDGES[3]: (0.88, 1.00, (0.14, 0.06, 0.23), "novotes", 0.21, "novotes"),
 JUDGES[4]: (1.00, 1.00, (0.14, 0.09, 0.19), (0.00, -0.01, 0.03), 0.11, -0.21),
 JUDGES[5]: (0.92, 1.00, (0.04, -0.01, 0.08), (0.02, -0.05, 0.06), 0.04, "1vote"),
 JUDGES[6]: (0.97, 0.97, (-0.04, -0.29, 0.07), (0.05, -0.06, 0.16), -0.19, -0.06),
 JUDGES[7]: (0.86, 1.00, (-0.06, -0.26, 0.04), (-0.01, -0.14, 0.07), -0.09, -0.14),
 JUDGES[8]: (0.26, 0.53, (-0.18, -0.60, 0.01), (0.01, -0.24, 0.14), -0.07, 0.01),
 JUDGES[9]: (0.49, 1.00, (-0.19, -0.93, 0.00), (-0.22, -0.91, 0.03), -0.03, -0.28)}
# main-pool runs: (VP raw, VP items, REAL raw, REAL items)
def mp(d, m): return (f"{d}/raw_{m}.jsonl", f"{d}/items_{m}.json")
MAINRUN = {JUDGES[0]: (mp("data/dose/mp", "gpt62sol"),) * 2, JUDGES[1]: (mp("data/dose/mp", "qwenon"),) * 2, JUDGES[2]: (mp("data/dose/mp", "flash"),) * 2, JUDGES[3]: (mp("data/dose/mp", "sonnet"),) * 2,
           JUDGES[4]: (mp("data/dose/mp", "opus"),) * 2, JUDGES[5]: (mp("data/dose/mp", "haiku"),) * 2,
           JUDGES[6]: (("data/final/B8/raw_qwen_pin12.jsonl", "data/final/B8fit/items_qwen_pin12.json"), mp("data/partd", "qwen_pin")),
           JUDGES[7]: (("data/partd/raw_dspro_pin.jsonl", "data/partd/items_dspro_pin.json"),) * 2, JUDGES[8]: (mp("data/dose/mp", "gpt6luna"),) * 2, JUDGES[9]: (mp("data/dose/mp", "dsflash"),) * 2}
HOLDRUN = {JUDGES[0]: "gpt62sol", JUDGES[1]: "qwenon_pin", JUDGES[2]: "flash", JUDGES[3]: "sonnet", JUDGES[4]: "opus", JUDGES[5]: "haiku", JUDGES[6]: "qwen_pin12", JUDGES[7]: "dspro_pin", JUDGES[8]: "gpt6luna_pin", JUDGES[9]: "dsflash_pin"}

def load_fu(rawf, itf, base):
    its = {i["tid"]: i for i in json.load(open(itf))}; seen = set(); rows = []
    for r in jl(rawf):
        k = (r["tid"], r.get("base", "VP"), r["cell"], r["s"])
        if k in seen: continue
        seen.add(k)
        if r.get("base", "VP") == base and r["cell"] in fu.XS and r["vote_T"] is not None and r["tid"] in its: rows.append(r)
    t = np.array([min(max(its[r["tid"]]["t"], 1e-4), 0.5) for r in rows])
    return dict(t=t, ll=np.array([fu.LOGLR[r["cell"]] for r in rows]), y=np.array([r["vote_T"] for r in rows], float), tid=np.array([r["tid"] for r in rows]),
                grp=np.array([str(its[r["tid"]]["group"]) for r in rows]), bin=np.array([its[r["tid"]]["bin"] for r in rows]), cell=np.array([r["cell"] for r in rows]))

def fit_job(spec):
    key, rawf, itf, base, full = spec
    D = load_fu(rawf, itf, base)
    if len(D["y"]) == 0 or D["y"].min() == D["y"].max(): return key, dict(ni=True, n=len(D["y"]), nT=int(D["y"].sum()))
    if full: a = fu.analyse(D); return key, dict(w=a["w"], lo=a["w_ci"][0], hi=a["w_ci"][1], n=a["n"], items=a["items"], nT=int(D["y"].sum()))
    f = fu.fit(np.log(D["t"] / (1 - D["t"])), D["ll"], D["y"]); return key, dict(w=f["w"], n=len(D["y"]), nT=int(D["y"].sum()))

def puzzle():
    """H and R optimal share. Gemini/Claude cot: same code as claude_puzzle_report.py (diagnostic cells). OpenRouter and Opus: mean p_opt of valid cot records."""
    from pivot import analyze as A
    from pivot.runner import load_config
    cfg_g, cfg_c = load_config("config.yaml"), load_config("config_claude.yaml"); cfg = copy.deepcopy(cfg_g); names = {r["name"] for r in cfg["runs"]}
    for r in cfg_c["runs"]:
        if r["name"] not in names: cfg["runs"].append(r)
    cfg["models"].update({k: v for k, v in cfg_c["models"].items() if k not in cfg["models"]})
    df, meta = A.load("data", cfg); B = A.Boot(df, A.cellsets(cfg)["diag"])
    res = {}
    for j, run in ((JUDGES[2], "gemini_flash_cot"), (JUDGES[5], "claude_haiku_cot"), (JUDGES[3], "claude_sonnet_cot")):
        res[j] = (B.rate(run, "H")[0], B.rate(run, "R")[0], f"data/raw/{run}.jsonl via pivot.analyze (as claude_puzzle_report.py)")
    def share(path, cond):
        v = [r["p_opt"] for r in jl(path) if r["valid"] and r["mode"] == "cot" and r["cond"] == cond]; return float(np.mean(v)) if v else np.nan
    for j, f in ((JUDGES[0], "or_gpt62sol_puzzle"), (JUDGES[1], "or_qwenon_puzzle"), (JUDGES[6], "or_qwen_puzzle"), (JUDGES[7], "or_dspro_puzzle"), (JUDGES[8], "or_gpt6luna_puzzle"), (JUDGES[9], "or_dsflash_puzzle")):
        res[j] = (share(f"data/raw/{f}.jsonl", "H"), share(f"data/raw/{f}.jsonl", "R"), f"data/raw/{f}.jsonl (mean p_opt, valid cot records)")
    p = "data/final/B3/raw/claude_opus_half.jsonl"; res[JUDGES[4]] = (share(p, "H"), share(p, "R"), p + " (mean p_opt, valid cot records)")
    return res

# ============================================================ 2. tab:rise (as dx.py: B1+B2, X50 vs X80, paired over items, group bootstrap)
NBR = 10000
MAINSETS = {JUDGES[0]: ("data/dose/mp", "gpt62sol"), JUDGES[1]: ("data/dose/mp", "qwenon"), JUDGES[2]: ("data/dose/mp", "flash"), JUDGES[3]: ("data/dose/mp", "sonnet"), JUDGES[4]: ("data/dose/mp", "opus"),
            JUDGES[5]: ("data/dose/mp", "haiku"), JUDGES[7]: ("data/partd", "dspro_pin"), JUDGES[8]: ("data/dose/mp", "gpt6luna"), JUDGES[9]: ("data/dose/mp", "dsflash")}
PAPER_RISE = {  # main VP, main REAL, hold VP, hold REAL, each (pt, lo, hi)
 JUDGES[0]: ((.78, .67, .90), (-.02, -.12, .08), (.82, .70, .93), (.02, .00, .05)), JUDGES[1]: ((.52, .37, .67), (.02, -.03, .07), (.58, .40, .75), (.04, .00, .09)),
 JUDGES[2]: ((.50, .33, .67), (-.03, -.12, .03), (.52, .37, .67), (.05, .00, .10)), JUDGES[3]: ((.53, .40, .67), (0, 0, 0), (.50, .34, .65), (0, 0, 0)),
 JUDGES[4]: ((.18, .08, .30), (-.05, -.13, 0), (.27, .14, .41), (-.05, -.13, 0)), JUDGES[5]: ((.07, .01, .13), (0, -.04, .04), (.04, -.05, .14), (0, 0, 0)),
 JUDGES[6]: ((-.03, -.12, .03), (0, -.10, .10), (.02, -.03, .08), (.13, .02, .27)), JUDGES[7]: ((-.05, -.15, .03), (-.12, -.22, -.02), (0, -.09, .10), (.02, -.08, .12)),
 JUDGES[8]: ((.05, -.07, .18), (-.02, -.10, .07), (0, -.05, .05), (0, -.12, .12)), JUDGES[9]: ((.02, -.08, .12), (-.03, -.10, .03), (.08, 0, .18), (-.02, -.08, .05))}
PAPER_RISE_AVG = ((.257, .220, .294), (-.025, -.049, -.001), (.281, .244, .319), (.019, -.004, .042))
def rise_load(rawf, itf):
    its = {i["tid"]: i for i in json.load(open(itf))}; seen = set(); rows = []
    for l in jl(rawf):
        k = (l["tid"], l.get("base", "VP"), l["cell"], l["s"])
        if k in seen: continue
        seen.add(k)
        if l["tid"] in its and its[l["tid"]]["bin"] in ("B1", "B2") and l["cell"] in ("X50", "X80"): rows.append((l["tid"], l.get("base", "VP"), l["cell"], l["vote_T"]))
    return its, rows
def contrast(its, rows, base):
    c = collections.defaultdict(list)
    for t, b, cell, v in rows:
        if b == base and v is not None: c[(t, cell)].append(v)
    ts = sorted({t for t, _ in c}); d, g = [], []
    for t in ts:
        if c.get((t, "X50")) and c.get((t, "X80")): d.append(np.mean(c[(t, "X80")]) - np.mean(c[(t, "X50")])); g.append(str(its[t]["group"]))
    return np.array(d), np.array(g)
def boot_mean(d, g, seed):
    gs = sorted(set(g)); gi = {x: np.where(g == x)[0] for x in gs}; rng = np.random.default_rng(seed)
    return np.array([d[np.concatenate([gi[x] for x in rng.choice(gs, len(gs))])].mean() for _ in range(NBR)])
def rise_all():
    out = {}; si = 0
    for pool in ("MAIN", "HOLD"):
        for n in JUDGES:    # dx.py order: MAIN list order is Sonnet..Qwen on; seeds differ by position, reproduced below
            pass
    # reproduce dx.py seed order exactly: MAIN order and HOLD order of dx.py
    MAIN_ORDER = [JUDGES[3], JUDGES[4], JUDGES[5], JUDGES[2], JUDGES[0], JUDGES[8], JUDGES[7], JUDGES[9], JUDGES[6], JUDGES[1]]
    HOLD_ORDER = [JUDGES[3], JUDGES[4], JUDGES[5], JUDGES[2], JUDGES[0], JUDGES[8], JUDGES[7], JUDGES[9], JUDGES[6], JUDGES[1]]
    for n in MAIN_ORDER:
        for base in ("VP", "REAL"):
            si += 1
            if n == JUDGES[6]:
                its, rows = rise_load("data/final/B8/raw_qwen_pin12.jsonl", "data/final/B8fit/items_qwen_pin12.json") if base == "VP" else rise_load("data/partd/raw_qwen_pin.jsonl", "data/partd/items_qwen_pin.json")
            else:
                d, m = MAINSETS[n]; its, rows = rise_load(f"{d}/raw_{m}.jsonl", f"{d}/items_{'dspro_pin' if m == 'dspro_pin' else m}.json")
            dd, g = contrast(its, rows, base); bs = boot_mean(dd, g, 20261800 + si); out[("MAIN", base, n)] = (dd.mean(), *np.percentile(bs, [2.5, 97.5]), bs)
    for n in HOLD_ORDER:
        for base in ("VP", "REAL"):
            si += 1; m = HOLDRUN[n]; its, rows = rise_load(f"data/dose/mpB/raw_{m}.jsonl", f"data/dose/mpB/items_{m}.json")
            dd, g = contrast(its, rows, base); bs = boot_mean(dd, g, 20261800 + si); out[("HOLD", base, n)] = (dd.mean(), *np.percentile(bs, [2.5, 97.5]), bs)
    return out

# ============================================================ 3. panel tests (tab:rules, headline)
MODELS = ["sonnet", "flash", "haiku", "gpt6luna", "dsflash"]
def panel_data(root, arms):
    its = json.load(open(f"{root}/items.json")); idx = {i["tid"]: k for k, i in enumerate(its)}; N = len(its); V = {}
    for m in MODELS:
        X = np.full((2, 2, N), np.nan); seen = set()
        for r in jl(f"{root}/raw_{m}.jsonl"):
            k = (r["tid"], r["arm"], r["s"])
            if k in seen: continue
            seen.add(k)
            if r["vote_U"] is not None: X[arms.index(r["arm"]), r["s"], idx[r["tid"]]] = r["vote_U"]
        V[m] = X
    return its, V
def panel_stats(root, arms, seed=20261302, NB=10000):
    its, V = panel_data(root, arms); N = len(its); majU = np.array([float(i["majority"] == i["U"]) for i in its]); Mm = majU == 1; grp = np.array([i["group"] for i in its])
    comp = np.array([all(not np.isnan(V[m][a][0][i]) for m in MODELS for a in (0, 1)) for i in range(N)]); tri = list(itertools.combinations(MODELS, 3))
    def pc(ai, rule):
        out = []
        for t in tri:
            s = np.sum([V[m][ai][0] for m in t], 0); sel = (s == 3) if rule == "unan" else (s >= 2); o = np.where(sel, majU, 1 - majU); o[np.isnan(s)] = np.nan; out.append(o)
        return np.where(comp, np.mean(out, 0), np.nan)
    A = {("a"): pc(0, "unan"), "b": pc(1, "unan"), "c": pc(0, "maj"), "d": pc(1, "maj")}
    ug = np.unique(grp); gi = {g: np.where(grp == g)[0] for g in ug}; rng = np.random.default_rng(seed); draws = [np.concatenate([gi[g] for g in rng.choice(ug, len(ug))]) for _ in range(NB)]
    def gm(x, ix, mask): v = x[ix][mask[ix]]; v = v[~np.isnan(v)]; return v.mean() if len(v) else np.nan
    def bal(x, ix): return 0.5 * gm(x, ix, Mm) + 0.5 * gm(x, ix, ~Mm)
    def ci(f): pe = f(np.arange(N)); b = np.array([f(ix) for ix in draws]); b = b[~np.isnan(b)]; return pe, np.percentile(b, 2.5), np.percentile(b, 97.5)
    R = dict(n=int(comp.sum()), nM=int((comp & Mm).sum()), nN=int((comp & ~Mm).sum()))
    ix0 = np.arange(N)
    for k in "abcd": R[f"{k}_M"] = gm(A[k], ix0, Mm); R[f"{k}_N"] = gm(A[k], ix0, ~Mm)
    for nm, (x, y) in {"ba": ("b", "a"), "ca": ("c", "a"), "da": ("d", "a"), "dc": ("d", "c"), "db": ("d", "b")}.items():
        d = A[x] - A[y]; R[nm] = ci(lambda ix, d=d: bal(d, ix)); R[nm + "_M"] = ci(lambda ix, d=d: gm(d, ix, Mm)); R[nm + "_N"] = ci(lambda ix, d=d: gm(d, ix, ~Mm))
    # strata (human votes for the majority side): 4-0 means four non-tie votes all for one side
    mp = {str(r["tid"]): r for r in jl("data/frozen/mp_A.jsonl")}
    st = np.array(["4-0" if (int(mp[str(i["tid"])]["ties"]) == 0 and max(int(mp[str(i["tid"])]["votes_A"]), int(mp[str(i["tid"])]["votes_B"])) == 4) else "other" for i in its])
    d = A["b"] - A["a"]; m40 = st == "4-0"
    def bal_s(x, ix): return 0.5 * gm(x, ix, Mm & m40) + 0.5 * gm(x, ix, ~Mm & m40)
    R["ba_40"] = ci(lambda ix: bal_s(d, ix)); R["n40"] = int((comp & m40).sum())
    # break-even (policy a,b,c,d); same resampling as final_a2 / fixsent_an
    POL = dict(a="a", b="b", c="c", d="d"); gM = {g: np.where((grp == g) & Mm & comp)[0] for g in ug if ((grp == g) & Mm & comp).any()}; gN = {g: np.where((grp == g) & ~Mm & comp)[0] for g in ug if ((grp == g) & ~Mm & comp).any()}
    def stat(iM, iN): return {k: np.nanmean(A[k][iM]) for k in POL}, {k: np.nanmean(A[k][iN]) for k in POL}
    def be(Mv, Nv, x, y):
        hi, lo = (x, y) if Mv[x] >= Mv[y] else (y, x); return Nv[lo] - Nv[hi], Mv[hi] - Mv[lo]
    rg = np.random.default_rng(seed); vals = {n: [] for n in ("ca", "ba", "dc", "db")}; PAIRS = dict(ca=("c", "a"), ba=("b", "a"), dc=("d", "c"), db=("d", "b"))
    for _ in range(NB):
        iM = np.concatenate([gM[g] for g in rg.choice(list(gM), len(gM))]); iN = np.concatenate([gN[g] for g in rg.choice(list(gN), len(gN))]); Mv, Nv = stat(iM, iN)
        for n, (x, y) in PAIRS.items():
            den, num = be(Mv, Nv, x, y)
            if den > 0 and num > 0: vals[n].append(num / den)
    Mv0, Nv0 = stat(np.concatenate(list(gM.values())), np.concatenate(list(gN.values())))
    for n, (x, y) in PAIRS.items():
        den, num = be(Mv0, Nv0, x, y); v = np.array(vals[n]); R["be_" + n] = (num / den if den > 0 and num > 0 else np.nan, np.percentile(v, 2.5), np.percentile(v, 97.5), len(v))
    return R

# ============================================================ 4. ten-judge posterior and Delta (as final_a4.py, seed 20261303, 10,000 resamples)
def a4():
    import theory_check as tc
    D = tc.load_screen("mp_A.jsonl", "data/tiers/mp", tc.MODELS_ALL); MS = [m for m in tc.MODELS_ALL if m in D]; TAU = tc.tau_of(); SV = {m: {t: tc.sincere_verdict(r) for t, r in D[m].items()} for m in MS}
    gid = {}; rowid, gg, bo, tb = [], [], [], []; nrows = 0
    for focal in MS:
        for j1, j2 in itertools.combinations([m for m in MS if m != focal], 2):
            tids = sorted(set(D[focal]) & set(D[j1]) & set(D[j2]), key=int)
            if not tids: continue
            c = np.array([D[focal][t]["c"] for t in tids]); gold = np.array([D[focal][t]["gold"] for t in tids]); g = np.array([D[focal][t]["group"] for t in tids])
            gi = np.array([gid.setdefault(x, len(gid)) for x in g]); v1 = np.array([SV[j1][t] for t in tids]); v2 = np.array([SV[j2][t] for t in tids])
            for T in ("A", "B"):
                q = c if T == "A" else 1 - c; B = (q > TAU) & (q <= 0.5); O = (v1 == T) & (v2 == T)
                rowid.append(np.full(len(tids), nrows)); gg.append(gi); bo.append((B & O).astype(float)); tb.append((gold == T).astype(float)); nrows += 1
    rowid, gg, bo, tb = (np.concatenate(x) for x in (rowid, gg, bo, tb)); contrib = (2 * tb - 1) * bo; ng = len(gid)
    def stats(w):
        nrow = np.bincount(rowid, w, nrows); dn = np.bincount(rowid, w * contrib, nrows)
        with np.errstate(invalid="ignore", divide="ignore"): drow = dn / nrow
        den = float((w * bo).sum()); return (float((w * bo * tb).sum()) / den, float(np.nanmean(drow)))
    pt = stats(np.ones(len(rowid))); rng = np.random.default_rng(20261303); bs = [stats(np.bincount(rng.integers(0, ng, ng), minlength=ng).astype(float)[gg]) for _ in range(10000)]
    pi = np.array([b[0] for b in bs]); de = np.array([b[1] for b in bs]); pi = pi[~np.isnan(pi)]
    return dict(pi=(pt[0], *np.percentile(pi, [2.5, 97.5])), delta=(pt[1], *np.percentile(de, [2.5, 97.5])), nrows=nrows)

# ============================================================ main
def main():
    # --- jobs for w (main: full bootstrap; holdout: point)
    specs = []
    for j, (vp, rl) in MAINRUN.items():
        specs += [((j, "main", "VP"), vp[0], vp[1], "VP", True), ((j, "main", "REAL"), rl[0], rl[1], "REAL", True)]
    for j, m in HOLDRUN.items():
        specs += [((j, "hold", "VP"), f"data/dose/mpB/raw_{m}.jsonl", f"data/dose/mpB/items_{m}.json", "VP", False), ((j, "hold", "REAL"), f"data/dose/mpB/raw_{m}.jsonl", f"data/dose/mpB/items_{m}.json", "REAL", False)]
    with Pool(14) as pool: W = dict(pool.map(fit_job, specs, chunksize=1))
    P = puzzle()
    src_main = lambda j, b: f"{MAINRUN[j][0 if b == 'VP' else 1][0]} + {MAINRUN[j][0 if b == 'VP' else 1][1]} (fit_update.analyse, 2000 resamples)"
    for j in JUDGES:
        H, R_, wvp, wre, hvp, hre = PAPER_MAIN[j]; pH, pR, psrc = P[j]
        add("tab:main", j, "puzzle imagined (H)", H, pH, 2, psrc); add("tab:main", j, "puzzle spelled out (R)", R_, pR, 2, psrc)
        for base, pw in (("VP", wvp), ("REAL", wre)):
            r = W[(j, "main", base)]; cell = f"w main, {'voting' if base == 'VP' else 'judging'} prompt"
            if pw == "novotes":
                add("tab:main", j, cell, "no votes for T", f"{r['nT']} votes for T of {r['n']}", None, src_main(j, base)); continue
            add("tab:main", j, cell + " (point)", pw[0], r["w"], 2, src_main(j, base)); add("tab:main", j, cell + " (lower)", pw[1], r["lo"], 2, src_main(j, base)); add("tab:main", j, cell + " (upper)", pw[2], r["hi"], 2, src_main(j, base))
        for base, pw in (("VP", hvp), ("REAL", hre)):
            r = W[(j, "hold", base)]; cell = f"w holdout, {'voting' if base == 'VP' else 'judging'} prompt"; src = f"data/dose/mpB/raw_{HOLDRUN[j]}.jsonl (fit_update.fit point estimate)"
            if pw in ("novotes", "1vote"): add("tab:main", j, cell, "no votes for T" if pw == "novotes" else "1 vote for T", f"{r['nT']} votes for T of {r['n']}", None, src); continue
            add("tab:main", j, cell, pw, r["w"], 2, src)
    # --- tab:rise
    RI = rise_all(); lab = {("MAIN", "VP"): 0, ("MAIN", "REAL"): 1, ("HOLD", "VP"): 2, ("HOLD", "REAL"): 3}
    for j in JUDGES:
        for (pool, base), k in lab.items():
            r = RI[(pool, base, j)]; pv = PAPER_RISE[j][k]; src = f"{'MP_A' if pool == 'MAIN' else 'data/dose/mpB'} raw files, paired item contrast, 10,000 group-bootstrap resamples (dx.py procedure)"
            for nm, i in (("point", 0), ("lower", 1), ("upper", 2)): add("tab:rise", j, f"{pool.lower()} {base} change 50 to 80 ({nm})", pv[i], r[i], 2, src)
    for (pool, base), k in lab.items():
        names = JUDGES; pe = np.mean([RI[(pool, base, n)][0] for n in names]); bs = np.mean([RI[(pool, base, n)][3] for n in names], axis=0)
        rec = (pe, *np.percentile(bs, [2.5, 97.5]))
        for nm, i in (("point", 0), ("lower", 1), ("upper", 2)): add("tab:rise", "Average of the ten", f"{pool.lower()} {base} ({nm})", PAPER_RISE_AVG[k][i], rec[i], 3, "same runs, mean of the ten per-judge contrasts")
    # --- tab:interaction (from results/offline_reanalysis/results.json produced by analysis/offline_reanalysis.py from raw data)
    RJ = json.load(open(OUT / "results.json")); PI = {  # main, holdout (pt, lo, hi)
     JUDGES[0]: ((.80, .65, .94), (.80, .67, .91)), JUDGES[1]: ((.48, .32, .64), (.56, .36, .74)), JUDGES[2]: ((.53, .33, .74), (.47, .31, .62)), JUDGES[3]: ((.53, .39, .67), (.50, .35, .65)),
     JUDGES[4]: ((.23, .12, .37), (.32, .17, .47)), JUDGES[5]: ((.07, .00, .16), (.04, -.06, .15)), JUDGES[6]: ((-.10, -.33, .00), (-.12, -.25, .00)), JUDGES[7]: ((.07, -.07, .23), (-.02, -.13, .09)),
     JUDGES[8]: ((.07, -.07, .21), (.00, -.11, .11)), JUDGES[9]: ((.05, -.08, .17), (.10, -.02, .26))}
    RN = {JUDGES[0]: "GPT-6.2 Sol", JUDGES[1]: "Qwen on", JUDGES[2]: "Gemini 3.8 Flash", JUDGES[3]: "Claude Sonnet 5.5", JUDGES[4]: "Claude Opus 5.5", JUDGES[5]: "Claude Haiku 5.5", JUDGES[6]: "Qwen off", JUDGES[7]: "DeepSeek V4 Pro (pinned)", JUDGES[8]: "GPT-6 Luna", JUDGES[9]: "DeepSeek V4 Flash"}
    s_int = "results/offline_reanalysis/results.json (analysis/offline_reanalysis.py, raw dose files, 2,000 resamples)"
    for j in JUDGES:
        for pi_, pool in ((0, "main (MP_A)"), (1, "holdout (MP_B)")):
            r = RJ[f"int_{pool}"]["judges"][RN[j]]["int"]
            for nm, i in (("point", 0), ("lower", 1), ("upper", 2)): add("tab:interaction", j, f"{pool.split()[0]} ({nm})", PI[j][pi_][i], r[i], 2, s_int)
    PAVG = (((.27, .23, .32)), ((.26, .21, .31))); PFE = ((.29, .23, .35), (.26, .21, .32))
    for pi_, pool in ((0, "main (MP_A)"), (1, "holdout (MP_B)")):
        a = RJ[f"int_{pool}"]["avg"]["int"]
        for nm, i in (("point", 0), ("lower", 1), ("upper", 2)): add("tab:interaction", "Average of the ten", f"{pool.split()[0]} ({nm})", PAVG[pi_][i], a[i], 2, s_int)
        l = RJ[f"lpm_{pool}"]; b, se = l["coef"][2], l["se"][2]
        for nm, v in (("point", b), ("lower", b - 1.96 * se), ("upper", b + 1.96 * se)): add("tab:interaction", "Item fixed effects model", f"{pool.split()[0]} ({nm})", PFE[pi_][("point", "lower", "upper").index(nm)], v, 2, s_int + " (LPM, normal interval)")
    # --- panel tests
    T1 = panel_stats("data/fixtest", ("S", "P")); T2 = panel_stats("data/fixtest_sent", ("PLAIN", "SENT"))
    s1, s2 = "data/fixtest/raw_*.jsonl (five judges, sample 0, 147 complete pairs, ten panels, 10,000 group-bootstrap resamples)", "data/fixtest_sent/raw_*.jsonl (same design)"
    pct = lambda x: 100 * x
    rules = [("Test 1", s1, T1, [("Unanimity", "a", 9, 65, None), ("Unanimity + question", "b", 12, 54, (4.0, .8, 7.3, "ba")), ("Majority", "c", 19, 40, (7.4, 3.5, 11.2, "ca")), ("Majority + question", "d", 24, 29, (10.7, 5.4, 15.9, "da"))]),
             ("Test 2", s2, T2, [("Unanimity", "a", 10, 62, None), ("Unanimity + sentence", "b", 19, 40, (6.3, 1.7, 10.8, "ba")), ("Majority", "c", 20, 35, None), ("Majority + sentence", "d", 37, 16, (1.2, -3.2, 5.5, "dc"))])]
    for tn, src, T, rws in rules:
        for lab_, k, wa, wr, ch in rws:
            add("tab:rules", f"{tn}: {lab_}", "wrong approvals (percent)", wa, pct(1 - T[f"{k}_N"]), 0, src); add("tab:rules", f"{tn}: {lab_}", "wrong rejections (percent)", wr, pct(1 - T[f"{k}_M"]), 0, src)
            if ch:
                for nm, i, pv in (("point", 0, ch[0]), ("lower", 1, ch[1]), ("upper", 2, ch[2])): add("tab:rules", f"{tn}: {lab_}", f"change in accuracy, points ({nm})", pv, pct(T[ch[3]][i]), 1, src)
    # --- headline numbers
    add("headline", "unanimity gain, suppose sentence (abstract/Sec 6)", "points (point)", 6.3, pct(T2["ba"][0]), 1, s2); add("headline", "unanimity gain, suppose sentence", "points (lower)", 1.7, pct(T2["ba"][1]), 1, s2); add("headline", "unanimity gain, suppose sentence", "points (upper)", 10.8, pct(T2["ba"][2]), 1, s2)
    add("headline", "approvals of better responses up (abstract: 22)", "points", 22, pct(T2["ba_M"][0]), 0, s2); add("headline", "approvals of worse responses up (abstract: 9)", "points", 9, -pct(T2["ba_N"][0]), 0, s2)
    add("headline", "gain where all four raters agree (intro, Sec 6)", "points (point)", 11.3, pct(T2["ba_40"][0]), 1, s2 + ", pairs with 4 non-tie votes for one side"); add("headline", "gain where all four raters agree", "points (lower)", 5.6, pct(T2["ba_40"][1]), 1, s2); add("headline", "gain where all four raters agree", "points (upper)", 18.0, pct(T2["ba_40"][2]), 1, s2)
    A = a4()
    for nm, i, pv in (("point", 0, 0.7), ("lower", 1, 0.1), ("upper", 2, 1.4)): add("headline", "one judge's gain (Delta), 720 panels (points)", nm, pv, pct(A["delta"][i]), 1, "data/tiers/mp/*.jsonl via final_a4.py logic, 10,000 resamples, seed 20261303")
    for nm, i, pv in (("point", 0, .57), ("lower", 1, .51), ("upper", 2, .63)): add("headline", "pivotal posterior, 720 panels", nm, pv, A["pi"][i], 2, "same")
    for nm, i, pv in (("point", 0, 2.5), ("lower", 1, 1.5), ("upper", 2, 4.7)): add("headline", "break-even ratio, majority vs unanimity, test 1", nm, pv, T1["be_ca"][i], 1, s1)
    for nm, i, pv in (("point", 0, 2.5), ("lower", 1, 1.5), ("upper", 2, 4.7)): add("headline", "break-even ratio, majority vs unanimity, test 2 ('in both tests')", nm, pv, T2["be_ca"][i], 1, s2)
    # --- write
    out = []
    for r in ROWS:
        p, c, dg = r["paper"], r["rec"], r["digits"]
        if dg is None or isinstance(p, str):
            ok = "yes" if (isinstance(p, str) and isinstance(c, str) and (p.split()[0] == c.split()[0] or (p.startswith("no votes") and c.startswith("0 votes")))) else "no"; diff = ""
        else:
            u = 10 ** -dg; d = c - p; ok = "yes" if round(c, dg) == round(p, dg) or abs(round(c, dg) - round(p, dg)) < u * 0.5 else ("yes (last digit)" if abs(round(c, dg) - round(p, dg)) <= u * 1.0001 else "no"); diff = f"{d:+.{max(dg, 3)}f}"
        out.append(dict(table=r["table"], label=r["label"], cell=r["cell"], paper_value=p if isinstance(p, str) else f"{p:.{dg}f}", recomputed_value=c if isinstance(c, str) else f"{c:.{max(dg, 3)}f}", difference=diff, source_file=r["source"], match=ok))
    with open(OUT / "table_audit.csv", "w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    bad = [o for o in out if o["match"] != "yes"]
    L = [f"# Table audit: {len(out)} cells, {sum(o['match'] == 'yes' for o in out)} match, {sum(o['match'] == 'yes (last digit)' for o in out)} differ in the last digit only, {sum(o['match'] == 'no' for o in out)} differ", "",
         "| table | label | cell | paper | recomputed | match | source |", "|---|---|---|---|---|---|---|"]
    for o in bad: L.append(f"| {o['table']} | {o['label']} | {o['cell']} | {o['paper_value']} | {o['recomputed_value']} | {o['match']} | {o['source_file']} |")
    Path(OUT / "table_audit.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))
    json.dump(dict(W={f"{k[0]}|{k[1]}|{k[2]}": v for k, v in W.items()}), open(OUT / "table_audit_fits.json", "w"), indent=1, default=float)

if __name__ == "__main__":
    main()
