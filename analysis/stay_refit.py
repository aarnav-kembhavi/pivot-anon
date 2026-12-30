"""Offline (no model calls, no keys). Refit w (Eq. 2, X50..X95) on B1+B2 items only vs all items (incl. STAY), main pool, every judge and prompt.
Same code as the paper's fits: fit_update.analyse (cluster bootstrap over items, NB=2000, SEED 20261221). Exploratory/post hoc.
Run: PYTHONPATH=. python -W ignore analysis/stay_refit.py"""
import json, sys, collections
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "."); sys.path.insert(0, "analysis")
import fit_update as fu
import table_audit as ta

def job(spec):
    j, bi, base, mode = spec
    rawf, itf = ta.MAINRUN[j][bi]
    D = ta.load_fu(rawf, itf, base)
    if mode == "b12":
        k = np.isin(D["bin"], ["B1", "B2"]); D = {a: v[k] for a, v in D.items()}
    nstay = int((D["bin"] == "STAY").sum()); items = len(set(D["tid"]))
    if len(D["y"]) == 0 or D["y"].min() == D["y"].max():
        return spec, dict(ni=True, n=len(D["y"]), nT=int(D["y"].sum()), items=items, nstay_rows=nstay)
    a = fu.analyse(D)
    return spec, dict(w=a["w"], lo=a["w_ci"][0], hi=a["w_ci"][1], beta=a["beta"], n=a["n"], items=a["items"], nT=int(D["y"].sum()), nstay_rows=nstay, bound=a["bound"])

if __name__ == "__main__":
    specs = [(j, bi, base, mode) for j in ta.JUDGES for bi, base in ((0, "VP"), (1, "REAL")) for mode in ("all", "b12")]
    with Pool(14) as p: res = dict(p.map(job, specs))
    out = []
    for j in ta.JUDGES:
        for bi, base in ((0, "VP"), (1, "REAL")):
            a, b = res[(j, bi, base, "all")], res[(j, bi, base, "b12")]
            out.append(dict(judge=j, prompt=base, all=a, b12=b))
    json.dump(out, open("results/stay_refit/results.json", "w"), indent=1)
    f = lambda r: "no fit (n=%d, nT=%d)" % (r["n"], r["nT"]) if r.get("ni") else "%.3f [%.3f, %.3f]" % (r["w"], r["lo"], r["hi"])
    print("| judge | prompt | STAY rows | items all/B1B2 | w all items | w B1+B2 | change |"); print("|---|---|---|---|---|---|---|")
    for o in out:
        a, b = o["all"], o["b12"]; d = "" if a.get("ni") or b.get("ni") else "%+.3f" % (b["w"] - a["w"])
        print(f"| {o['judge']} | {o['prompt']} | {a['nstay_rows']} | {a['items']}/{b['items']} | {f(a)} | {f(b)} | {d} |")
