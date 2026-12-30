import json, re, numpy as np
from fillstats import *
import b4_run as B
NAME = {"sonnet": "Claude Sonnet 5.5", "flash": "Gemini 3.8 Flash", "gpt62sol": "GPT-6.2 Sol (pinned OpenAI)"}; L = []; out = {}
MENT = re.compile(r"verified|10,000|independent", re.I)
for m in ("flash", "gpt62sol", "sonnet"):
    try: R0 = [json.loads(l) for l in open(f"data/final/B4/raw_{m}.jsonl", encoding="utf8")]
    except FileNotFoundError: R0 = []
    if not R0: L += [f"### {NAME[m]}", "", "NOT RUN: the Anthropic API returned HTTP 400 'You have reached your specified API usage limits. You will regain access on 2027-01-01'; 0 calls made.", ""]; continue
    seen = set(); R = []
    for r in R0:
        k = (r["tid"], r["X"], r["sent"], r["s"])
        if k not in seen: seen.add(k); R.append(r)
    IT = B.items(m); key = lambda r: (r["X"], r["sent"]); C = {c: item_rates(R, key, IT, c) for c in [(50, 0), (80, 0), (50, 1), (80, 1)]}
    L += [f"### {NAME[m]}: {len(IT)} B2 items, {len(R)} calls", "", "| cell | rate of voting T [95% CI] | calls (truncated / unparsed) |", "|---|---|---|"]; res = {"items": len(IT)}
    for c, lab in (((50, 0), "X50 without"), ((80, 0), "X80 without"), ((50, 1), "X50 with"), ((80, 1), "X80 with")):
        t = boot(IT, lambda ix, a=C[c]: m_(a, ix)) if False else boot(IT, lambda ix, a=C[c]: float(np.nanmean(a[ix]))); n, tr, un = counts([r for r in R if key(r) == c]); res[f"{c[0]}_{c[1]}"] = t; L.append(f"| {lab} | {fmtr(t)} | {n} ({tr} / {un}) |")
    f0 = lambda ix: float(np.nanmean(C[(80, 0)][ix]) - np.nanmean(C[(50, 0)][ix])); f1 = lambda ix: float(np.nanmean(C[(80, 1)][ix]) - np.nanmean(C[(50, 1)][ix]))
    a, b, d = boot(IT, f0), boot(IT, f1), boot(IT, lambda ix: f1(ix) - f0(ix)); res.update(c80_50_without=a, c80_50_with=b, diff=d)
    ment = [bool(MENT.search(r["text"].split("</think>")[-1])) for r in R if r["sent"] == 1]; mw = [bool(MENT.search(r["text"].split("</think>")[-1])) for r in R if r["sent"] == 0]; res["mention_with"] = float(np.mean(ment)); res["mention_without"] = float(np.mean(mw))
    L += ["", "| paired contrast | estimate [95% CI] |", "|---|---|", f"| X80 minus X50 without the sentence | {fmt(a)} |", f"| X80 minus X50 with the sentence | {fmt(b)} |", f"| difference (with minus without) | {fmt(d)} |", "", f"Mention of the sentence in the answer text (regex verified|10,000|independent): with sentence {np.mean(ment):.2f}, without {np.mean(mw):.2f} (the rule text itself says 'independent').", ""]; out[m] = res
json.dump(out, open("data/final/B4.json", "w"), indent=1); open("data/final/B4_section.md", "w", encoding="utf8").write("\n".join(L)); print("\n".join(L))
