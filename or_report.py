"""OpenRouter screening report on MP_A (no API). Writes data/tiers/mp/OR_REPORT.md."""
import json, collections
from pathlib import Path
import numpy as np
D = Path("data/tiers/mp")
MODELS = [("gpt62sol", "GPT-6.2 Sol (reasoning on, mandatory)"), ("gpt6luna", "GPT-6 Luna (off)"), ("dsflash", "DeepSeek V4 Flash (off)"), ("dspro", "DeepSeek V4 Pro (off)"), ("qwen", "Qwen3.8 27B (off)"), ("qwenon", "Qwen3.8 27B (on, 12000 tokens, first 100 pairs)")]
pool = {str(p["tid"]): p for p in map(json.loads, open("data/frozen/mp_A.jsonl", encoding="utf8"))}
L = ["# OpenRouter screening on MP_A (first 200 pairs of the seeded order, credence v2; Qwen on: first 100)", "",
     "Accuracy: share of pairs with a majority label (no exact splits) whose mean credence is on the majority side. Truncation = calls cut off by max_tokens. Providers = served provider counts over calls.", "",
     "| model | pairs | valid | B1 | B2 | STAY | share t in [0.10, 0.45] | accuracy vs majority (n) | calls | truncated | spend USD | served model and providers |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for m, name in MODELS:
    f, raw = D / f"{m}.jsonl", D / f"{m}_raw.jsonl"
    if not f.exists(): continue
    rows = [json.loads(l) for l in open(f, encoding="utf8")]; ok = [r for r in rows if r["t"] is not None]
    rr = [json.loads(l) for l in open(raw, encoding="utf8")]
    b1 = sum(.10 <= r["t"] <= .17 for r in ok); b2 = sum(.30 <= r["t"] <= .45 for r in ok); st = sum(r["tier"] == "stay" for r in ok)
    ns = [r for r in ok if pool[str(r["tid"])]["majority"] is not None]
    acc = np.mean([1.0 if r["c"] != .5 and (r["c"] > .5) == (pool[str(r["tid"])]["majority"] == "A") else .5 if r["c"] == .5 else 0.0 for r in ns]) if ns else float("nan")
    pv = collections.Counter(r["model_served"] for r in rr); sp = D / f"spend_screen_{m}.json"; usd = json.load(open(sp))["total"] if sp.exists() else float("nan")
    L.append(f"| {name} | {len(rows)} | {len(ok)} | {b1} | {b2} | {st} | {sum(.10 <= r['t'] <= .45 for r in ok) / max(1, len(ok)):.0%} | {acc:.2f} ({len(ns)}) | {len(rr)} | {sum(r['truncated'] for r in rr) / len(rr):.3f} | {usd:.2f} | " + "; ".join(f"{k} x{v}" for k, v in pv.most_common()) + " |")
Path(D / "OR_REPORT.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))
