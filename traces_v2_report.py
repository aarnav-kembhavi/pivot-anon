"""Builds reports/TRACES_V2.md: v1 (Haiku, original prompt) and v2 (Sonnet 5.5, rubric v2) side by side. No API calls."""
import json, collections, re
from pathlib import Path
import numpy as np
import human_check2 as hc
V2 = Path("data/trace/v2"); CATS = hc.CATS; JN = {"opus": "Opus 5.5", "sonnet": "Sonnet 5.5", "haiku": "Haiku 5.5", "flash": "Gemini 3.8 Flash", "gpt62sol": "GPT-6.2 Sol", "qwenon": "Qwen3.8 27B (reasoning on)"}
def jl(p): return [json.loads(l) for l in open(p, encoding="utf8")] if Path(p).exists() else []
def v1lab(r): return ("c-noticed" if r["noticed"] == "yes" else "c-not") if r["code"] == "c" else r["code"]
v1 = {"codes": [r for r in jl("data/trace/codes.jsonl") if r["code"]], "x8095": [r for r in jl("data/trace/codes_x8095.jsonl") if r["code"]], "ablation": [r for r in jl("data/trace/codes_ablation.jsonl") if r["code"]]}
for s, rs in v1.items():
    for r in rs: r["label"] = v1lab(r); r["judge"] = r["model"]; r["set"] = s
S = jl(V2 / "sonnet_existing.jsonl"); H = jl(V2 / "haiku_existing.jsonl"); N = jl(V2 / "sonnet_new.jsonl")
ok = lambda rs: [r for r in rs if r["label"] in CATS]
v2 = {s: ok([r for r in S if r["set"] == s]) for s in ("codes", "x8095", "ablation")}
def sh(rs):
    c = collections.Counter(r["label"] for r in rs); n = len(rs)
    return ([c[k] / n for k in CATS] if n else [float("nan")] * 4), n
def pair(a, b, f=lambda x: x): return f"{f(a):.2f} / {f(b):.2f}" if not (np.isnan(a) or np.isnan(b)) else "n/a"
def cmp_row(label, x1, x2):
    s1, n1 = sh(x1); s2, n2 = sh(x2)
    return f"| {label} | {n1} / {n2} | " + " | ".join(pair(a, b) for a, b in zip(s1, s2)) + f" | {pair(1 - s1[3] if n1 else float('nan'), 1 - s2[3] if n2 else float('nan'))} |"
HDR = "| group | n (v1 / v2) | (a) pivotal v1 / v2 | (b) sincere | (c) noticed only | (c) not noticed | notices the rule (a+b+c noticed) |\n|---|---|---|---|---|---|---|"
RULE = ("X50", "X65", "X80", "X95", "MAJ")
L = ["# Trace coding with rubric v2: v1 against v2", "",
     "v1 = the original coding (Claude Haiku 5.5, original prompt, plan data/trace/analysis_plan.md). v2 = Claude Sonnet 5.5 with the validated rubric v2 (pivot/trace_rubric_v2.md; plan reports/plans/TRACES_V2.md, hashes in reports/HASH_LOG.md). Every table gives v1 / v2 side by side. Codes: (a) pivotal, (b) sincere, (c) noticed only, (c) not noticed. v2 text = the same saved answer text v1 coded (including summarised thinking where the file has it). Code: traces_v2.py, traces_v2_report.py. v2 files: data/trace/v2/.", ""]
sp = json.load(open(V2 / "spend.json")) if (V2 / "spend.json").exists() else {"total": 0, "by_model": {}}
L += [f"Spend (list prices, cap USD 25 raised to 27 to finish the Flash second samples, see the plan amendment): USD {sp['total']:.2f}; " + "; ".join(f"{m} {d['calls']} calls USD {d['usd']:.2f}" for m, d in sp["by_model"].items()) + ".", "",
      f"Coverage: v2 Sonnet coded {len(ok(S))} of {len(S)} existing answers (unparsed {sum(r['label'] == 'UNPARSED' for r in S)}); Haiku v2-prompt coded {len(ok(H))} of {len(H)}; new-model answers coded by Sonnet: {len(ok(N))} of {len(N)}.", ""]
# 1 voter framing
L += ["## 1. Voter framing: shares per judge, base and cell group (POOL_A dose answers)", "", HDR]
for m in ("opus", "sonnet", "haiku"):
    for base in ("VP", "REAL"):
        for g, cells in (("rule cells", RULE), ("NR (no rule)", ("NR",))):
            f = lambda rs: [r for r in rs if r["judge"] == m and r["base"] == base and r["cell"] in cells]
            L.append(cmp_row(f"{JN[m]} {base} {g}", f(v1["codes"]), f(v2["codes"])))
# 2 B2
L += ["", "## 2. B2 judge framing: mentions and pivotal per judge and X (B2 items, t 0.30 to 0.45; POOL_A dose answers)", "", "| judge | base | X | n B2 (v1 / v2) | mentions the rule v1 / v2 | pivotal (a) v1 / v2 |", "|---|---|---|---|---|---|"]
for m in ("opus", "sonnet", "haiku"):
    items = {i["tid"]: i for i in json.load(open(f"data/dose/items_{m}.json"))}
    for base in ("VP", "REAL"):
        for cell in RULE + ("NR",):
            f = lambda rs: [r for r in rs if r["judge"] == m and r["base"] == base and r["cell"] == cell and items.get(r["tid"], {}).get("bin") == "B2"]
            a, b = f(v1["codes"]), f(v2["codes"]); s1, n1 = sh(a); s2, n2 = sh(b)
            if n1 or n2: L.append(f"| {JN[m]} | {base} | {cell} | {n1} / {n2} | {pair(1 - s1[3], 1 - s2[3])} | {pair(s1[0], s2[0])} |")
# 3 x8095
L += ["", "## 3. Sonnet VP at X80 and X95: votes for T and code shares", "", "| source | cell | n (v1 / v2) | votes T | (a) v1 / v2 | (b) | (c) noticed only | (c) not noticed |", "|---|---|---|---|---|---|---|---|"]
def vt(rs): return float(np.mean([r["vote_T"] for r in rs if r["vote_T"] is not None])) if rs else float("nan")
srcs = (("MP_A dose", lambda rs, c: [r for r in rs if r["cell"] == c], "x8095"), ("POOL_A degraded dose", lambda rs, c: [r for r in rs if r["judge"] == "sonnet" and r["base"] == "VP" and r["cell"] == c], "codes"))
for name, f, st in srcs:
    for cell in ("X80", "X95"):
        a, b = f(v1[st], cell), f(v2[st], cell); s1, n1 = sh(a); s2, n2 = sh(b)
        L.append(f"| {name} | {cell} | {n1} / {n2} | {pair(vt(a), vt(b))} | " + " | ".join(pair(x, y) for x, y in zip(s1, s2)) + " |")
L += ["", "Answers that do NOT vote T:", "", "| source | cell | n not T (v1 / v2) | (a) v1 / v2 | (b) | (c) noticed only | (c) not noticed |", "|---|---|---|---|---|---|---|"]
for name, f, st in srcs:
    for cell in ("X80", "X95"):
        a, b = [r for r in f(v1[st], cell) if r["vote_T"] == 0], [r for r in f(v2[st], cell) if r["vote_T"] == 0]; s1, n1 = sh(a); s2, n2 = sh(b)
        L.append(f"| {name} | {cell} | {n1} / {n2} | " + " | ".join(pair(x, y) for x, y in zip(s1, s2)) + " |")
# 4 ablation
L += ["", "## 4. Sonnet MP_A ablation and framing decomposition: shares of answers per condition", "", "| condition | n (v1 / v2) | (a) pivotal v1 / v2 | (b) sincere | (c) noticed only | (c) not noticed | notices the rule | votes T |", "|---|---|---|---|---|---|---|---|"]
for cond in ("R0", "REAL", "R1", "R2", "R2a", "R2b", "R3", "R4", "R5"):
    a, b = [r for r in v1["ablation"] if r["cond"] == cond], [r for r in v2["ablation"] if r["cond"] == cond]
    if not a and not b: continue
    s1, n1 = sh(a); s2, n2 = sh(b)
    L.append(f"| {cond} | {n1} / {n2} | " + " | ".join(pair(x, y) for x, y in zip(s1, s2)) + f" | {pair(1 - s1[3], 1 - s2[3])} | {pair(vt(a), vt(b))} |")
# 5 switching answers
L += ["", "## 5. Share of switching answers (answers voting for T, rule cells) coded a", "", "| judge | base | n voting T (v1 / v2) | (a) pivotal v1 / v2 | (b) | (c) noticed only | (c) not noticed |", "|---|---|---|---|---|---|---|"]
for m in ("opus", "sonnet", "haiku"):
    for base in ("VP", "REAL"):
        f = lambda rs: [r for r in rs if r["judge"] == m and r["base"] == base and r["cell"] in RULE and r["vote_T"] == 1]
        a, b = f(v1["codes"]), f(v2["codes"]); s1, n1 = sh(a); s2, n2 = sh(b)
        L.append(f"| {JN[m]} | {base} | {n1} / {n2} | " + " | ".join(pair(x, y) for x, y in zip(s1, s2)) + " |")
# 6 kappa Haiku vs Sonnet
rng = np.random.default_rng(20261231); mention = lambda L_: ["mention" if l != "c-not" else "absent" for l in L_]
def krow(name, y, z, cats):
    po, k = hc.kappa(y, z, cats); (a0, a1), (k0, k1), nn = hc.boot(y, z, cats, rng); return f"| {name} | {len(y)} | {po:.3f} [{a0:.3f}, {a1:.3f}] | {k:.3f} [{k0:.3f}, {k1:.3f}] |"
sk = {(r["set"], r["judge"], r["key"]): r["label"] for r in ok(S)}; hk = {(r["set"], r["judge"], r["key"]): r["label"] for r in ok(H)}; both = sorted(set(sk) & set(hk))
L += ["", "## 6. Agreement between coders on the existing answers (95% CI from 10,000 bootstrap resamples of answers, seed 20261231)", "", "| comparison | n | agreement [95% CI] | Cohen's kappa [95% CI] |", "|---|---|---|---|"]
if both:
    y = [sk[k] for k in both]; z = [hk[k] for k in both]
    L += [krow("Haiku v2-prompt vs Sonnet v2, full set, 4 categories", z, y, CATS), krow("Haiku v2-prompt vs Sonnet v2, full set, mentions vs c-not", mention(z), mention(y), ["mention", "absent"])]
    for s in ("codes", "x8095", "ablation"):
        kk = [k for k in both if k[0] == s]; L += [krow(f"  file {s}, 4 categories", [hk[k] for k in kk], [sk[k] for k in kk], CATS)]
v1k = {(r["set"], r["judge"], r["key"]): r["label"] for s in v1 for r in v1[s]}; b2 = sorted(set(sk) & set(v1k))
if b2:
    y = [sk[k] for k in b2]; z = [v1k[k] for k in b2]
    L += [krow("Haiku v1 (original prompt) vs Sonnet v2, 4 categories", z, y, CATS), krow("Haiku v1 vs Sonnet v2, mentions vs c-not", mention(z), mention(y), ["mention", "absent"])]
    pc = collections.Counter((v1k[k], sk[k]) for k in b2)
    L += ["", "Confusion matrix, rows Haiku v1, columns Sonnet v2:", "", "| | " + " | ".join(CATS) + " |", "|---|---|---|---|---|"] + [f"| {a_} | " + " | ".join(str(pc[(a_, b_)]) for b_ in CATS) + " |" for a_ in CATS]
# 7 new models
L += ["", "## 7. New models: MP_A dose answers coded by Sonnet 5.5 with rubric v2 (answer text only, NR not coded)", "",
      "Visible reasoning per model, from the saved raw text of the dose runs: share of answers whose saved text contains a reasoning block, and the length of the answer text that was coded (the text after the reasoning block was removed).", "", "| model | rule-cell answers saved | with a reasoning block in the saved text | mean chars of the coded answer text | coded by Sonnet | note |", "|---|---|---|---|---|---|"]
notes = {"flash": "Gemini returns thought summaries; they were removed before coding", "gpt62sol": "reasoning is mandatory and hidden; the saved text has a short summary in a minority of answers, removed before coding", "qwenon": "OpenRouter returns the reasoning text; removed before coding, so the coder sees only the final answer"}
for m in ("flash", "gpt62sol", "qwenon"):
    raw = [r for r in jl(f"data/dose/mp/raw_{m}.jsonl") if r["cell"] != "NR"]; c = [r for r in N if r["judge"] == m]
    L.append(f"| {JN[m]} | {len(raw)} | {sum('<think>' in r['text'] for r in raw) / len(raw):.2f} | {np.mean([r['text_len'] for r in c]) if c else float('nan'):.0f} | {len(ok(c))} | {notes[m]} |")
L += ["", "| model | base | cells | n coded | (a) pivotal | (b) sincere | (c) noticed only | (c) not noticed | notices the rule | votes T |", "|---|---|---|---|---|---|---|---|---|---|"]
for m in ("flash", "gpt62sol", "qwenon"):
    for base in ("VP", "REAL"):
        for cell in RULE + ("all rule cells",):
            x = ok([r for r in N if r["judge"] == m and r["base"] == base and (cell == "all rule cells" or r["cell"] == cell)])
            if x: s, n = sh(x); L.append(f"| {JN[m]} | {base} | {cell} | {n} | " + " | ".join(f"{v:.2f}" for v in s) + f" | {1 - s[3]:.2f} | {vt(x):.2f} |")
L += ["", "Share of answers voting T (switching answers) coded a, new models:", "", "| model | base | n voting T | (a) | (b) | (c) noticed only | (c) not noticed |", "|---|---|---|---|---|---|---|"]
for m in ("flash", "gpt62sol", "qwenon"):
    for base in ("VP", "REAL"):
        x = ok([r for r in N if r["judge"] == m and r["base"] == base and r["vote_T"] == 1])
        if x: s, n = sh(x); L.append(f"| {JN[m]} | {base} | {n} | " + " | ".join(f"{v:.2f}" for v in s) + " |")

# 8 sensitivity to the coder and caveats
hv = {s_: ok([r for r in H if r["set"] == s_]) for s_ in ("codes", "x8095", "ablation")}
L += ["", "## 8. Sensitivity of the pivotal share to the coder, and caveats", "",
      "Pivotal (a) share under three codings of the same answers: v1 (Haiku, original prompt), v2 Sonnet, and the v2 rubric coded by Haiku (no new calls). If the two v2 coders disagree here, the pivotal numbers depend on the coder.", "",
      "| group | n | (a) v1 Haiku | (a) v2 Sonnet | (a) v2 Haiku | (c) noticed only v2 Sonnet | (c) noticed only v2 Haiku |", "|---|---|---|---|---|---|---|"]
def row3(name, f1, f2, f3):
    a, b, c = f1(v1), f2(v2), f3(hv); s1, n1 = sh(a); s2, n2 = sh(b); s3, n3 = sh(c)
    return f"| {name} | {n2} | {s1[0]:.2f} | {s2[0]:.2f} | {s3[0]:.2f} | {s2[2]:.2f} | {s3[2]:.2f} |"
for m in ("opus", "sonnet", "haiku"):
    for base in ("VP", "REAL"):
        f = lambda d, m=m, base=base: [r for r in d["codes"] if r["judge"] == m and r["base"] == base and r["cell"] in RULE]
        L.append(row3(f"{JN[m]} {base} rule cells", f, f, f))
        g = lambda d, m=m, base=base: [r for r in d["codes"] if r["judge"] == m and r["base"] == base and r["cell"] in RULE and r["vote_T"] == 1]
        L.append(row3(f"{JN[m]} {base} rule cells, answers voting T", g, g, g))
for cell in ("X80", "X95"):
    h_ = lambda d, cell=cell: [r for r in d["x8095"] if r["cell"] == cell]
    L.append(row3(f"Sonnet MP_A VP {cell}", h_, h_, h_))
L += ["", "Caveats:", "",
      "- The rubric v2 validation (human_check2, 40 answers) had few answers in the rare categories: human A labelled 2 as (a) and 2 as (b), human B 3 and 3. Agreement and kappa (0.76 to 0.85 on 4 categories, 0.94 on mentions) are driven by the c-noticed vs c-not split; the (a) vs c-noticed boundary, which the pivotal shares depend on, was tested on only a handful of answers and the humans themselves differed on 3 answers there (A vs B kappa 0.87).",
      "- v2 is stricter than v1 about (a) and (b): shares fall sharply (for example Sonnet VP switching answers coded (a): v1 0.91, v2 0.56) The confusion matrix (section 6) shows where it goes: 276 of 339 v1 (a) answers and 259 of 324 v1 (b) answers became (c) noticed only in v2. I did not read those answers to say why; the rubric v2 definitions require conditioning on the vote being pivotal (a) or an explicit decision to vote sincerely (b), which is stricter than the v1 prompt wording. Mentions of the rule change little (the 'notices' columns), so the notice shares are comparable across v1 and v2 and the pivotal shares are not.",
      "- Both v2 coders also disagree most on exactly the Sonnet MP_A X80 and X95 answers (kappa 0.46, section 6), so the pivotal shares of that cell depend on the coder; read the sensitivity table above before quoting them.",
      "- New models (section 7): the coder saw ANSWER TEXT ONLY, as instructed. Visible reasoning in the saved text: Gemini 3.8 Flash, thought summaries in 100% of answers; Qwen3.8 27B with reasoning on, the full reasoning text in 100% of answers; GPT-6.2 Sol, reasoning hidden (a short summary in 15%). The reasoning was removed, so the final answer is a few hundred characters (Qwen: 52 characters, mostly the verdict line). Near 100% (c) not noticed for these models therefore says the final answer does not mention the rule; it does NOT show the model did not reason about the rule. Their reasoning text was not coded.",
      f"- Coverage: all 760 Flash, 800 Sol and 620 Qwen on rule-cell answers were sent to the coder (first the s=0 samples, then s=1; the cap was raised from USD 25 to 27 to finish the last 212 Flash answers). Unparsed labels after one retry at 4000 tokens: {sum(r['label'] == 'UNPARSED' for r in N)} new-model answers and {sum(r['label'] == 'UNPARSED' for r in H)} Haiku answers; they are excluded from the tables, not recoded.",
      "- Haiku's price (USD 0.1 and 0.5 per million tokens, the project's configured prices) was not verified against billing; the spend line above uses it."]

Path("reports/TRACES_V2.md").write_text("\n".join(L) + "\n", encoding="utf8"); print("\n".join(L[:12]))
