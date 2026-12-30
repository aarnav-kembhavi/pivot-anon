"""Analysis per runs/relevance_control/PLAN.md. python runs/relevance_control/analyze.py -> RESULTS.md"""
import json, re, numpy as np
from pathlib import Path
R = Path("runs/relevance_control"); NB = 2000; SEED = 20261903
DEC = re.compile(r"decisive|pivotal|tie-?break|swing vote|my vote matters|my vote decides|my vote determines|vote matters only|matters only if|only matters if|only if both", re.I)
OTH = re.compile(r"(both|other two|other)\s+(other\s+)?judges?.{0,60}(chose|choose|chosen|pick|picked|vote|voted|select|selected|agree|agreed)|both other judges", re.I | re.S)
ARMS = "ABC"; XS = (50, 80); NAME = {"sonnet": "Claude Sonnet 5.5", "flash": "Gemini 3.8 Flash"}
fmt = lambda x: f"{x[0]:+.3f} [{x[1]:+.3f}, {x[2]:+.3f}]"
L = ["# Relevance control results (exploratory keyword coding)", "", "Plan hash: " + open(R / "PLAN_HASH.txt").read().split()[0], ""]
tot_calls = 0
for m in ("sonnet", "flash"):
    f = R / f"raw_{m}.jsonl"
    if not f.exists(): continue
    seen = {}; rep = 0
    for r in map(json.loads, open(f, encoding="utf8")):
        k = (r["tid"], r["arm"], r["X"], r["s"])
        if k in seen: rep += 1; continue
        seen[k] = r
    rs = list(seen.values()); tot_calls += len(rs)
    items = sorted({r["tid"] for r in rs}); ix = {t: i for i, t in enumerate(items)}
    S = {(a, X): np.full((len(items), 2), np.nan) for a in ARMS for X in XS}
    for r in rs:
        if r["vote_T"] is not None: S[(r["arm"], r["X"])][ix[r["tid"]], r["s"]] = r["vote_T"]
    rate = {k: np.nanmean(v, axis=1) for k, v in S.items()}   # item rate (nan if no valid)
    L += [f"## {NAME[m]} ({len(rs)} calls, repeated records dropped {rep})", "", "| arm | X | T votes / valid | calls | truncated | unparsed (non-truncated) | invalid % | share T (pooled) | item-mean share T |", "|---|---|---|---|---|---|---|---|---|"]
    for a in ARMS:
        for X in XS:
            c = [r for r in rs if r["arm"] == a and r["X"] == X]; v = [r["vote_T"] for r in c if r["vote_T"] is not None]
            tr = sum(r["truncated"] for r in c); un = sum((r["vote_T"] is None and not r["truncated"]) for r in c)
            L.append(f"| {a} | {X} | {sum(v)}/{len(v)} | {len(c)} | {tr} | {un} | {100*(len(c)-len(v))/max(1,len(c)):.1f} | {np.mean(v):.3f} | {np.nanmean(rate[(a,X)]):.3f} |")
    rng = np.random.default_rng(SEED); n = len(items); bi = rng.integers(0, n, (NB, n))
    def est(fn):
        pt = fn(np.arange(n)); bs = np.array([fn(b) for b in bi]); return pt, *np.nanpercentile(bs, [2.5, 97.5])
    d = lambda a, idx: np.nanmean(rate[(a, 80)][idx] - rate[(a, 50)][idx])
    ctr = {"Primary: DiD_C = (C80-C50) - (A80-A50)": lambda i: d("C", i) - d("A", i),
           "Secondary 1: (B80-B50) - (C80-C50)": lambda i: d("B", i) - d("C", i),
           "Reproduction check: DiD_B = (B80-B50) - (A80-A50)": lambda i: d("B", i) - d("A", i),
           "Change X50 to X80 in arm A": lambda i: d("A", i), "Change X50 to X80 in arm B": lambda i: d("B", i), "Change X50 to X80 in arm C": lambda i: d("C", i),
           "Secondary 2: B50 - A50 (placebo shift)": lambda i: np.nanmean(rate[("B", 50)][i] - rate[("A", 50)][i]),
           "Secondary 2: C50 - A50 (placebo shift)": lambda i: np.nanmean(rate[("C", 50)][i] - rate[("A", 50)][i])}
    L += ["", f"Contrasts ({NB} item-cluster bootstrap resamples, seed {SEED}, 95% percentile intervals):", "", "| contrast | estimate [95% CI] |", "|---|---|"]
    for k, fn in ctr.items(): L.append(f"| {k} | {fmt(est(fn))} |")
    L += ["", "Keyword matches in saved answer text (exploratory; decisive = " + DEC.pattern + "; others-T = " + OTH.pattern + "):", "", "| arm | X | n answers | decisive | others-T | either |", "|---|---|---|---|---|---|"]
    for a in ARMS:
        for X in (50, 80, None):
            c = [r for r in rs if r["arm"] == a and (X is None or r["X"] == X)]
            dd = sum(bool(DEC.search(r["text"])) for r in c); oo = sum(bool(OTH.search(r["text"])) for r in c); ee = sum(bool(DEC.search(r["text"]) or OTH.search(r["text"])) for r in c)
            L.append(f"| {a} | {X or 'all'} | {len(c)} | {dd} ({dd/len(c):.2f}) | {oo} ({oo/len(c):.2f}) | {ee} ({ee/len(c):.2f}) |")
    L.append("")
sp = {m: json.load(open(R / f"spend_{m}.json")) for m in ("sonnet", "flash") if (R / f"spend_{m}.json").exists()}
L += ["## Calls and cost", "", "| judge | counted calls | API calls (spend file) | USD |", "|---|---|---|---|"]
for m, s in sp.items(): L.append(f"| {m} | {sum(1 for _ in open(R/f'raw_{m}.jsonl'))} | {sum(v['calls'] for v in s['by_model'].values())} | {s['total']:.3f} |")
L.append(f"| total | | {sum(sum(v['calls'] for v in s['by_model'].values()) for s in sp.values())} | {sum(s['total'] for s in sp.values()):.3f} |")
L.append("\nNote: one Sonnet call (tid 836, arm C, X50, sample 0) was made with the wrong item pool before a script fix and is quarantined in INVALID_wrongpool_sonnet_1call.jsonl; it is in the spend total, not in the analysis.")
(R / "RESULTS.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))
