"""A4: panel posteriors, intervals by item cluster, ten judge error correlation and shared difficulty prediction. Plan reports/plans/FINAL_PART_A.md. No API calls."""
import itertools, json, collections
import numpy as np
import theory_check as tc

D = tc.load_screen("mp_A.jsonl", "data/tiers/mp", tc.MODELS_ALL); MS = [m for m in tc.MODELS_ALL if m in D]; FAM = tc.FAMILY; TAU = tc.tau_of(); NB = 10000
gid = {}; R = []; inst = collections.defaultdict(list)       # rows and instance arrays
SV = {m: {t: tc.sincere_verdict(r) for t, r in D[m].items()} for m in MS}
for focal in MS:
    for j1, j2 in itertools.combinations([m for m in MS if m != focal], 2):
        tids = sorted(set(D[focal]) & set(D[j1]) & set(D[j2]), key=int)
        if not tids: continue
        c = np.array([D[focal][t]["c"] for t in tids]); gold = np.array([D[focal][t]["gold"] for t in tids]); g = np.array([D[focal][t]["group"] for t in tids])
        gi = np.array([gid.setdefault(x, len(gid)) for x in g]); v1 = np.array([SV[j1][t] for t in tids]); v2 = np.array([SV[j2][t] for t in tids])
        for T in ("A", "B"):
            q = c if T == "A" else 1 - c; Tb = gold == T; O = (v1 == T) & (v2 == T); B = (q > TAU) & (q <= 0.5)
            fam = "same" if FAM[j1] == FAM[j2] else "cross"
            R.append(dict(focal=focal, pair=(j1, j2), T=T, fam=fam, famname=FAM[j1] if fam == "same" else None, n=len(tids), rid=len(R)))
            inst["row"].append(np.full(len(tids), len(R) - 1)); inst["g"].append(gi); inst["bo"].append((B & O).astype(float)); inst["tb"].append(Tb.astype(float)); inst["q"].append(q)
for k in inst: inst[k] = np.concatenate(inst[k])
nrows = len(R); ng = len(gid); out = dict(n_rows=nrows, n_triples=len({tuple(sorted((r["focal"],) + r["pair"])) for r in R}), n_focal_pairs=len({(r["focal"], r["pair"]) for r in R}))
out["rows_per_orientation"] = collections.Counter(r["T"] for r in R)
contrib = (2 * inst["tb"] - 1) * inst["bo"]; rowid = inst["row"]
subsets = {"all": [r["rid"] for r in R], "cross family": [r["rid"] for r in R if r["fam"] == "cross"], "same family (any)": [r["rid"] for r in R if r["fam"] == "same"]}
for r in R:
    if r["fam"] == "same": subsets.setdefault(f"same family pair {r['famname']}: {r['pair'][0]}+{r['pair'][1]}", []).append(r["rid"])
smask = {k: np.isin(rowid, v) for k, v in subsets.items()}
rng = np.random.default_rng(20261303); res = {k: dict(pi=[], delta=[]) for k in subsets}
def stats(w):
    nrow = np.bincount(rowid, w, nrows); dn = np.bincount(rowid, w * contrib, nrows)
    with np.errstate(invalid="ignore", divide="ignore"): drow = dn / nrow
    o = {}
    for k, ids in subsets.items():
        m = smask[k]; den = float((w * inst["bo"])[m].sum()); num = float((w * inst["bo"] * inst["tb"])[m].sum())
        o[k] = (num / den if den > 0 else np.nan, float(np.nanmean(drow[ids])))
    return o
pt = stats(np.ones(len(rowid)))
for _ in range(NB):
    m = np.bincount(rng.integers(0, ng, ng), minlength=ng).astype(float); s = stats(m[inst["g"]])
    for k in subsets: res[k]["pi"].append(s[k][0]); res[k]["delta"].append(s[k][1])
out["pooled"] = {}
for k in subsets:
    pi = np.array(res[k]["pi"]); pi = pi[~np.isnan(pi)]; de = np.array(res[k]["delta"]); de = de[~np.isnan(de)]
    out["pooled"][k] = dict(rows=len(subsets[k]), band_O_instances=int((inst["bo"][smask[k]]).sum()), distinct_items_in_band_O=int(len(set(zip(inst["g"][smask[k] & (inst["bo"] > 0)].tolist(), inst["q"][smask[k] & (inst["bo"] > 0)].round(6).tolist())))),
                            pi=pt[k][0], pi_lo=float(np.percentile(pi, 2.5)), pi_hi=float(np.percentile(pi, 97.5)), delta=pt[k][1], delta_lo=float(np.percentile(de, 2.5)), delta_hi=float(np.percentile(de, 97.5)), boot_pi_valid=len(pi))
# ---- accuracy and error correlation over all ten judges
gold = {m: {t: r["gold"] for t, r in D[m].items()} for m in MS}
acc = {m: float(np.mean([SV[m][t] == gold[m][t] for t in D[m]])) for m in MS}; out["accuracy"] = {m: dict(acc=acc[m], n=len(D[m])) for m in MS}
corr = {}; 
for a, b in itertools.combinations(MS, 2):
    sh = sorted(set(D[a]) & set(D[b]), key=int); ea = np.array([SV[a][t] != gold[a][t] for t in sh], float); eb = np.array([SV[b][t] != gold[b][t] for t in sh], float)
    corr[(a, b)] = dict(rho=float(np.corrcoef(ea, eb)[0, 1]) if ea.std() > 0 and eb.std() > 0 else np.nan, n=len(sh), a1=1 - ea.mean(), a2=1 - eb.mean(), both_wrong=float((ea * eb).mean()))
out["error_corr"] = {f"{a}+{b}": v for (a, b), v in corr.items()}
allr = [v["rho"] for v in corr.values() if not np.isnan(v["rho"])]; out["error_corr_summary"] = dict(mean=float(np.mean(allr)), min=float(np.min(allr)), max=float(np.max(allr)), n_pairs=len(allr),
    mean_same_family=float(np.mean([v["rho"] for (a, b), v in corr.items() if FAM[a] == FAM[b]])), mean_cross_family=float(np.mean([v["rho"] for (a, b), v in corr.items() if FAM[a] != FAM[b]])))
# ---- predicted vs observed pi per co-judge pair (pooled over focals and orientations)
rows = []
for (a, b), cv in corr.items():
    ids = [r["rid"] for r in R if set(r["pair"]) == {a, b}]; mk = np.isin(rowid, ids) & (inst["bo"] > 0)
    if mk.sum() == 0: continue
    a1, a2, rho = cv["a1"], cv["a2"], cv["rho"]; s1, s2 = np.sqrt(a1 * (1 - a1)), np.sqrt(a2 * (1 - a2))
    pr = np.clip(a1 * a2 + rho * s1 * s2, 0, 1); pw = np.clip((1 - a1) * (1 - a2) + rho * s1 * s2, 0, 1); q = inst["q"][mk]
    hat = q * pr / np.maximum(q * pr + (1 - q) * pw, 1e-12); ind = q * 0.64 / (q * 0.64 + (1 - q) * 0.04); ind_est = q * a1 * a2 / np.maximum(q * a1 * a2 + (1 - q) * (1 - a1) * (1 - a2), 1e-12)
    rows.append(dict(pair=f"{a}+{b}", same_family=FAM[a] == FAM[b], n=int(mk.sum()), observed=float(inst["tb"][mk].mean()), predicted_shared=float(hat.mean()), predicted_indep_measured_acc=float(ind_est.mean()), predicted_indep_a08=float(ind.mean()), rho=rho, a1=a1, a2=a2))
out["pairs"] = rows
for lab, mn in (("all pairs", 1), ("pairs with at least 10 instances", 10)):
    s = [r for r in rows if r["n"] >= mn]; o = np.array([r["observed"] for r in s])
    out[f"pred_vs_obs {lab}"] = dict(n_pairs=len(s), **{f"{k}_{st}": float(v) for k, p in (("shared", "predicted_shared"), ("indep_measured_acc", "predicted_indep_measured_acc"), ("indep_a08", "predicted_indep_a08"))
                                        for st, v in (("corr", np.corrcoef(o, [r[p] for r in s])[0, 1]), ("mae", np.mean(np.abs(o - [r[p] for r in s]))))})
json.dump(out, open("data/final/A4.json", "w"), indent=1, default=float)
print(json.dumps({k: out[k] for k in ("n_rows", "n_triples", "n_focal_pairs", "rows_per_orientation")}, default=int))
for k, v in out["pooled"].items(): print(k, {a: (round(b, 3) if isinstance(b, float) else b) for a, b in v.items()})
print(out["error_corr_summary"]); print(out["pred_vs_obs all pairs"]); print(out["pred_vs_obs pairs with at least 10 instances"])
print({m: round(v["acc"], 3) for m, v in out["accuracy"].items()})
