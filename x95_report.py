import json, collections, numpy as np
R = [json.loads(l) for l in open("data/x95/codes.jsonl", encoding="utf8")]; bad = [r for r in R if r["codes"] is None]; R = [r for r in R if r["codes"]]
allj = collections.Counter(); 
tot = collections.Counter((r["pool"], r["judge"]) for r in map(json.loads, open("data/x95/codes.jsonl", encoding="utf8")))
rng = np.random.default_rng(20261602); NM = {"sonnet": "Sonnet", "flash": "Flash", "qwenon": "Qwen on"}
def share(rs, k):
    if not rs: return None
    g = np.array([f"{r['pool']}{r['tid']}" for r in rs]); ug = np.unique(g); gi = {u: np.where(g == u)[0] for u in ug}; v = np.array([r["codes"][k] for r in rs], float)
    b = [v[np.concatenate([gi[u] for u in rng.choice(ug, len(ug))])].mean() for _ in range(2000)]; return v.mean(), np.percentile(b, 2.5), np.percentile(b, 97.5)
L = ["# X95 follow-up, step 1: coded saved answers (exploratory, Sonnet coder)", "", f"Coded {len(R)} of 680 answers (spend USD 3.77; the cap of USD 4 stopped the run; answers were processed in a fixed random order, so the coded set is a random 57 percent). Unparsed: {len(bad)}. No Qwen run exists on MP_B. Codes: a both others choosing T unlikely; b controlling or blocking the outcome; c doubts the 95 percent figure; d says what both others choosing T would imply. Shares with item cluster 95 percent CI (2,000 resamples, items of both pools as clusters).", ""]
for m in ("sonnet", "flash", "qwenon"):
    n_all = sum(v for (p, j), v in tot.items() if j == m)
    L += [f"## {NM[m]} ({sum(1 for r in R if r['judge']==m)} coded)", "", "| X | vote | n | a unlikely | b controlling | c doubts 95 | d implies |", "|---|---|---|---|---|---|---|"]
    for sel, lab in (((lambda r: True), None),):
        pass
    for X in ("X80", "X95", "both"):
        for vt, vl in ((None, "all"), (1, "T"), (0, "not T")):
            rs = [r for r in R if r["judge"] == m and (X == "both" or r["cell"] == X) and (vt is None or r["vote_T"] == vt)]
            if len(rs) < 3: L.append(f"| {X} | {vl} | {len(rs)} | too few | | | |"); continue
            L.append(f"| {X} | {vl} | {len(rs)} | " + " | ".join("%.2f [%.2f, %.2f]" % share(rs, k) for k in "abcd") + " |")
    L.append("")
open("reports/X95_STEP1.md", "w", encoding="utf8").write("\n".join(L)); print("\n".join(L))
