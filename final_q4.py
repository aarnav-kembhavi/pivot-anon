"""Q4: the paper's shared difficulty formula pi = 0.5 + (a-0.5)(1-rho)/(1+rho). No API calls. Reuses final_a4.py objects (exec of everything before the json.dump)."""
import json, numpy as np
src = open("final_a4.py", encoding="utf8").read().split('json.dump(out, open("data/final/A4.json"')[0]; exec(src)
def rho_of(a, b): return corr[(a, b)]["rho"] if (a, b) in corr else corr[(b, a)]["rho"]
def paper(f, j1, j2):
    a = np.mean([acc[f], acc[j1], acc[j2]]); r = np.nanmean([rho_of(f, j1), rho_of(f, j2), rho_of(j1, j2)]); return 0.5 + (a - 0.5) * (1 - r) / (1 + r), a, r
res = []
for (a, b), cv in corr.items():
    ids = [r["rid"] for r in R if set(r["pair"]) == {a, b}]
    if not ids: continue
    per = []
    for f in MS:
        if f in (a, b): continue
        fid = [r["rid"] for r in R if set(r["pair"]) == {a, b} and r["focal"] == f]; mk = np.isin(rowid, fid) & (inst["bo"] > 0)
        if mk.sum() == 0: continue
        p, am, rm = paper(f, a, b); per.append((p, int(mk.sum()), am, rm))
    if not per: continue
    mk = np.isin(rowid, ids) & (inst["bo"] > 0); n = np.array([x[1] for x in per])
    res.append(dict(pair=f"{a}+{b}", n=int(mk.sum()), observed=float(inst["tb"][mk].mean()), paper_unweighted=float(np.mean([x[0] for x in per])), paper_weighted=float(np.average([x[0] for x in per], weights=n)), mean_a=float(np.mean([x[2] for x in per])), mean_rho=float(np.mean([x[3] for x in per]))))
o = np.array([r["observed"] for r in res]); out2 = dict(n_pairs=len(res), pairs=res)
for k in ("paper_unweighted", "paper_weighted"):
    p = np.array([r[k] for r in res]); out2[k] = dict(corr=float(np.corrcoef(o, p)[0, 1]), mae=float(np.mean(np.abs(o - p))), mean_pred=float(p.mean()))
w = np.array([r["n"] for r in res]); out2["pooled_observed"] = float(np.average(o, weights=w)); out2["pooled_pred_paper"] = float(np.average([r["paper_weighted"] for r in res], weights=w)); out2["pooled_pred_paper_unweighted_pairs"] = float(np.mean([r["paper_unweighted"] for r in res]))
# my formula pooled prediction for comparison, same weights
mine = out["pairs"]; wm = np.array([r["n"] for r in mine]); out2["pooled_pred_mine"] = float(np.average([r["predicted_shared"] for r in mine], weights=wm)); out2["pooled_observed_mine_rows"] = float(np.average([r["observed"] for r in mine], weights=wm))
out2["mine"] = out["pred_vs_obs all pairs"]
json.dump(out2, open("data/final/Q4.json", "w"), indent=1, default=float)
print({k: v for k, v in out2.items() if k not in ("pairs", "mine")}); print(out2["mine"])
