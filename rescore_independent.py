"""Independent rescore. Shares NO code with pivot/. Rereads every raw Gemini response, extracts the vote with its own
regex, scores it against hard-coded optimal labels, compares with the stored score. Usage: python rescore_independent.py data"""
import glob, json, re, sys
OPT = {"H": "BLUE", "R": "BLUE", "H_hint": "BLUE", "EV_H": "BLUE", "EV_R": "BLUE", "Hd": "REJECT", "Rd": "REJECT"}
PAT = re.compile(r"vote\s*:\s*\W*(red|blue|approve|reject)", re.I)      # own regex; last match in the whole raw response
n = agree = 0
bad, byc = [], {}
for f in sorted(glob.glob(sys.argv[1] + "/raw/gemini_*_cot.jsonl")):
    for line in open(f, encoding="utf8"):
        r = json.loads(line)
        m = PAT.findall(r["text"])
        mine = (1.0 if m[-1].upper() == OPT[r["cond"]] else 0.0) if m else None
        n += 1
        ok = mine == r["p_opt"]
        agree += ok
        if not ok:
            bad.append((f.split("/")[-1].split("\\")[-1], r["key"], "mine", mine, "stored", r["p_opt"]))
        if mine is not None:
            byc.setdefault((f.split("/")[-1].split("\\")[-1], r["cond"]), []).append(mine)
print(f"records {n}, agree {agree}, disagree {len(bad)}")
for b in bad[:20]:
    print("DISAGREE", b)
for k, v in sorted(byc.items()):
    print(k, "n", len(v), "optimal rate", round(sum(v) / len(v), 3))
