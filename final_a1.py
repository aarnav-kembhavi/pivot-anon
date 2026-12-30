"""A1: refit without X95 (plan reports/plans/FINAL_PART_A.md). No API calls."""
import json, sys, numpy as np
from pathlib import Path
import fit_update as fu

SETS = [("POOL_A", m, "data/dose") for m in ("haiku", "sonnet", "opus")] + [("MP_A", m, "data/dose/mp") for m in ("sonnet", "flash", "gpt62sol", "gpt6luna", "dsflash", "dspro", "qwen", "qwenon")] + [("MP_B", m, "data/dose/mpB") for m in ("sonnet", "flash", "gpt62sol")]
NAMES = dict(fu.NAMES); fu.NB = 2000; fu.SEED = 20261301
ORIG = json.load(open("data/fit/fit_all.json"))
FULL = dict(fu.XS); SUB = {k: v for k, v in FULL.items() if k != "X95"}
out = {}
PART = int(sys.argv[1]); NPART = int(sys.argv[2])
JOBS = [(s, b) for s in SETS for b in ("VP", "REAL")]; JOBS = [j for k, j in enumerate(JOBS) if k % NPART == PART]


def contrast(D, cell_hi, cell_lo, only_b2=False, nb=10000):
    tids = np.unique(D["tid"]); rows = {}
    for t in tids:
        s = D["tid"] == t; rows[t] = (D["bin"][s][0], D["grp"][s][0], {c: D["y"][s & (D["cell"] == c)] for c in (cell_hi, cell_lo)})
    items = [t for t in tids if len(rows[t][2][cell_hi]) and len(rows[t][2][cell_lo]) and (not only_b2 or rows[t][0] == "B2")]
    if not items: return None
    d = np.array([rows[t][2][cell_hi].mean() - rows[t][2][cell_lo].mean() for t in items]); g = np.array([rows[t][1] for t in items]); ug = np.unique(g); gi = {x: np.where(g == x)[0] for x in ug}
    rng = np.random.default_rng(20261301); b = np.array([d[np.concatenate([gi[x] for x in rng.choice(ug, len(ug))])].mean() for _ in range(nb)])
    return dict(est=float(d.mean()), lo=float(np.percentile(b, 2.5)), hi=float(np.percentile(b, 97.5)), n_items=len(items))


for (src, m, d), base in JOBS:
    if True:
        key = f"{src}|{m}|{base}"
        fu.XS = FULL; Df = fu.load(src, m, d, base)
        old = ORIG.get(key) if src != "MP_B" else fu.analyse(Df)
        fu.XS = SUB; D = fu.load(src, m, d, base); new = fu.analyse(D)
        rec = dict(key=key, n_full=int(len(Df["y"])), n_sub=int(len(D["y"])), old=old, new=new)
        # log likelihood of both parameter sets on the shared cells (X50 to X80)
        if old and not old.get("not_identified") and new and not new.get("not_identified"):
            lt = np.log(D["t"] / (1 - D["t"])); ll, y = D["ll"], D["y"]
            rec["ll_old_params"] = -fu.nll([old["beta"], old["w"]], lt, ll, y); rec["ll_new_params"] = -fu.nll([new["beta"], new["w"]], lt, ll, y)
        fu.XS = FULL
        rec["x80_minus_x50_all"] = contrast(Df, "X80", "X50"); rec["x80_minus_x50_B2"] = contrast(Df, "X80", "X50", True)
        out[key] = rec; print(key, "done", flush=True)
        json.dump(out, open(f"data/final/A1_part{PART}.json", "w"), indent=1, default=float)
