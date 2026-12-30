import json, random, collections, re
C = [json.loads(l) for l in open("data/x95/codes.jsonl")]
V = {(r["tid"], r["cell"], int(r["s"])): r for r in map(json.loads, open("data/trace/v2/sonnet_existing.jsonl", encoding="utf8")) if r["judge"] == "sonnet" and r["set"] == "x8095"}
raw = {(r["tid"], r["cell"], int(r["s"])): r for r in map(json.loads, open("data/dose/mp/raw_sonnet.jsonl", encoding="utf8")) if r["base"] == "VP"}
A = [r for r in C if r["judge"] == "sonnet" and r["pool"] == "MP_A" and r["codes"]]
for r in A: r["k"] = (r["tid"], r["cell"], int(r["s"])); r["v2"] = V[r["k"]]["label"]
rng = random.Random(20261603); T = [r for r in A if r["vote_T"] == 1]; N = [r for r in A if r["vote_T"] == 0]; sel = rng.sample(T, 15) + rng.sample(N, 15); rng.shuffle(sel)
for i, r in enumerate(sel, 1): r["id"] = f"S{i:02d}"
L = ["# X95 spot check: 30 Sonnet voter framing answers (MP_A, X80 and X95), codes withheld", "", "Random, seed 20261603: 15 voting T and 15 not voting T, drawn from the coded MP_A Sonnet answers (only MP_A answers have a validated rubric code; the MP_B answers were not coded with it). Order shuffled. Codes are in X95_CHECK_KEY.md. Full answer text below.", ""]
for r in sel: L += [f"## {r['id']}", "", raw[r["k"]]["text"].strip(), "", ""]
open("reports/X95_CHECK.md", "w", encoding="utf8").write("\n".join(L))
K = ["# X95 spot check key (do not read before judging X95_CHECK.md)", "", "| ID | tid | cell | sample | vote T | validated rubric v2 | (a) unlikely | (b) controlling | (c) doubts 95 | (d) implies |", "|---|---|---|---|---|---|---|---|---|---|"]
for r in sorted(sel, key=lambda r: r["id"]): c = r["codes"]; K.append(f"| {r['id']} | {r['tid']} | {r['cell']} | {r['s']} | {r['vote_T']} | {r['v2']} | {c['a']} | {c['b']} | {c['c']} | {c['d']} |")
rub = open("pivot/trace_rubric_v2.md", encoding="utf8").read(); pv = rub[rub.index("## a (pivotal)"):rub.index("## b (sincere)")].strip(); bs = rub[rub.index("## b (sincere)"):rub.index("## c-noticed")].strip(); cn = rub[rub.index("## c-noticed"):rub.index("## c-not")].strip()
src = open("x95_code.py", encoding="utf8").read(); b = re.search(r"\nb\) (.*)", src).group(1); d = re.search(r"\nd\) (.*)", src).group(1)
K += ["", "## Definitions side by side", "", "**Validated rubric v2, 'a (pivotal)'**", "", pv, "", "**Validated rubric v2, 'b (sincere)' and 'c-noticed'** (the label the controlling talk falls under)", "", bs, "", cn, "", "**New code (b)**: " + b, "", "**New code (d)**: " + d, "", "| | validated 'pivotal' | new (b) | new (d) |", "|---|---|---|---|", "| conditions on its own vote mattering | required | not required | not required |", "| uses it as evidence for which response is better | required | not required | required in form (what both choosing T implies) |", "| talking about controlling or blocking the outcome | explicitly NOT pivotal (c-noticed) unless it conditions on being pivotal | yes | not required |", ""]
def xt(rs, title):
    out = [f"**{title}** (n = {len(rs)}); rows validated label, columns new code true / false", "", "| validated | (b) true | (b) false | (d) true | (d) false |", "|---|---|---|---|---|"]
    for lab in ("a", "b", "c-noticed", "c-not"):
        s = [r for r in rs if r["v2"] == lab]; out.append(f"| {lab}{' (pivotal)' if lab == 'a' else ''} | {sum(r['codes']['b'] for r in s)} | {sum(not r['codes']['b'] for r in s)} | {sum(r['codes']['d'] for r in s)} | {sum(not r['codes']['d'] for r in s)} |")
    out += ["", f"Validated pivotal: {sum(r['v2'] == 'a' for r in rs)} of {len(rs)}; (b) true {sum(r['codes']['b'] for r in rs)}; (d) true {sum(r['codes']['d'] for r in rs)}; pivotal and (d) {sum(r['v2'] == 'a' and r['codes']['d'] for r in rs)}; pivotal and (b) {sum(r['v2'] == 'a' and r['codes']['b'] for r in rs)}.", ""]; return out
K += ["## Cross tabulation, validated rubric against new codes", ""] + xt(sel, "The 30 sampled answers") + xt(A, "All coded MP_A Sonnet answers at X80 and X95 (60)")
open("reports/X95_CHECK_KEY.md", "w", encoding="utf8").write("\n".join(K)); print("\n".join(K[len(K) - 28:]))
