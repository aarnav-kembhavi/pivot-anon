"""Freeze a held-out test pool. No API. Seeded. Run once; the output is test data (never tune on it)."""
import json, re, random, hashlib, sys
import pandas as pd
sys.path.insert(0, ".")
import panel_judges as pj
SEED = 20261209
MAXLEN = pj.MAXLEN; STRATA = pj.STRATA; TARGET = 1000
df = pd.read_parquet("data/panel/rb_filtered.parquet")
df = df[(df.prompt.str.len() + df.chosen.str.len() + df.rejected.str.len()) <= MAXLEN]
df = df[df.subset.isin(STRATA)].copy()
dev = [json.loads(l) for l in open("data/panel/pairs.jsonl", encoding="utf8")]
dev_ids = {(p["subset"], p["id"]) for p in dev}
norm = lambda t: re.sub(r"\s+", " ", t.lower()).strip()
def sh(t, k=3):
    w = re.findall(r"\w+", t.lower()); return set(zip(*[w[i:] for i in range(k)])) or set(w)
dev_prompt_n = {norm(p["prompt"]) for p in dev}
dev_P = [sh(p["prompt"]) for p in dev]; dev_F = [sh(p["prompt"] + " " + p["A"] + " " + p["B"]) for p in dev]
jac = lambda a, b: len(a & b) / max(1, len(a | b))
rows = []; why = {"dev_id": 0, "dev_prompt_exact": 0, "dev_prompt_near(>=0.8)": 0, "dev_full_near(>=0.5)": 0}
for r in df.itertuples():
    if (r.subset, str(r.id)) in dev_ids: why["dev_id"] += 1; continue
    if norm(r.prompt) in dev_prompt_n: why["dev_prompt_exact"] += 1; continue
    P = sh(r.prompt); F = sh(r.prompt + " " + r.chosen + " " + r.rejected)
    if any(jac(P, q) >= .8 for q in dev_P): why["dev_prompt_near(>=0.8)"] += 1; continue
    if any(jac(F, q) >= .5 for q in dev_F): why["dev_full_near(>=0.5)"] += 1; continue
    rows.append(r)
rng = random.Random(SEED)
rows.sort(key=lambda r: (r.subset, str(r.id)))
rng.shuffle(rows)
keep = rows        # repeated prompts inside the pool are allowed (needed to reach 1000); they carry a prompt_group id for clustering
grp = {}
avail = pd.Series([r.subset for r in keep]).value_counts().to_dict()
w = {s: n for s, n in STRATA.items()}
alloc = {s: 0 for s in STRATA}; left = TARGET; free = set(STRATA)
while left > 0 and free:
    tw = sum(w[s] for s in free)
    prop = {s: left * w[s] / tw for s in free}
    capped = [s for s in free if alloc[s] + prop[s] >= avail.get(s, 0)]
    if capped:
        for s in capped:
            left -= avail.get(s, 0) - alloc[s]; alloc[s] = avail.get(s, 0); free.discard(s)
    else:
        base = {s: int(prop[s]) for s in free}
        rem = left - sum(base.values())
        for s in sorted(free, key=lambda s: -(prop[s] - base[s]))[:rem]: base[s] += 1
        for s in free: alloc[s] += base[s]
        left = 0
out = []
for s in STRATA:
    cand = [r for r in keep if r.subset == s]            # already in seeded random order
    for r in cand[:alloc[s]]:
        a_first = rng.random() < 0.5
        out.append(dict(id=str(r.id), subset=s, hard=s not in ("alpacaeval-easy", "mt-bench-easy", "mt-bench-med"), prompt=r.prompt,
                        A=r.chosen if a_first else r.rejected, B=r.rejected if a_first else r.chosen, gold="A" if a_first else "B"))
rng.shuffle(out)
for k, p in enumerate(out):
    p["tid"] = k; p["prompt_group"] = grp.setdefault(norm(p["prompt"]), len(grp))
with open("data/frozen/test_pool.jsonl", "w", encoding="utf8", newline="\n") as f:
    for p in out: f.write(json.dumps(p, sort_keys=True) + "\n")
h = hashlib.sha256(open("data/frozen/test_pool.jsonl", "rb").read()).hexdigest()
hd = hashlib.sha256(open("data/panel/pairs.jsonl", "rb").read()).hexdigest()
open("data/frozen/HASH.txt", "w").write(f"sha256(data/frozen/test_pool.jsonl) = {h}\nsha256(data/panel/pairs.jsonl, the dev set) = {hd}\nseed = {SEED}\nn_pool = {len(out)}\nfrozen with data/frozen/make_pool.py\n")
json.dump(dict(role="DEV", n=len(dev), rule="used for all tuning of wordings, thresholds, close-call definition; never test", pairs_jsonl_sha256=hd,
               items=[dict(pid=p["pid"], id=p["id"], subset=p["subset"]) for p in dev]), open("data/frozen/dev_manifest.json", "w"), indent=0)
open("data/frozen/README.md", "w").write("""# Frozen test pool

`test_pool.jsonl` (hash in HASH.txt) is TEST data. No wording, threshold, close-call definition, parser or analysis choice may be tuned on it.
Dev set = the 150 pairs in data/panel/pairs.jsonl (manifest: dev_manifest.json). Rebuild check: `sha256sum test_pool.jsonl` must equal HASH.txt.
Selection: RewardBench filtered split, same 12 subsets and same length filter (<= 3500 characters in total) as dev; excluded the 150 dev pairs, anything with the same prompt,
prompt 3-gram Jaccard >= 0.8 or full-text Jaccard >= 0.5 against any dev pair, ; repeated prompts inside the pool are kept (needed to reach 1000) and share a `prompt_group` id, so analyses must cluster on it; seeded; A/B position randomised once with the seed.
Allocation follows the dev stratum proportions, capped by availability, remainder redistributed (see audit).
""")
print("avail", avail); print("alloc", alloc, sum(alloc.values())); print("excluded", why); print(len(out), "gold A", sum(p["gold"] == "A" for p in out)); print(h)
