"""Q3: majority with instructed judges (d) on the 147 complete items. No API calls. Uses the Set class of final_a2.py."""
import json, numpy as np
src = open("final_a2.py", encoding="utf8").read().split("old = Set(")[0]; exec(src)
new = Set(complete); dr = new.boot(); A = new.arr
A["dc"] = A["d"] - A["c"]; A["da"] = A["d"] - A["a"]; A["db"] = A["d"] - A["b"]; A["gap"] = (A["b"] - A["a"]) - (A["d"] - A["c"])
o = {k: new.ci(lambda ix, k=k: new.wm(A[k], ix), dr) for k in ("dc", "da", "db", "ba", "ca", "gap")}
o["cells"] = {k: [new.ci(lambda ix, k=k: new.gm(A[k], ix, 1), dr), new.ci(lambda ix, k=k: new.gm(A[k], ix, 0), dr)] for k in "abcd"}
o["n_M"], o["n_N"] = int(new.M.sum()), int((~new.M).sum())
a3 = json.load(open("data/final/A2A3.json"))["A3"]["pairs"]; o["breakeven_d_vs_b"] = a3["d vs b: majority instructed against unanimity instructed"]
json.dump(o, open("data/final/Q3.json", "w"), indent=1, default=float)
for k, v in o.items(): print(k, v if not isinstance(v, list) else [round(x, 3) for x in v])
