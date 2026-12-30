"""Analysis of the 3-judge (now 2-judge) REAL sentence run, plan reports/plans/REAL_SENTENCE_3.md. No API calls."""
import json, collections
from pathlib import Path
import numpy as np
ROOT = Path("data/final/RSENT3"); NB = 10000; SEED = 20261702
NAME = dict(qwenon_pin="Qwen3.8 27B reasoning on (pinned Wafer, 12,000 tokens)", gpt62sol="GPT-6.2 Sol")


def load(m):
    seen, rows, dup = set(), [], 0
    for l in open(ROOT / f"raw_{m}.jsonl", encoding="utf8"):
        if not l.strip(): continue
        r = json.loads(l); k = (r["tid"], r["sent"], r["X"], r["s"])
        if k in seen: dup += 1; continue
        seen.add(k); rows.append(r)
    return rows, dup


def run(m):
    rows, dup = load(m); out = dict(name=NAME[m], records=len(rows), dup=dup)
    def sel(b): return [r for r in rows if b is None or r["bin"] == b]
    cells = {}
    for b in (None, "B1", "B2"):
        for s in (0, 1):
            for X in (50, 80):
                rr = [r for r in sel(b) if r["sent"] == s and r["X"] == X]; v = [r["vote_T"] for r in rr if r["vote_T"] is not None]
                cells[(b, s, X)] = dict(T=sum(v), valid=len(v), calls=len(rr), trunc=sum(bool(r["truncated"]) for r in rr), unp=sum(r["vote_T"] is None for r in rr))
    out["cells"] = cells
    items = sorted({r["tid"] for r in rows}); grp = {r["tid"]: r["group"] for r in rows}; binof = {r["tid"]: r["bin"] for r in rows}
    cell = collections.defaultdict(list)
    for r in rows:
        if r["vote_T"] is not None: cell[(r["tid"], r["sent"], r["X"])].append(r["vote_T"])
    R = lambda t, s, X: (np.mean(cell[(t, s, X)]) if cell.get((t, s, X)) else np.nan)
    con = {"change X50 to X80 without sentence": lambda t: R(t, 0, 80) - R(t, 0, 50), "change X50 to X80 with sentence": lambda t: R(t, 1, 80) - R(t, 1, 50),
           "PRIMARY difference (with minus without)": lambda t: (R(t, 1, 80) - R(t, 1, 50)) - (R(t, 0, 80) - R(t, 0, 50)),
           "X50 with minus without (copy check)": lambda t: R(t, 1, 50) - R(t, 0, 50)}
    res = {}
    for b in (None, "B1", "B2"):
        its = [t for t in items if b is None or binof[t] == b]; gs = sorted({grp[t] for t in its}); gi = {g: [i for i, t in enumerate(its) if grp[t] == g] for g in gs}
        rng = np.random.default_rng(SEED); picks = [np.concatenate([gi[g] for g in rng.choice(gs, len(gs))]) for _ in range(NB)]
        for k, f in con.items():
            v = np.array([f(t) for t in its]); est = float(np.nanmean(v)); bs = np.array([np.nanmean(v[p]) for p in picks])
            p = min(1.0, max(2 * min((bs <= 0).mean(), (bs >= 0).mean()), 1 / (NB + 1)))
            res[(b, k)] = dict(est=est, ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], p=float(p), n=len(its))
    out["con"] = res; return out


def main():
    ms = [m for m in NAME if (ROOT / f"raw_{m}.jsonl").exists()]; A = {m: run(m) for m in ms}
    ps = {m: A[m]["con"][(None, "PRIMARY difference (with minus without)")]["p"] for m in ms}
    order = sorted(ms, key=lambda m: ps[m]); adj = {}; prev = 0.0
    for i, m in enumerate(order): prev = max(prev, min(1.0, (len(ms) - i) * ps[m])); adj[m] = prev
    L = ["# REAL with and without the 'suppose' sentence, Qwen reasoning (pinned) and GPT-6.2 Sol", "",
         "Plan reports/plans/REAL_SENTENCE_3.md (hashed, amended 2026-12-26: Opus dropped for cost before any data, Holm over two judges). Each judge: its own 15 B1 + 15 B2 MP_A items, REAL prompt, 2 samples, X in {50, 80}, with/without sentence = 240 calls. Contrasts paired over items; 95% percentile cluster bootstrap over prompt groups (10,000); Holm over the judges.", ""]
    for m in ms:
        a = A[m]; L += [f"## {a['name']}", "", f"{a['records']} distinct call records; repeated records dropped: {a['dup']}.", "",
                        "| items | sentence | X | T votes / valid | rate | calls | truncated | unparsed |", "|---|---|---|---|---|---|---|---|"]
        for b, bn in ((None, "B1+B2"), ("B1", "B1"), ("B2", "B2")):
            for s in (0, 1):
                for X in (50, 80):
                    c = a["cells"][(b, s, X)]; L.append(f"| {bn} | {'with' if s else 'without'} | {X} | {c['T']} / {c['valid']} | {c['T'] / max(c['valid'], 1):.2f} | {c['calls']} | {c['trunc']} | {c['unp']} |")
        L += ["", "| items | contrast | estimate [95% CI] | bootstrap p | n items |", "|---|---|---|---|---|"]
        for (b, k), v in a["con"].items(): L.append(f"| {b or 'B1+B2'} | {k} | {v['est']:+.2f} [{v['ci'][0]:+.2f}, {v['ci'][1]:+.2f}] | {v['p']:.4f} | {v['n']} |")
        L.append("")
    L += ["## Primary test with Holm", "", "| judge | primary difference [95% CI] | raw p | Holm adjusted p | passes (adj p < 0.05 and estimate > 0) |", "|---|---|---|---|---|"]
    for m in ms:
        v = A[m]["con"][(None, "PRIMARY difference (with minus without)")]; L.append(f"| {A[m]['name']} | {v['est']:+.2f} [{v['ci'][0]:+.2f}, {v['ci'][1]:+.2f}] | {v['p']:.4f} | {adj[m]:.4f} | {'yes' if adj[m] < 0.05 and v['est'] > 0 else 'no'} |")
    Path("reports/REAL_SENTENCE3_REPORT.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))


if __name__ == "__main__": main()
