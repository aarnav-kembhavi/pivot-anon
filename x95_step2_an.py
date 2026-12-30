import json, numpy as np
from fillstats import *
ITEMS = json.load(open("data/dose/mp/items_sonnet.json")); L = []; out = {}
NAME = {"sonnet": "Claude Sonnet 5.5", "flash": "Gemini 3.8 Flash"}
for mname in ("sonnet", "flash"):
    R0 = [json.loads(l) for l in open(f"data/final/X95S2/raw_{mname}.jsonl", encoding="utf8")]; seen = set(); R = []
    for r in R0:
        k = (r["tid"], r["X"], r["sent"], r["s"])
        if k not in seen: seen.add(k); R.append(r)      # a double launch wrote some calls twice: the first record of each key is used
    L.append(f"({mname}: {len(R0)} records in file, {len(R)} distinct calls used)")
    key = lambda r: (r["X"], r["sent"]); C = {c: item_rates(R, key, ITEMS, c) for c in [(80, 0), (95, 0), (50, 1), (80, 1), (95, 1)]}
    L += [f"### {NAME[mname]}", "", "| cell | rate of voting T [95% CI] | calls (truncated / unparsed) |", "|---|---|---|"]
    res = {}
    for c, lab in (((80, 0), "X80 without"), ((95, 0), "X95 without"), ((50, 1), "X50 with"), ((80, 1), "X80 with"), ((95, 1), "X95 with")):
        t = boot(ITEMS, lambda ix, a=C[c]: m(a, ix)); n, tr, un = counts([r for r in R if key(r) == c]); res[f"{c[0]}_{c[1]}"] = t; L.append(f"| {lab} | {fmtr(t)} | {n} ({tr} / {un}) |")
    def con(name, f): t = boot(ITEMS, f); res[name] = t; return f"| {name} | {fmt(t)} |"
    L += ["", "| contrast (paired over 30 items) | change [95% CI] |", "|---|---|",
          con("X95 minus X80 without sentence", lambda ix: m(C[(95, 0)], ix) - m(C[(80, 0)], ix)),
          con("X95 minus X80 with sentence", lambda ix: m(C[(95, 1)], ix) - m(C[(80, 1)], ix)),
          con("sentence effect on the 80 to 95 change (with minus without)", lambda ix: (m(C[(95, 1)], ix) - m(C[(80, 1)], ix)) - (m(C[(95, 0)], ix) - m(C[(80, 0)], ix))),
          con("X80 minus X50 with sentence", lambda ix: m(C[(80, 1)], ix) - m(C[(50, 1)], ix)),
          con("X95 minus X50 with sentence", lambda ix: m(C[(95, 1)], ix) - m(C[(50, 1)], ix)), ""]
    for b in ("B1", "B2"):
        sub = [i for i in ITEMS if i["bin"] == b]; ix = [k for k, i in enumerate(ITEMS) if i["bin"] == b]
        L.append(f"By bin {b} ({len(sub)} items): " + ", ".join(f"{lab} {np.nanmean(C[c][ix]):.2f}" for c, lab in (((80, 0), "X80 w/o"), ((95, 0), "X95 w/o"), ((50, 1), "X50 with"), ((80, 1), "X80 with"), ((95, 1), "X95 with"))))
    L.append(""); out[mname] = res
json.dump(out, open("data/final/X95S2.json", "w"), indent=1)
open("data/final/X95S2_section.md", "w", encoding="utf8").write("\n".join(L)); print("\n".join(L))
