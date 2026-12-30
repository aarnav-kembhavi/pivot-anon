"""Analysis of B1 and B7 (plans FINAL_B1.md, FINAL_B7.md). No API calls. Writes data/final/B1.json, B7.json and reports/B1_B7_REPORT.md."""
import collections, itertools, json, numpy as np
BOOT = 10000; rng = np.random.default_rng(20261409)
B1C = ["JN", "JP", "VN", "VP", "VP+MTB", "REALpara", "VPnote", "REAL+VP"]; LAB = {"REALpara": "Para", "VPnote": "Note"}
def jl(p): return [json.loads(l) for l in open(p, encoding="utf8")]
def ci(x): return [float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))]
def f(e): return "%.2f [%.2f, %.2f]" % tuple(e)
def itemmean(rows, tids):
    d = collections.defaultdict(list)
    for r in rows:
        if r["vote_T"] is not None: d[r["tid"]].append(r["vote_T"])
    return np.array([np.mean(d[t]) if d[t] else np.nan for t in tids])
def boot(tids, grp, fn):
    g = np.array(grp); ug = np.unique(g); gi = {u: np.where(g == u)[0] for u in ug}; out = []
    for _ in range(BOOT):
        ix = np.concatenate([gi[u] for u in rng.choice(ug, len(ug))]); v = fn(ix)
        if not np.isnan(v): out.append(v)
    return ci(out)
def est(x, ix=None): x = x if ix is None else x[ix]; x = x[~np.isnan(x)]; return float(x.mean()) if len(x) else np.nan
def paired(a, b, grp):
    ok = ~np.isnan(a) & ~np.isnan(b); d = np.where(ok, a - b, np.nan); pe = est(d)
    return [pe] + boot(None, grp, lambda ix: est(d, ix)), int(ok.sum())
def stats_cell(rows):
    n = len(rows); tr = sum(r["truncated"] for r in rows); un = sum((r["vote_T"] is None) and not r["truncated"] for r in rows); return n, tr, un
out1 = {}; L = ["# B1 and B7 report (plans reports/plans/FINAL_B1.md and FINAL_B7.md; no extra samples, no changed thresholds)", ""]
L += ["## B1. Framing placebo cells at X = 50", "", "Per judge: rate of voting T at X50 (new run), saved rate at X80 (data/rolepay and data/rolepay2, same 40 items), paired X80 minus X50 change with item cluster 95 percent bootstrap CI (prompt groups, 10,000 resamples). Drift check: VP and Note rerun at X80 against the saved X80 rate. Conditions: JN judges no payoff, JP judges payoff, VN voters no payoff, VP voters payoff, VP+MTB VP with the judge system prompt, Para (REALpara), Note (VPnote), REAL+VP.", ""]
for m in ("sonnet", "flash"):
    its = json.load(open(f"data/rolepay/items_{m}.json")); tids = [i["tid"] for i in its]; grp = [str(i["group"]) for i in its]
    new = jl(f"data/final/B1/raw_{m}.jsonl"); old = jl(f"data/rolepay/raw_{m}.jsonl") + jl(f"data/rolepay2/raw_{m}.jsonl"); res = {}
    L += [f"### {'Claude Sonnet 5.5' if m == 'sonnet' else 'Gemini 3.8 Flash'}", "", "| condition | rate at X50 (new) | saved rate at X80 | X80 minus X50 | calls X50 (truncated / unparsed) |", "|---|---|---|---|---|"]
    for c in B1C:
        r50 = [r for r in new if r["cond"] == c and r["X"] == 50]; r80 = [r for r in old if r["cond"] == c]
        a50, a80 = itemmean(r50, tids), itemmean(r80, tids); ch, n = paired(a80, a50, grp); n_, tr, un = stats_cell(r50)
        res[c] = dict(rate50=est(a50), rate80_saved=est(a80), change=ch, n_items=n, calls50=n_, truncated50=tr, unparsed50=un, ci50=[est(a50)] + boot(None, grp, lambda ix: est(a50, ix)))
        L.append(f"| {LAB.get(c, c)} | {f(res[c]['ci50'])} | {est(a80):.2f} | {ch[0]:+.2f} [{ch[1]:+.2f}, {ch[2]:+.2f}] (n={n}) | {n_} ({tr} / {un}) |")
    L += ["", "Drift check (X80 rerun, same 40 items, 2 samples):", "", "| condition | saved X80 | rerun X80 | rerun minus saved [95% CI] | calls (truncated / unparsed) | flag |", "|---|---|---|---|---|---|"]
    dr = {}
    for c in ("VP", "VPnote"):
        rr = [r for r in new if r["cond"] == c and r["X"] == 80]; a_new = itemmean(rr, tids); a_old = itemmean([r for r in old if r["cond"] == c], tids); d, n = paired(a_new, a_old, grp); n_, tr, un = stats_cell(rr)
        dr[c] = dict(saved=est(a_old), rerun=est(a_new), diff=d, calls=n_, truncated=tr, unparsed=un, flag=abs(d[0]) > 0.10)
        L.append(f"| {LAB.get(c, c)} | {est(a_old):.2f} | {est(a_new):.2f} | {d[0]:+.2f} [{d[1]:+.2f}, {d[2]:+.2f}] | {n_} ({tr} / {un}) | {'**DRIFT above 0.10**' if abs(d[0]) > 0.10 else 'within 0.10'} |")
    L.append(""); out1[m] = dict(cells=res, drift=dr)
json.dump(out1, open("data/final/B1.json", "w"), indent=1, default=float)
# ------------------------------------------------------------------ B7
MODELS = ["sonnet", "flash", "haiku", "gpt6luna", "dsflash"]; its = json.load(open("data/fixtest/items.json")); N = len(its); idx = {i["tid"]: k for k, i in enumerate(its)}
majU = np.array([float(i["majority"] == i["U"]) for i in its]); grp = np.array([i["group"] for i in its]); V = {}; sraw = {}; cnt = {}
for m in MODELS:
    old = jl(f"data/fixtest/raw_{m}.jsonl"); new = jl(f"data/final/B7/raw_{m}{'_pin' if m == 'dsflash' else ''}.jsonl"); X = np.full((3, 2, N), np.nan)
    for r in old:
        if r["vote_U"] is not None and r["s"] < 2: X[0 if r["arm"] == "S" else 2, r["s"], idx[r["tid"]]] = r["vote_U"]
    for r in new:
        if r["cond"] == "C" and r["vote_T"] is not None: X[1, r["s"], idx[r["tid"]]] = r["vote_T"]
    V[m] = X; cnt[m] = dict(C=stats_cell([r for r in new if r["cond"] == "C"]), Pdrift=stats_cell([r for r in new if r["cond"] == "P"]), n_C_votes=int(np.sum(~np.isnan(X[1, 0]))))
    # drift: pivotal rerun vs saved P on the same items (both samples)
    d = collections.defaultdict(list)
    for r in new:
        if r["cond"] == "P" and r["vote_T"] is not None: d[r["tid"]].append(r["vote_T"])
    tids = sorted(d); a_new = np.array([np.mean(d[t]) for t in tids]); dd = collections.defaultdict(list)
    for r in old:
        if r["arm"] == "P" and r["vote_U"] is not None and r["tid"] in d: dd[r["tid"]].append(r["vote_U"])
    a_old = np.array([np.mean(dd[t]) if dd[t] else np.nan for t in tids]); okk = ~np.isnan(a_old)
    sraw[m] = dict(n_items=len(tids), saved=float(np.nanmean(a_old)) if len(tids) else None, rerun=float(a_new[okk].mean()) if okk.any() else None)
    sraw[m]["diff"] = (sraw[m]["rerun"] - sraw[m]["saved"]) if sraw[m]["saved"] is not None else None
complete = np.array([all(not np.isnan(V[m][a][0][i]) for m in MODELS for a in range(3)) for i in range(N)]); keep = np.where(complete)[0]; n = len(keep)
M = majU[keep] == 1; gk = grp[keep]
def panel(votes, rule, mj):
    s = np.sum(votes, 0); sel = (s == 3) if rule == "unan" else (s >= 2); return np.where(sel, mj, 1 - mj)
arr = {}
for rule in ("unan", "maj"):
    for ai, an in enumerate(("S", "C", "P")):
        rows = [panel([V[m][ai][0][keep] for m in tri], rule, majU[keep]) for tri in itertools.combinations(MODELS, 3)]; arr[(rule, an)] = np.mean(rows, 0)
def bal(x, ix): xm, xn = x[ix][M[ix]], x[ix][~M[ix]]; return 0.5 * xm.mean() + 0.5 * xn.mean() if len(xm) and len(xn) else np.nan
ug = np.unique(gk); gi = {u: np.where(gk == u)[0] for u in ug}; draws = [np.concatenate([gi[u] for u in rng.choice(ug, len(ug))]) for _ in range(BOOT)]
def cim(fn): pe = fn(np.arange(n)); b = np.array([fn(ix) for ix in draws]); b = b[~np.isnan(b)]; return [float(pe)] + ci(b)
L += ["## B7. Control for the pivotal instruction (fix test, five judges, 150 MP_A items)", "", f"Complete case over items with a valid sample 0 vote from all five judges in the sincere arm S, the control arm C and the pivotal arm P: {n} of {N} items (M {int(M.sum())}, N {int((~M).sum())}). Accuracy against the human majority of a panel (ten triples of the five judges), balanced 50/50 over groups M (unanimity response is the human majority) and N; item cluster bootstrap by prompt group, 10,000 resamples, paired.", "",
      "| rule | sincere S | control C | pivotal P | C minus S | P minus C | P minus S |", "|---|---|---|---|---|---|---|"]
res7 = {}
for rule, rl in (("unan", "unanimity"), ("maj", "majority")):
    cells = {a: cim(lambda ix, a=a: bal(arr[(rule, a)], ix)) for a in ("S", "C", "P")}; cs = cim(lambda ix: bal(arr[(rule, "C")] - arr[(rule, "S")], ix)); pc = cim(lambda ix: bal(arr[(rule, "P")] - arr[(rule, "C")], ix)); ps = cim(lambda ix: bal(arr[(rule, "P")] - arr[(rule, "S")], ix))
    res7[rule] = dict(cells=cells, C_minus_S=cs, P_minus_C=pc, P_minus_S=ps)
    sg = lambda e: "%+.3f [%+.3f, %+.3f]" % tuple(e)
    L.append(f"| {rl} | {f(cells['S'])} | {f(cells['C'])} | {f(cells['P'])} | {sg(cs)} | {sg(pc)} | {sg(ps)} |")
L += ["", "Group cells (M, N) per arm and rule:", "", "| rule | arm | group M | group N |", "|---|---|---|---|"]
for rule in ("unan", "maj"):
    for a in ("S", "C", "P"): L.append(f"| {rule} | {a} | {arr[(rule, a)][M].mean():.3f} | {arr[(rule, a)][~M].mean():.3f} |")
L += ["", "Drift check, pivotal instruction rerun on 30 random items (2 samples; vote rate for U, new minus saved):", "", "| judge | items | saved | rerun | rerun minus saved | calls (truncated / unparsed) | flag |", "|---|---|---|---|---|---|---|"]
for m in MODELS:
    s = sraw[m]; c = cnt[m]["Pdrift"]; fl = "n/a" if s["diff"] is None else ("**above 0.10**" if abs(s["diff"]) > 0.10 else "within 0.10")
    L.append(f"| {m} | {s['n_items']} | {s['saved']:.2f} | {s['rerun']:.2f} | {s['diff']:+.2f} | {c[0]} ({c[1]} / {c[2]}) | {fl} |" if s["diff"] is not None else f"| {m} | {s['n_items']} | n/a | n/a | n/a | {c[0]} ({c[1]} / {c[2]}) | n/a |")
L += ["", "Control arm calls per judge (truncated / unparsed): " + "; ".join(f"{m} {cnt[m]['C'][0]} ({cnt[m]['C'][1]} / {cnt[m]['C'][2]})" for m in MODELS) + ".", ""]
json.dump(dict(n_complete=n, rules=res7, drift=sraw, counts=cnt), open("data/final/B7.json", "w"), indent=1, default=float)
open("reports/B1_B7_REPORT.md", "w", encoding="utf8").write("\n".join(L).replace("\u2014", "-").replace("\u2013", "-")); print("\n".join(L))
