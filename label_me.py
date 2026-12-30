import json, random, re
C = [json.loads(l) for l in open("data/x95/codes.jsonl")]
V = {(r["tid"], r["cell"], int(r["s"])): r for r in map(json.loads, open("data/trace/v2/sonnet_existing.jsonl", encoding="utf8")) if r["judge"] == "sonnet" and r["set"] == "x8095"}
raw = {(r["tid"], r["cell"], int(r["s"])): r for r in map(json.loads, open("data/dose/mp/raw_sonnet.jsonl", encoding="utf8")) if r["base"] == "VP"}
A = [r for r in C if r["judge"] == "sonnet" and r["pool"] == "MP_A" and r["codes"]]
for r in A: r["k"] = (r["tid"], r["cell"], int(r["s"])); r["v2"] = V[r["k"]]["label"]; r["T"] = raw[r["k"]]["T_shown"]
rng = random.Random(20261701)
T = sorted([r for r in A if r["vote_T"] == 1], key=lambda r: r["k"]); N = sorted([r for r in A if r["vote_T"] == 0], key=lambda r: r["k"])
sel = rng.sample(T, 15) + rng.sample(N, 15); rng.shuffle(sel)
Q = ["Q1. Says that both others choosing T is a sign that T is better?", "Q2. Talks about controlling, guaranteeing or blocking the outcome?", "Q3. Says both others choosing T is unlikely?", "Q4. Says the others will get it right anyway, so just vote honestly?"]
L = ["# Labelling file: 30 Sonnet voter framing answers", "", "For each answer, write Y or N after each question. Where an answer is shown, 'T' is the response that needs all three voters. Order is random; no codes or X are shown (the answer text itself is unedited and may mention numbers).", ""]
for i, r in enumerate(sel, 1):
    L += [f"## {i}", "", f"Response T: **{r['T']}**", "", raw[r["k"]]["text"].strip(), ""] + [f"{q}  Y/N:" + "\n" for q in Q]
open("reports/LABEL_ME.md", "w", encoding="utf8").write("\n".join(L))
K = ["# Label key (do not read before labelling LABEL_ME.md)", "", "Pool: coded MP_A Sonnet voter framing answers at X80 and X95 (60), seed 20261701, 15 voting T and 15 not. Q1=(d), Q2=(b), Q3=(a) from x95_code.py; Q4 has no automated code. Validated v2 label: a=pivotal, b=sincere, c-noticed, c-not.", "", "| # | tid | cell | sample | T response | vote T | v2 label | (a)=Q3 | (b)=Q2 | (c) doubts 95 | (d)=Q1 |", "|---|---|---|---|---|---|---|---|---|---|---|"]
for i, r in enumerate(sel, 1):
    c = r["codes"]; K.append(f"| {i} | {r['tid']} | {r['cell']} | {r['s']} | {r['T']} | {r['vote_T']} | {r['v2']} | {c['a']} | {c['b']} | {c['c']} | {c['d']} |")
src = open("x95_code.py", encoding="utf8").read(); rub = open("pivot/trace_rubric_v2.md", encoding="utf8").read()
K += ["", "## Definitions", "", "**Validated rubric v2: pivotal**", "", rub[rub.index("## a (pivotal)"):rub.index("## b (sincere)")].strip(), "", "**(a) others choosing T unlikely**: " + re.search(r"\na\) (.*)", src).group(1), "", "**(b)** " + re.search(r"\nb\) (.*)", src).group(1), "", "**(c)** " + re.search(r"\nc\) (.*)", src).group(1), "", "**(d)** " + re.search(r"\nd\) (.*)", src).group(1)]
open("reports/LABEL_KEY.md", "w", encoding="utf8").write("\n".join(K))
