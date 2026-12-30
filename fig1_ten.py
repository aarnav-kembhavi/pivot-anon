"""Figure 1 check for all ten MP_A judges (no API): rates with B1+B2 only versus all items (incl. STAY), and item counts. python fig1_ten.py"""
import json, collections
from pathlib import Path
D = Path("data/dose/mp")
J = [("sonnet", "Claude Sonnet 5.5"), ("flash", "Gemini 3.8 Flash"), ("gpt62sol", "GPT-6.2 Sol"), ("opus", "Claude Opus 5.5"), ("haiku", "Claude Haiku 5.5"), ("gpt6luna", "GPT-6 Luna"), ("dspro", "DeepSeek V4 Pro"), ("dsflash", "DeepSeek V4 Flash"), ("qwen", "Qwen3.8 27B off"), ("qwenon", "Qwen3.8 27B on")]
L = ["# Figure 1 check, all ten MP_A judges (data/dose/mp, first record per call key; no API calls)", "", "T rate = T votes / valid votes pooled over items and 2 samples. 'B1+B2' excludes STAY items, 'all' includes them. Items = B1 / B2 / STAY in the judge's item file.", "",
     "| judge | items B1 / B2 / STAY | base | pooling | X50 | X65 | X80 | X95 | valid votes per cell | max difference all minus B1+B2 |", "|---|---|---|---|---|---|---|---|---|---|"]
for m, nm in J:
    its = {i["tid"]: i for i in json.load(open(D / f"items_{m}.json"))}; nb = collections.Counter(i["bin"] for i in its.values())
    seen = set(); rec = []
    for l in open(D / f"raw_{m}.jsonl", encoding="utf8"):
        if not l.strip(): continue
        r = json.loads(l); k = (r["tid"], r["base"], r["cell"], r["s"])
        if k in seen: continue
        seen.add(k); rec.append(r)
    for base in ("VP", "REAL"):
        out = {}
        for pool, sel in (("all", lambda b: True), ("B1+B2", lambda b: b != "STAY")):
            row = []; nv = []
            for c in ("X50", "X65", "X80", "X95"):
                v = [r["vote_T"] for r in rec if r["base"] == base and r["cell"] == c and r["vote_T"] is not None and r["tid"] in its and sel(its[r["tid"]]["bin"])]
                row.append(sum(v) / len(v) if v else float("nan")); nv.append(len(v))
            out[pool] = (row, nv)
        diff = max(abs(a - b) for a, b in zip(out["all"][0], out["B1+B2"][0]))
        for pool in ("all", "B1+B2"):
            row, nv = out[pool]
            L.append(f"| {nm} | {len(its)} ({nb['B1']} / {nb['B2']} / {nb['STAY']}) | {base} | {pool} | " + " | ".join(f"{x:.3f}" for x in row) + f" | {'/'.join(map(str, sorted(set(nv))))} | {diff:.3f} |" if pool == "all" else f"| | | {base} | {pool} | " + " | ".join(f"{x:.3f}" for x in row) + f" | {'/'.join(map(str, sorted(set(nv))))} | |")
L += ["", "Reading: judges with STAY items (Flash, Sol, and any other row with STAY above 0) have different rates under the two poolings; Sonnet, Opus and Haiku have no STAY items so the two poolings coincide. Figure 1 values reproduce with ALL items (reports/FIG1_CHECK.md)."]
Path("reports/FIG1_TEN.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))
