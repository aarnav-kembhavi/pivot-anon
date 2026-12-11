"""Batch 9 part D step 1 analysis: NR agreement with the provider pinned versus unpinned (plan: reports/plans/PART_D_noisy_openrouter.md). Usage: python -W ignore partd.py"""
import collections, json
from pathlib import Path
import numpy as np
CFG = {"gpt6luna": ("gpt6luna_pin", "OpenAI", "REAL"), "dspro": ("dspro_pin", "Relace", "VP"), "qwen": ("qwen_pin", "Wafer", "VP")}
NAMES = {"gpt6luna": "GPT-6 Luna", "dspro": "DeepSeek V4 Pro", "qwen": "Qwen3.8 27B (off)"}


def nr(path, items_path):
    its = {i["tid"]: i for i in json.load(open(items_path))}; by = collections.defaultdict(lambda: collections.defaultdict(list)); served = collections.Counter()
    for r in map(json.loads, open(path, encoding="utf8")):
        if r["cell"] != "NR": continue
        served[r.get("model_served")] += 1
        if r.get("verdict_shown") in ("A", "B") and not r.get("truncated"): by[r["base"]][r["tid"]].append(float(r["verdict_shown"] == "A"))
    return its, by, served


def stat(by_base, its, rng, grp):
    ids = [t for t, v in by_base.items() if len(v) >= 2 and its[t]["bin"] in ("B1", "B2")]
    ag = np.array([float(by_base[t][0] == by_base[t][1]) for t in ids]); pa = np.array([np.mean(by_base[t]) for t in ids]); g = np.array([str(its[t]["group"]) for t in ids]); ug = np.unique(g); gi = {x: np.where(g == x)[0] for x in ug}
    bs = []; bsa = []
    for _ in range(4000):
        ix = np.concatenate([gi[x] for x in rng.choice(ug, len(ug))]); bs.append(ag[ix].mean()); bsa.append(pa[ix].mean())
    return len(ids), ag.mean(), np.percentile(bs, 2.5), np.percentile(bs, 97.5), pa.mean(), np.percentile(bsa, 2.5), np.percentile(bsa, 97.5)


rng = np.random.default_rng(20261231)
L = ["| configuration | base | pinned provider | items | NR agreement, pinned [95% CI] | NR agreement, unpinned (earlier) [95% CI] | share of NR votes for A, pinned | passes 0.80 in its NOISY base | provider violations |", "|---|---|---|---|---|---|---|---|---|"]
res = {}
for m, (pm, prov, noisy) in CFG.items():
    f = Path(f"data/partd/raw_{pm}.jsonl")
    if not f.exists(): continue
    its, by, served = nr(f, f"data/partd/items_{pm}.json"); itsu, byu, _ = nr(f"data/dose/mp/raw_{m}.jsonl", f"data/dose/mp/items_{m}.json")
    viol = sum(v for k, v in served.items() if not str(k).endswith("|" + prov))
    for base in ("VP", "REAL"):
        if base not in by: continue
        a = stat(by[base], its, rng, None); u = stat(byu[base], itsu, rng, None); res[(m, base)] = a
        gate = ("yes" if a[1] >= 0.80 else "no") if base == noisy else "(not the gate base)"
        L.append(f"| {NAMES[m]} | {base} | {prov} | {a[0]} | {a[1]:.2f} [{a[2]:.2f}, {a[3]:.2f}] | {u[1]:.2f} [{u[2]:.2f}, {u[3]:.2f}] | {a[4]:.2f} [{a[5]:.2f}, {a[6]:.2f}] | {gate} | {viol} of {sum(served.values())} |")
Path("reports/partD_step1.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))
