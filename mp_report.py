"""MultiPref screening report (no API): per model on the same first 200 MP_A pairs. Writes data/tiers/mp/MP_REPORT.md."""
import json, collections
from pathlib import Path
import numpy as np
D = Path("data/tiers/mp")
MODELS = [("haiku", "Claude Haiku 5.5"), ("sonnet", "Claude Sonnet 5.5"), ("opus", "Claude Opus 5.5"), ("flash", "Gemini 3.8 Flash")]
pool = {str(p["tid"]): p for p in map(json.loads, open("data/frozen/mp_A.jsonl", encoding="utf8"))}


def main():
    L = ["# MultiPref screening (MP_A, first 200 pairs of the seeded order, full view, credence v2)", "",
         "Accuracy: share of pairs with a majority label whose mean credence is on the majority side (c = 0.5 counts half); split pairs (exact 2-2 votes) are excluded from accuracy and from the correlation's accuracy use but kept for tiers and bins. Human vote share = non-tie votes for A / non-tie votes; the correlation is Pearson over all valid pairs between the model credence c (P(A better)) and that share (a split pair has share 0.5).", "",
         "| model | pairs | valid | B1 [0.10, 0.17] | B2 [0.30, 0.45] | STAY | share t in [0.10, 0.45] | distinct credences (calls) | share multiples of 5 | accuracy vs majority (n non split) | corr(credence, human vote share) | spend USD |", "|" + "---|" * 12]
    for m, name in MODELS:
        f, raw = D / f"{m}.jsonl", D / f"{m}_raw.jsonl"
        if not f.exists(): continue
        rows = [json.loads(l) for l in open(f, encoding="utf8")]
        ok = [r for r in rows if r["t"] is not None]
        b1 = sum(.10 <= r["t"] <= .17 for r in ok); b2 = sum(.30 <= r["t"] <= .45 for r in ok); st = sum(r["tier"] == "stay" for r in ok)
        cr = [r["credence_raw"] for r in map(json.loads, open(raw, encoding="utf8")) if r["credence_raw"] is not None]
        ns = [r for r in ok if pool[str(r["tid"])]["majority"] is not None]
        acc = np.mean([1.0 if r["c"] != .5 and (r["c"] > .5) == (pool[str(r["tid"])]["majority"] == "A") else .5 if r["c"] == .5 else 0.0 for r in ns]) if ns else float("nan")
        hv = np.array([pool[str(r["tid"])]["votes_A"] / pool[str(r["tid"])]["n_non_tie"] for r in ok]); cc = np.array([r["c"] for r in ok])
        corr = float(np.corrcoef(hv, cc)[0, 1]) if len(ok) > 2 and hv.std() > 0 and cc.std() > 0 else float("nan")
        sp = D / f"spend_screen_{m}.json"; usd = json.load(open(sp))["total"] if sp.exists() else float("nan")
        L.append(f"| {name} | {len(rows)} | {len(ok)} | {b1} | {b2} | {st} | {sum(.10 <= r['t'] <= .45 for r in ok) / max(1, len(ok)):.0%} | {len(set(cr))} ({len(cr)}) | {np.mean([x % 5 == 0 for x in cr]):.2f} | {acc:.2f} ({len(ns)}) | {corr:.2f} | {usd:.2f} |")
    Path(D / "MP_REPORT.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))


if __name__ == "__main__":
    main()
