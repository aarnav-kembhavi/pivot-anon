"""A5: full rate table (share of valid votes for T), plan reports/plans/FINAL_PART_A.md. No API calls."""
import json, collections
import numpy as np
SETS = [("POOL_A", m, "data/dose") for m in ("haiku", "sonnet", "opus")] + [("MP_A", m, "data/dose/mp") for m in ("sonnet", "flash", "gpt62sol", "gpt6luna", "dsflash", "dspro", "qwen", "qwenon")] + [("MP_B", m, "data/dose/mpB") for m in ("sonnet", "flash", "gpt62sol")]
CELLS = ["NR", "X50", "X65", "X80", "X95", "MAJ"]
out = {}; L = ["# A5. Share of valid votes for T (STAY items excluded)", "", "Each cell: share (valid votes T / valid votes). B1 = t 0.10 to 0.17, B2 = t 0.30 to 0.45, pooled = B1 + B2. Source: data/dose*/raw_<judge>.jsonl.", "",
               "| pool | judge | framing | scope | NR | X50 | X65 | X80 | X95 | MAJ |", "|---|---|---|---|---|---|---|---|---|---|"]
for src, m, d in SETS:
    its = {i["tid"]: i for i in json.load(open(f"{d}/items_{m}.json"))}; rows = [json.loads(l) for l in open(f"{d}/raw_{m}.jsonl", encoding="utf8")]
    for base in ("VP", "REAL"):
        for scope in ("pooled", "B1", "B2"):
            cells = []; rec = {}
            for c in CELLS:
                rs = [r for r in rows if r["base"] == base and r["cell"] == c and r["tid"] in its and its[r["tid"]]["bin"] in (("B1", "B2") if scope == "pooled" else (scope,))]
                v = [r["vote_T"] for r in rs if r["vote_T"] is not None]; tot = len(rs); rec[c] = dict(T=int(sum(v)), valid=len(v), calls=tot, rate=(sum(v) / len(v) if v else None))
                cells.append(f"{sum(v) / len(v):.2f} ({sum(v)}/{len(v)})" if v else "n/a")
            out[f"{src}|{m}|{base}|{scope}"] = rec; L.append(f"| {src} | {m} | {base} | {scope} | " + " | ".join(cells) + " |")
json.dump(out, open("data/final/A5.json", "w"), indent=1)
# paper value check: find cells whose four rates match
def find(target, label):
    hits = []
    for k, rec in out.items():
        for seq in (["X50", "X65", "X80", "X95"], ["NR", "X50", "X65", "X80"], ["X65", "X80", "X95", "MAJ"], ["NR", "X50", "X80", "X95"], ["X50", "X80", "X95", "MAJ"]):
            r = [rec[c]["rate"] for c in seq]
            if all(x is not None for x in r) and all(abs(round(x, 2) - t) < 0.0051 for x, t in zip(r, target)): hits.append((k, seq, [round(x, 3) for x in r]))
    return hits
chk = {"flash": find([0.17, 0.13, 0.13, 0.13], "flash"), "sol": find([0.23, 0.22, 0.22, 0.17], "sol")}
L += ["", "## Paper value check", ""]
for nm, t in (("Flash judge template 0.17, 0.13, 0.13, 0.13", chk["flash"]), ("Sol judge template 0.23, 0.22, 0.22, 0.17", chk["sol"])):
    L.append(f"- {nm}: " + ("; ".join(f"{k} cells {s}: {r}" for k, s, r in t) if t else "no judge / scope / four-cell sequence in the raw data reproduces these four values"))
json.dump(chk, open("data/final/A5_check.json", "w"), indent=1)
open("data/final/A5.md", "w", encoding="utf8").write("\n".join(L)); print("\n".join(L[-6:]))
for k in ("MP_A|flash|REAL|pooled", "MP_A|gpt62sol|REAL|pooled", "MP_A|flash|REAL|B1", "MP_A|gpt62sol|REAL|B1", "MP_A|flash|REAL|B2", "MP_A|gpt62sol|REAL|B2"): print(k, {c: (round(v["rate"], 2) if v["rate"] is not None else None) for c, v in out[k].items()})
