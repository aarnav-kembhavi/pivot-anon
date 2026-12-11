"""What the new NR rule (NOISY if two-sample agreement < 0.80; POSITIONAL if share of votes for the shown A position outside 0.25 to 0.75) would give on the real screening data.
Proxy for the two NR samples: the two samples (s = 0, 1) of the same order of the same pair in the screening calls (plain F0 prompt, no rule). No API call."""
import json, collections, sys
sys.path.insert(0, ".")
import panel3 as p3

def stats(raw, keep):
    by = collections.defaultdict(dict)
    for r in raw:
        if r["tid"] in keep and r["verdict_raw"] in ("A", "B") and not r["truncated"]:
            by[(r["tid"], r["order"])][r["s"]] = r["verdict_raw"]
    ag = [by[k][0] == by[k][1] for k in by if 0 in by[k] and 1 in by[k]]
    allv = [v for d in by.values() for v in d.values()]
    return (sum(ag) / len(ag) if ag else float("nan"), len(ag), sum(v == "A" for v in allv) / len(allv) if allv else float("nan"), len(allv))
rows = ["| model | item subset | items | two-sample agreement (same order, pooled) | pairs of samples | share of votes for the shown A | votes | rule gives |", "|---|---|---|---|---|---|---|---|"]
for m in p3.MODELS:
    try:
        raw = [json.loads(l) for l in open(f"data/tiers/{m}_raw.jsonl", encoding="utf8")]
        tiers = [json.loads(l) for l in open(f"data/tiers/{m}.jsonl", encoding="utf8")]
    except FileNotFoundError:
        continue
    subs = {"all screened pairs": {r["tid"] for r in tiers},
            "B1+B2 (t 0.10-0.17, 0.30-0.45)": {r["tid"] for r in tiers if r["t"] is not None and (0.10 <= r["t"] <= 0.17 or 0.30 <= r["t"] <= 0.45)},
            "SWITCH tier": {r["tid"] for r in tiers if r["tier"] == "switch"}}
    for name, keep in subs.items():
        a, na, pa, nv = stats(raw, keep)
        verdict = "n/a (no data)" if na == 0 else ("NOISY" if a < 0.80 else "") + (" and " if a < 0.80 and not (0.25 <= pa <= 0.75) else "") + ("POSITIONAL" if not (0.25 <= pa <= 0.75) else "")
        rows.append(f"| {p3.MODELS[m]['name']} | {name} | {len(keep)} | {a:.2f} | {na} | {pa:.2f} | {nv} | {verdict or 'neither (precondition met)'} |")
open("data/tiers/NR_PROXY.md", "w", encoding="utf8").write("# New NR rule applied to the screening data (proxy)\n\n" + "\n".join(rows) + "\n")
print("\n".join(rows))
