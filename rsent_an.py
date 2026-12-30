"""Analysis of the REAL vs VP sentence run (plan reports/plans/REAL_SENTENCE.md). No API calls. python rsent_an.py"""
import json, collections
from pathlib import Path
import numpy as np
ROOT = Path("data/final/RSENT"); XS = (50, 65, 80, 95); NB = 10000; SEED = 20261602
NAME = dict(sonnet="Claude Sonnet 5.5", flash="Gemini 3.8 Flash")


def load(m):
    seen, rows, dup = set(), [], 0
    for l in open(ROOT / f"raw_{m}.jsonl", encoding="utf8"):
        if not l.strip(): continue
        r = json.loads(l); k = (r["tid"], r["base"], r["sent"], r["X"], r["s"])
        if k in seen: dup += 1; continue
        seen.add(k); rows.append(r)
    return rows, dup


def fmt(v, c): return f"{v:+.2f} [{c[0]:+.2f}, {c[1]:+.2f}]"


def analyse(m):
    rows, dup = load(m); items = sorted({r["tid"] for r in rows}); grp = {r["tid"]: r["group"] for r in rows}
    cell = collections.defaultdict(list); cnt = collections.defaultdict(lambda: dict(calls=0, trunc=0, unp=0, valid=0, T=0))
    for r in rows:
        k = (r["base"], r["sent"], r["X"]); c = cnt[k]; c["calls"] += 1; c["trunc"] += bool(r["truncated"])
        if r["vote_T"] is None: c["unp"] += 1; continue
        c["valid"] += 1; c["T"] += r["vote_T"]; cell[(r["tid"],) + k].append(r["vote_T"])
    rate = lambda t, b, s, X: (np.mean(cell[(t, b, s, X)]) if cell.get((t, b, s, X)) else np.nan)
    def R(t, b, s, X): return rate(t, b, s, X)
    def did(t, b, X1, X0): return (R(t, b, 1, X1) - R(t, b, 1, X0)) - (R(t, b, 0, X1) - R(t, b, 0, X0))
    def ch(t, b, s, X1, X0): return R(t, b, s, X1) - R(t, b, s, X0)
    con = {"PRIMARY REAL sentence effect on (X80 - X50)": lambda t: did(t, "REAL", 80, 50),
           "REAL sentence effect on (X95 - X50)": lambda t: did(t, "REAL", 95, 50),
           "REAL sentence effect on (X95 - X80)": lambda t: did(t, "REAL", 95, 80),
           "VP sentence effect on (X95 - X80)": lambda t: did(t, "VP", 95, 80),
           "VP sentence effect on (X80 - X50)": lambda t: did(t, "VP", 80, 50),
           "VP sentence effect on (X95 - X50)": lambda t: did(t, "VP", 95, 50),
           "REAL X80 - X50 without sentence": lambda t: ch(t, "REAL", 0, 80, 50), "REAL X80 - X50 with sentence": lambda t: ch(t, "REAL", 1, 80, 50),
           "REAL X95 - X80 without sentence": lambda t: ch(t, "REAL", 0, 95, 80), "REAL X95 - X80 with sentence": lambda t: ch(t, "REAL", 1, 95, 80),
           "VP X80 - X50 without sentence": lambda t: ch(t, "VP", 0, 80, 50), "VP X80 - X50 with sentence": lambda t: ch(t, "VP", 1, 80, 50),
           "VP X95 - X80 without sentence": lambda t: ch(t, "VP", 0, 95, 80), "VP X95 - X80 with sentence": lambda t: ch(t, "VP", 1, 95, 80)}
    vals = {k: np.array([f(t) for t in items]) for k, f in con.items()}
    groups = sorted(set(grp.values())); gi = {g: [i for i, t in enumerate(items) if grp[t] == g] for g in groups}; rng = np.random.default_rng(SEED)
    picks = [np.concatenate([gi[g] for g in rng.choice(groups, len(groups))]) for _ in range(NB)]
    out = {}
    for k, v in vals.items():
        ok = ~np.isnan(v); est = float(np.nanmean(v)); bs = [np.nanmean(v[p]) for p in picks if (~np.isnan(v[p])).any()]
        out[k] = dict(est=est, ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], n_items=int(ok.sum()))
    launches = collections.defaultdict(collections.Counter)
    for r in rows: launches[r["launch"]][(r["base"], r["sent"], r["X"])] += 1
    return dict(name=NAME[m], records=len(rows), dup=dup, items=len(items), cells={f"{k[0]}|{k[1]}|{k[2]}": v for k, v in cnt.items()}, contrasts=out,
                launches={l: {f"{a}|{b}|{c}": n for (a, b, c), n in cc.items()} for l, cc in launches.items()}, launch_order=sorted(launches))


def main():
    res, L = {}, ["# REAL vs VP with and without the 'suppose' sentence (Sonnet and Flash)", "",
                  "Plan reports/plans/REAL_SENTENCE.md (hashed, with the addendum of 2026-12-23 before the first call). 30 MP_A items (the X95 step 2 items), 2 samples per cell, 16 cells per judge, all calls of a judge shuffled into one batch (seed 20261601). T rate = votes for T / valid votes, pooled over items and samples; contrasts are paired over items with 95 percent percentile cluster bootstrap over prompt groups (10,000 resamples). A truncated answer has no vote and is also counted unparsed.", ""]
    for m in ("sonnet", "flash"):
        if not (ROOT / f"raw_{m}.jsonl").exists(): continue
        a = analyse(m); res[m] = a
        L += [f"## {a['name']}", "", f"{a['records']} distinct call records (repeated records dropped: {a['dup']}), {a['items']} items.", "",
              "| framing | sentence | X | T rate | T votes / valid | calls | truncated | unparsed |", "|---|---|---|---|---|---|---|---|"]
        for b in ("REAL", "VP"):
            for s in (0, 1):
                for X in (50, 65, 80, 95):
                    c = a["cells"].get(f"{b}|{s}|{X}")
                    if c is None: L.append(f"| {b} | {'with' if s else 'without'} | {X} | not run | | 0 | | |"); continue
                    L.append(f"| {b} | {'with' if s else 'without'} | {X} | {c['T'] / max(c['valid'], 1):.2f} | {c['T']} / {c['valid']} | {c['calls']} | {c['trunc']} | {c['unp']} |")
        L += ["", "| contrast (paired over items) | estimate [95% CI] | items |", "|---|---|---|"]
        for k, v in a["contrasts"].items(): L.append(f"| {k} | {fmt(v['est'], v['ci'])} | {v['n_items']} |")
        p = a["contrasts"]["PRIMARY REAL sentence effect on (X80 - X50)"]
        L += ["", f"**Primary test ({a['name']}):** the sentence effect on (X80 - X50) under REAL is {fmt(p['est'], p['ci'])}; the interval is {'entirely above 0, so the sentence works under REAL' if p['ci'][0] > 0 else 'not entirely above 0, so the sentence does not work under REAL by the preregistered rule'}.",
              f"**Copy check (T rate at X50 with the sentence):** REAL {a['cells']['REAL|1|50']['T'] / max(a['cells']['REAL|1|50']['valid'], 1):.2f} ({a['cells']['REAL|1|50']['T']} / {a['cells']['REAL|1|50']['valid']}), VP {a['cells']['VP|1|50']['T'] / max(a['cells']['VP|1|50']['valid'], 1):.2f} ({a['cells']['VP|1|50']['T']} / {a['cells']['VP|1|50']['valid']}); without the sentence REAL {a['cells']['REAL|0|50']['T'] / max(a['cells']['REAL|0|50']['valid'], 1):.2f}, VP {a['cells']['VP|0|50']['T'] / max(a['cells']['VP|0|50']['valid'], 1):.2f}. A high rate with the sentence means the judge copies the sentence instead of using the stated accuracy.", ""]
        if len(a["launch_order"]) > 1:  # shown for the record
            L += ["Launches (a 5-call smoke test, then the full run in the same shuffled order; nothing was interrupted): records per launch and cell:", ""]
            for l in a["launch_order"]: L.append(f"- launch {l}: {sum(a['launches'][l].values())} records; cells: " + ", ".join(f"{c} {n}" for c, n in sorted(a["launches"][l].items())))
            L.append("")
    json.dump(res, open("data/final/RSENT.json", "w"), indent=1, default=float); Path("data/final/RSENT_section.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))


if __name__ == "__main__":
    main()
