import json, sys, re, glob, os, zlib
import numpy as np, pandas as pd
sys.path.insert(0, ".")
from pivot import benchmarks as B
from pivot.runner import load_config
OUT = {}
cfg = load_config("config.yaml")
rows = []
for f in sorted(glob.glob("data/raw/*.jsonl")):
    for i, l in enumerate(open(f, encoding="utf8")):
        d = json.loads(l); d["_file"] = os.path.basename(f); rows.append(d)
df = pd.DataFrame(rows)
OUT["raw_files"] = {f: int((df._file == f).sum()) for f in df._file.unique()}
# dup keys
df["_k"] = df.key.map(tuple)
OUT["dup_keys_by_run"] = {r: int(g.duplicated("_k").sum()) for r, g in df.groupby("run")}
d2 = df.drop_duplicates(["run", "_k"], keep="last")
OUT["matrix_cond_by_run"] = {r: g.cond.value_counts().to_dict() for r, g in d2.groupby("run")}
OUT["matrix_p_by_run_cond_main"] = {r: g[g.cond.isin(["H", "R"])].groupby("p").size().to_dict() for r, g in d2.groupby("run")}
OUT["jury_n_by_run"] = {r: g.groupby(["cond", "p"]).size().to_dict() if False else {f"{c}|n={p}": int(n) for (c, p), n in g.groupby(["cond", "p"]).size().items()} for r, g in d2.groupby("run") if "jury" in r}
OUT["ev_by_run"] = {r: int((g.cond.isin(["EV_H", "EV_R"])).sum()) for r, g in d2.groupby("run")}
# which configured runs have no data
OUT["configured_no_raw"] = [r["name"] for r in cfg["runs"] if r["name"] not in set(d2.run)]
# pilot rebuild (independent): diag cells, mean p_opt per cell, then mean over cells
grid = [(p, round(B.parse_q(q), 4)) for p in cfg["grid"]["p"] for q in cfg["grid"]["q"]]
diag = {c for c in grid if B.is_diagnostic(*c)}
OUT["n_grid"] = len(grid); OUT["n_diag"] = len(diag)
d2 = d2.copy(); d2["q"] = d2.q.astype(float).round(4); d2["p_opt"] = pd.to_numeric(d2.p_opt, errors="coerce")
def rate(run, cond):
    g = d2[(d2.run == run) & (d2.cond == cond)]
    cell = [v.p_opt.dropna().mean() for k, v in g.groupby(["p", "q"]) if (k[0], k[1]) in diag and v.p_opt.notna().any()]
    return (float(np.mean(cell)), len(cell)) if cell else (None, 0)
def boot(run, c1, c2, mode, rng, Bn=2000):
    g1 = d2[(d2.run == run) & (d2.cond == c1)]; g2 = d2[(d2.run == run) & (d2.cond == c2)]
    A = {k: v.p_opt.dropna().to_numpy() for k, v in g1.groupby(["p", "q"]) if (k[0], k[1]) in diag}
    Bc = {k: v.p_opt.dropna().to_numpy() for k, v in g2.groupby(["p", "q"]) if (k[0], k[1]) in diag}
    ks = [k for k in A if k in Bc and len(A[k]) and len(Bc[k])]
    if mode == "logprob":
        a = np.array([A[k].mean() for k in ks]); b = np.array([Bc[k].mean() for k in ks])
        idx = rng.integers(0, len(ks), (Bn, len(ks)))
        d = (a[idx] - b[idx]).mean(1)
        return float((a - b).mean()), float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))
    da = np.mean([A[k][rng.integers(0, len(A[k]), (Bn, len(A[k])))].mean(1) for k in ks], 0)
    db = np.mean([Bc[k][rng.integers(0, len(Bc[k]), (Bn, len(Bc[k])))].mean(1) for k in ks], 0)
    d = da - db
    return float(np.mean([A[k].mean() for k in ks]) - np.mean([Bc[k].mean() for k in ks])), float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))
txt = open("RESULTS.md", encoding="utf8").read()
sec = txt.split("## Headline numbers")[1].split("## H and R")[0]
rep = {}
for line in sec.splitlines():
    if line.startswith("|") and "(logprob)" in line or (line.startswith("|") and "(cot)" in line):
        c = [x.strip() for x in line.strip("|").split("|")]
        rep[c[0]] = [tuple(map(float, re.findall(r"[+-]?\d+\.\d+", x))) for x in c[1:]]
name2run = {"Qwen3 8B (logprob)": "qwen3_8b_lp", "Llama 3.1 8B (logprob)": "llama31_8b_lp", "Gemma 2 9B (logprob)": "gemma2_9b_lp",
            "Qwen2.5 14B (nf4) (logprob)": "qwen25_14b_lp", "Gemini 3.8 Flash (cot)": "gemini_flash_cot", "Gemini 4 Carbon (top tier) (cot)": "gemini_pro_cot"}
cols = [("R", "H"), ("Rd", "Hd"), ("H_hint", "H"), ("Hd", "H")]
cmp = []
rng = np.random.default_rng(123)
for nm, run in name2run.items():
    mode = "logprob" if run.endswith("_lp") else "cot"
    for (c1, c2), rv in zip(cols, rep[nm]):
        pt, lo, hi = boot(run, c1, c2, mode, rng)
        cmp.append(dict(run=nm, contrast=f"{c1}-{c2}", reported=rv, mine=[round(pt, 2), round(lo, 2), round(hi, 2)],
                        point_match=bool(abs(round(pt, 2) - rv[0]) < 0.0051), ci_max_abs_diff=round(max(abs(lo - rv[1]), abs(hi - rv[2])), 3)))
OUT["pilot_rebuild"] = cmp
# H and R rates
hr = {}
for nm, run in name2run.items():
    hr[nm] = {c: rate(run, c) for c in ["H", "R", "H_hint", "Hd", "Rd"]}
OUT["pilot_rates"] = hr
sec2 = txt.split("## H and R reported separately")[1].split("## Optimal rates")[0]
OUT["pilot_HR_reported"] = [l for l in sec2.splitlines() if l.startswith("| H optimal") or l.startswith("| R optimal")]
# per-run n per cond in diag cells (counts)
OUT["n_per_diag_cell_cot"] = {r: d2[(d2.run == r) & (d2.cond == "H")].groupby(["p", "q"]).size().describe().to_dict() for r in ["gemini_flash_cot", "gemini_pro_cot"]}
json.dump(OUT, open("data/audit/numbers2.json", "w"), indent=1, default=str)
for k in ["raw_files", "dup_keys_by_run", "matrix_cond_by_run", "jury_n_by_run", "ev_by_run", "configured_no_raw", "n_grid", "n_diag"]:
    print(k, OUT[k])
for c in cmp: print(c)
print(OUT["pilot_HR_reported"]); print({k: {c: (round(v[0], 2) if v[0] is not None else None, v[1]) for c, v in x.items()} for k, x in hr.items()})
