"""python fill_fit.py B2|B5 : rates per cell (dose.analyze machinery, written to a separate folder), w and beta (fit_update), classes."""
import sys, json, shutil, collections, numpy as np
from pathlib import Path
import dose
which = sys.argv[1]
if which == "B2": src, tiers, root, models = "mp_A", Path("data/tiers/mp"), Path("data/final/B2fit"), ["opus", "haiku"]; srcdir = Path("data/dose/mp")
else: src, tiers, root, models = "mp_B", Path("data/tiers/mpB"), Path("data/final/B5fit"), ["qwenon_pin"]; srcdir = Path("data/dose/mpB")
root.mkdir(parents=True, exist_ok=True)
for m in models:
    shutil.copy(srcdir / f"items_{m}.json", root / f"items_{m}.json")
    seen, keep = set(), []
    for l in open(srcdir / f"raw_{m}.jsonl", encoding="utf-8"):
        if not l.strip(): continue
        r = json.loads(l); k = (r["tid"], r["base"], r["cell"], r["s"])
        if k in seen: continue
        seen.add(k); keep.append(l if l.endswith("\n") else l + "\n")
    open(root / f"raw_{m}.jsonl", "w", encoding="utf-8").writelines(keep)  # first record per call key (duplicates from concurrent launches dropped)
    print(m, "records kept", len(keep))
dose.set_source(src); dose.analyze(root, tiers)
import fit_update as fu
fu.NB = 2000; out = {}
for m in models:
    for base in ("VP", "REAL"):
        D = fu.load("MP_A" if src == "mp_A" else "MP_B", m, str(root), base)
        a = fu.analyse(D) if len(D["y"]) and len(set(D["y"])) > 1 else dict(not_identified=True, n=len(D["y"]))
        a["reading"] = fu.reading(a); out[f"{m}|{base}"] = a; print(m, base, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in a.items() if k in ("n", "items", "w", "w_ci", "beta", "beta_ci", "reading", "bound")}, flush=True)
json.dump(out, open(f"data/final/{which}_fits.json", "w"), indent=1, default=float)
