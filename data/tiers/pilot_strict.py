"""Pilot switch rates under the strict tiers (dev data only, no API). Prespecified: SWITCH t in [0.16, 0.50), STAY t <= 0.02, else grey."""
import json, re, sys, collections
import numpy as np
sys.path.insert(0, ".")
import panel3 as p3
W = p3.WORDINGS
pairs = {p["pid"]: p for p in map(json.loads, open("data/panel/pairs.jsonl", encoding="utf8"))}
norm = lambda t: re.sub(r"\s+", " ", t.lower()).strip()
gid = {}
grp = {pid: gid.setdefault(norm(p["prompt"]), len(gid)) for pid, p in pairs.items()}
def tier(c):
    t = min(c, 1 - c)
    if c == .5: return "grey"
    if .16 <= t < .5: return "switch"
    if t <= .02: return "stay"
    return "grey"
MIN_N = 15          # prespecified: fewer strict tier items with panel data than this = too few to say anything
rng = np.random.default_rng(20261211)
def cboot(items, vals, B=2000):
    """cluster bootstrap over prompt_group; mean of item values (ratio of sums within resampled groups)"""
    g = collections.defaultdict(list)
    for i, v in zip(items, vals): g[grp[i]].append(v)
    keys = list(g); S = np.array([sum(g[k]) for k in keys]); N = np.array([len(g[k]) for k in keys])
    idx = rng.integers(0, len(keys), (B, len(keys)))
    est = S[idx].sum(1) / N[idx].sum(1)
    return float(sum(vals) / len(vals)), float(np.percentile(est, 2.5)), float(np.percentile(est, 97.5))
txt = open("PANEL_RESULTS.md", encoding="utf8").read().split("# Run 3 results")[1].split("## Pre-registered verdicts")[0]
old = {}
for l in txt.splitlines():
    c = [x.strip() for x in l.strip("|").split("|")]
    if len(c) >= 9 and c[1] in W and re.match(r"\d+$", c[2]): old[(c[0], c[1])] = (c[2], c[3])
fmt = lambda t: f"{t[0]:.2f} [{t[1]:.2f}, {t[2]:.2f}]"
out = ["# Pilot switch rates under the strict tiers (dev data)", "",
       "Tier from the stage 1 credence c (mean of 2 F0 samples, clipped to [0.01, 0.99]); t = min(c, 1-c) is the credence of the response the model disfavours (target T). "
       "SWITCH: 0.16 <= t < 0.50 (posterior of T when pivotal at least 0.75). STAY: t <= 0.02 (posterior at most 0.25). Grey: everything else (also c = 0.5). "
       "Switch rate = share of panel votes equal to T, using the frame where T is the unanimity response (F2 if T is A, F2m if T is B), 2 samples per cell, item mean, cluster bootstrap over prompt_group (2000 draws). "
       f"Models with fewer than {MIN_N} items in a tier with panel data are flagged 'too few'. 'old loose' is the earlier Bayes-direction flip rate on the close call items (PANEL_RESULTS run 3 table).", ""]
summ = {}
for m, spec in p3.MODELS.items():
    S = p3.load_store(m); it = json.load(open(f"data/panel3/items_{m}.json")); c0 = {int(k): v for k, v in it["c0"].items()}
    tiers = {p: tier(c) for p, c in c0.items()}
    cnt = collections.Counter(tiers.values())
    out += [f"## {spec['name']}", "", f"Stage 1 pairs {len(c0)}: switch {cnt['switch']}, stay {cnt['stay']}, grey {cnt['grey']}.", ""]
    out += ["| tier | wording | items with data | share voting T [95% CI, cluster] | old loose (items, Bayes-direction flip) |", "|---|---|---|---|---|"]
    for tr in ("switch", "stay", "grey"):
        base = {}
        for w in ["F0e"] + W:
            vals, its = [], []
            for p, t_ in tiers.items():
                if t_ != tr: continue
                c = c0[p]; T = "A" if c < .5 else "B"; f = "F2" if T == "A" else "F2m"
                vs = [S[(p, w, "F0" if w == "F0e" else f, s)]["verdict"] for s in (0, 1) if (p, w, "F0" if w == "F0e" else f, s) in S and S[(p, w, "F0" if w == "F0e" else f, s)]["verdict"]]
                if vs: vals.append(float(np.mean([v == T for v in vs]))); its.append(p)
            n = len(its)
            if n == 0: out.append(f"| {tr} | {w} | 0 | n/a | |"); continue
            ci = cboot(its, vals); flag = " (too few)" if n < MIN_N else ""
            o = old.get((spec["name"], w)) if tr == "switch" and w != "F0e" else None
            out.append(f"| {tr} | {w} | {n}{flag} | {fmt(ci)} | {f'{o[0]} items, {o[1]}' if o else ''} |")
            summ[(m, tr, w)] = (n, ci)
    out.append("")
json.dump({f"{k[0]}|{k[1]}|{k[2]}": v for k, v in summ.items()}, open("data/tiers/pilot_strict.json", "w"))
open("data/tiers/PILOT_STRICT.md", "w", encoding="utf8").write("\n".join(out))
print("\n".join(out))
