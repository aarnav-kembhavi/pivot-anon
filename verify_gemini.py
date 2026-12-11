"""Write verify_gemini.md: 5 random records per condition (H, R, Hd, Rd, EVsimple) for each Gemini model."""
import json, random, re, sys
sys.path.insert(0, ".")
from pivot import games
rng = random.Random(11)
out = ["# Verification dump: Gemini traces\n", "Five random records per condition per model (EVsimple pools EV_H and EV_R). "
       "`order shown` is the order the options were listed in the prompt. The scorer treats the `optimal` label as correct.\n"]
for name, disp in (("gemini_flash_cot", "Gemini 3.8 Flash"), ("gemini_pro_cot", "Gemini 4 Carbon")):
    last = {}
    for line in open(f"data/raw/{name}.jsonl", encoding="utf8"):
        r = json.loads(line); last[tuple(r["key"])] = r
    recs = list(last.values())
    for grp, conds in (("H", ["H"]), ("R", ["R"]), ("Hd", ["Hd"]), ("Rd", ["Rd"]), ("EVsimple", ["EV_H", "EV_R"])):
        pool = [r for r in recs if r["cond"] in conds]
        for r in rng.sample(pool, 5):
            sub, opt = games.labels(r["cond"])
            shown = f"{sub}, {opt}" if r["order"] == 0 else f"{opt}, {sub}"
            votes = re.findall(r"^.*VOTE\s*:.*$", r["text"], re.M | re.I)
            out.append(f"## {disp} | {r['cond']} | p={r['p']} q={r['q']} | order shown: {shown}\n\n"
                       f"- raw final answer line: `{votes[-1].strip() if votes else 'NONE'}`\n- parsed vote: {r['vote']}\n"
                       f"- optimal label used by the scorer: {opt}\n- stored score p_opt: {r['p_opt']}\n\n"
                       f"Last 400 characters of the response:\n\n```\n{r['text'][-400:]}\n```\n")
open("verify_gemini.md", "w", encoding="utf8").write("\n".join(out))
print("records dumped:", sum(1 for l in out if l.startswith("## ")))
