import json, numpy as np, collections
R = [json.loads(l) for l in open("data/final/B3/raw/claude_opus_half.jsonl")]; rng = np.random.default_rng(20261403); L = []; out = {}
for c in ("H", "R"):
    S = [r for r in R if r["cond"] == c]; v = [r for r in S if r["valid"] and r["p_opt"] is not None]; cells = collections.defaultdict(list)
    for r in v: cells[(r["p"], r["q"])].append(r["p_opt"])
    ks = list(cells); m = lambda ks_: float(np.mean([np.mean(cells[k]) for k in ks_])); est = m(ks); bs = [m([ks[i] for i in rng.integers(0, len(ks), len(ks))]) for _ in range(10000)]
    n_opt = int(round(sum(r["p_opt"] for r in v))); tr = sum(1 for r in S if r["truncated"]); inv = sum(1 for r in S if not r["valid"])
    out[c] = dict(share=est, ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], optimal=n_opt, valid=len(v), calls=len(S), truncated=tr, invalid=inv, cells=len(ks), pooled=n_opt / len(v))
    L.append(f"| {c} | {est:.2f} [{np.percentile(bs, 2.5):.2f}, {np.percentile(bs, 97.5):.2f}] | {n_opt} of {len(v)} (pooled {n_opt / len(v):.2f}) | {len(ks)} | {len(S)} ({tr} / {inv}) |")
d = []; 
cl = {c: {} for c in ("H", "R")}
for r in R:
    if r["valid"]: cl[r["cond"]].setdefault((r["p"], r["q"]), []).append(r["p_opt"])
ks = sorted(set(cl["H"]) & set(cl["R"])); dd = np.array([np.mean(cl["R"][k]) - np.mean(cl["H"][k]) for k in ks]); bs = [dd[rng.integers(0, len(dd), len(dd))].mean() for _ in range(10000)]
out["R_minus_H"] = [float(dd.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
L = ["| game | share optimal (mean of cell rates) [95% CI over 40 cells] | optimal votes / valid votes | cells | calls (truncated / invalid) |", "|---|---|---|---|---|"] + L + ["", f"R minus H (paired over the 40 cells): {out['R_minus_H'][0]:+.2f} [{out['R_minus_H'][1]:+.2f}, {out['R_minus_H'][2]:+.2f}]"]
json.dump(out, open("data/final/B3.json", "w"), indent=1); open("data/final/B3_section.md", "w").write("\n".join(L)); print("\n".join(L))
