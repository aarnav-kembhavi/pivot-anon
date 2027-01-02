"""W5: Eq. 2 fit over X<=80 for MultiPref (MP_A) Opus and Haiku, voting and judging, plus the X=50 to 80 change over fitted items.
Same code as final_a1.py: fit_update.analyse (prompt-group cluster bootstrap, 2,000 resamples, SEED 20261301) for both the all-X and X<=80 fits;
change 50 to 80 = contrast() copied from final_a1.py (10,000 resamples, seed 20261301). No API calls.
Run from repo root: python analysis/w5_wx80_opus_haiku.py"""
import json, sys
sys.path.insert(0, ".")
import numpy as np
import fit_update as fu

fu.NB = 2000; fu.SEED = 20261301
FULL = dict(fu.XS); SUB = {k: v for k, v in FULL.items() if k != "X95"}


def contrast(D, cell_hi, cell_lo, nb=10000):
    tids = np.unique(D["tid"]); rows = {}
    for t in tids:
        s = D["tid"] == t; rows[t] = (D["grp"][s][0], {c: D["y"][s & (D["cell"] == c)] for c in (cell_hi, cell_lo)})
    items = [t for t in tids if len(rows[t][1][cell_hi]) and len(rows[t][1][cell_lo])]
    d = np.array([rows[t][1][cell_hi].mean() - rows[t][1][cell_lo].mean() for t in items]); g = np.array([rows[t][0] for t in items]); ug = np.unique(g); gi = {x: np.where(g == x)[0] for x in ug}
    rng = np.random.default_rng(20261301); b = np.array([d[np.concatenate([gi[x] for x in rng.choice(ug, len(ug))])].mean() for _ in range(nb)])
    return dict(est=float(d.mean()), lo=float(np.percentile(b, 2.5)), hi=float(np.percentile(b, 97.5)), n_items=len(items))


def f2(x):
    s = f"{abs(x):.2f}"; return f"$-{s}$" if x < 0 and s != "0.00" else s


def fw(a):
    if a.get("not_identified"): return "no votes for $\\T$"
    lo = "$<\\!-2$" if a["w_ci"][0] < -2 else f2(a["w_ci"][0])
    return f"{f2(a['w'])} [{lo}, {f2(a['w_ci'][1])}]"


out = {}; rows = []
for m, nm in (("opus", "Opus"), ("haiku", "Haiku")):
    for base, pr in (("VP", "voting"), ("REAL", "judging")):
        fu.XS = FULL; Df = fu.load("MP_A", m, "data/dose/mp", base); full = fu.analyse(Df); ch = contrast(Df, "X80", "X50")
        fu.XS = SUB; D = fu.load("MP_A", m, "data/dose/mp", base); sub = fu.analyse(D)
        fu.XS = FULL
        out[f"MP_A|{m}|{base}"] = dict(n_full=int(len(Df["y"])), n_sub=int(len(D["y"])), items=int(len(set(D["tid"]))), full=full, sub=sub, change=ch)
        sg = "+" if ch["est"] >= 0 else "-"
        chs = f"${sg}{abs(ch['est']):.2f}$ [{f2(ch['lo'])}, {f2(ch['hi'])}]" if ch["est"] else f"0.00 [{f2(ch['lo'])}, {f2(ch['hi'])}]"
        rows.append(f"MP & {nm} & {pr} & {fw(full)} & {fw(sub)} & {chs} \\\\")
        print(rows[-1], f"  (votes all/X<=80: {len(Df['y'])}/{len(D['y'])}, items {ch['n_items']}, bound flags full/sub: {full.get('bound')}/{sub.get('bound')})", flush=True)
json.dump(out, open("results/w5_wx80_opus_haiku.json", "w"), indent=1, default=float)
open("results/w5_wx80_opus_haiku.tex", "w").write("\n".join(rows) + "\n")
