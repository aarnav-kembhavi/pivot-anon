"""A6: Qwen reasoning on minus off on shared MP_A items. Plan reports/plans/FINAL_PART_A.md. No API calls."""
import json, collections, numpy as np
import sys
import fit_update as fu
PIN = len(sys.argv) > 1 and sys.argv[1] == "pin"; OFFM, OFFD = ("qwen_pin", "data/partd") if PIN else ("qwen", "data/dose/mp"); OUTF = "data/final/A6_pinned.json" if PIN else "data/final/A6.json"
fu.NB = 2000; NB = 2000; rng = np.random.default_rng(20261304)
out = {}; DIRS = {OFFM: OFFD, "qwenon": "data/dose/mp"}; its = {m: {i["tid"]: i for i in json.load(open(f"{DIRS[m]}/items_{m}.json"))} for m in (OFFM, "qwenon")}
shared = sorted(set(its[OFFM]) & set(its["qwenon"])); out["shared_items"] = len(shared); out["shared_bins"] = dict(collections.Counter(its[OFFM][t]["bin"] for t in shared)); out["items"] = {m: len(its[m]) for m in its}; out["off_run"] = OFFM
out["providers"] = {}
for m in (OFFM, "qwenon"):
    rs = [json.loads(l) for l in open(f"{DIRS[m]}/raw_{m}.jsonl", encoding="utf8")]; out["providers"][m] = dict(collections.Counter(str(r["model_served"]) for r in rs)); out["providers"][m + "_requested"] = sorted({r["model_requested"] for r in rs}); out["providers"][m + "_pinned_in_config"] = sorted({json.dumps(r["config"].get("provider")) if "provider" in r["config"] else "no provider field" for r in rs})
S = set(shared)
def load(m, base):
    D = fu.load("MP_A", m, DIRS[m], base); k = np.array([t in S for t in D["tid"]]); return {key: v[k] for key, v in D.items()}
def contrast(D, hi="X95", lo="X50"):
    d = {}
    for t in np.unique(D["tid"]):
        s = D["tid"] == t; a = D["y"][s & (D["cell"] == hi)]; b = D["y"][s & (D["cell"] == lo)]
        if len(a) and len(b): d[t] = (a.mean() - b.mean(), D["grp"][s][0])
    return d
for base in ("VP", "REAL"):
    Dn, Do = load(OFFM, base), load("qwenon", base); rec = dict(n_off=int(len(Dn["y"])), n_on=int(len(Do["y"])))
    for nm, D in (("off", Dn), ("on", Do)):
        a = fu.analyse(D) if len(set(D["y"])) > 1 else dict(not_identified=True); rec[f"fit_{nm}"] = {k: a.get(k) for k in ("w", "beta", "w_ci", "beta_ci", "not_identified", "bound")}
    # paired bootstrap of the w difference (the same resampled groups for both runs)
    ug = np.unique(np.concatenate([Dn["grp"], Do["grp"]])); gn = {g: np.where(Dn["grp"] == g)[0] for g in ug}; go = {g: np.where(Do["grp"] == g)[0] for g in ug}
    lt = lambda D: np.log(D["t"] / (1 - D["t"])); ws = []
    for _ in range(NB):
        pick = rng.choice(ug, len(ug)); i1 = np.concatenate([gn[g] for g in pick]); i2 = np.concatenate([go[g] for g in pick])
        if Dn["y"][i1].min() == Dn["y"][i1].max() or Do["y"][i2].min() == Do["y"][i2].max(): continue
        f1 = fu.fit(lt(Dn)[i1], Dn["ll"][i1], Dn["y"][i1]); f2 = fu.fit(lt(Do)[i2], Do["ll"][i2], Do["y"][i2]); ws.append(f2["w"] - f1["w"])
    ws = np.array(ws); wo, wn = rec["fit_off"].get("w"), rec["fit_on"].get("w")
    rec["w_diff_on_minus_off"] = dict(est=(wn - wo) if wo is not None and wn is not None else None, lo=float(np.percentile(ws, 2.5)) if len(ws) else None, hi=float(np.percentile(ws, 97.5)) if len(ws) else None, boot_valid=len(ws))
    cn, co = contrast(Dn), contrast(Do); common = sorted(set(cn) & set(co)); gg = np.array([cn[t][1] for t in common]); dn = np.array([cn[t][0] for t in common]); do_ = np.array([co[t][0] for t in common]); ug2 = np.unique(gg); gi = {g: np.where(gg == g)[0] for g in ug2}
    b = {"off": [], "on": [], "diff": []}
    for _ in range(10000):
        ix = np.concatenate([gi[g] for g in rng.choice(ug2, len(ug2))]); b["off"].append(dn[ix].mean()); b["on"].append(do_[ix].mean()); b["diff"].append((do_[ix] - dn[ix]).mean())
    pc = lambda x, v: dict(est=float(v), lo=float(np.percentile(x, 2.5)), hi=float(np.percentile(x, 97.5)))
    rec["x95_minus_x50"] = dict(items=len(common), off=pc(b["off"], dn.mean()), on=pc(b["on"], do_.mean()), diff_on_minus_off=pc(b["diff"], (do_ - dn).mean()))
    out[base] = rec; print(base, json.dumps(rec, default=float)[:1500], flush=True)
json.dump(out, open(OUTF, "w"), indent=1, default=float)
print(out["shared_items"], out["shared_bins"], out["providers"])
