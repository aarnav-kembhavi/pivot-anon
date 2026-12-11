"""MultiPref frozen pools (no API). Source: allenai/multipref (ODC-By), default config, parquet export, saved in data/frozen/mp_src/multipref.parquet (not committed; sha256 recorded in HASH_MP.txt).
Keep pairs with at least 2 non tie votes on overall_pref among the 4 annotators and prompt + both completions under 3500 characters. Per pair: votes nA, nB, ties, agreement = max(nA, nB) / (nA + nB), majority label (None for an exact split).
Deduplicate (same prompt and same unordered pair of completions), prompt_group = hash of the normalised prompt, A/B position randomised with a fixed seed (votes swap with it), split MP_A / MP_B by prompt_group, stratified by source (greedy balance, seed). Seed 20261216."""
import json, hashlib, random, collections, re
import pandas as pd

SEED = 20261216
SRC = "data/frozen/mp_src/multipref.parquet"
SC = {"A-is-clearly-better": "A", "A-is-slightly-better": "A", "B-is-slightly-better": "B", "B-is-clearly-better": "B"}


def norm(s): return re.sub(r"\s+", " ", s.strip().lower())


def main():
    m = pd.read_parquet(SRC)
    rng = random.Random(SEED)
    seen, rows = set(), []
    stats = collections.Counter()
    for _, r in m.iterrows():
        votes = [SC.get(a["overall_pref"]) for a in list(r["normal_worker_annotations"]) + list(r["expert_worker_annotations"])]
        nA, nB = votes.count("A"), votes.count("B"); ties = len(votes) - nA - nB
        stats["pairs"] += 1
        if nA + nB < 2: stats["lt2_non_tie"] += 1; continue
        if len(r["text"]) + len(r["completion_a"]) + len(r["completion_b"]) >= 3500: stats["too_long"] += 1; continue
        key = (norm(r["text"]), frozenset([norm(r["completion_a"]), norm(r["completion_b"])]))
        if key in seen: stats["duplicate"] += 1; continue
        seen.add(key)
        a, b = r["completion_a"], r["completion_b"]
        swap = rng.random() < 0.5
        if swap: a, b, nA, nB = b, a, nB, nA
        maj = "A" if nA > nB else "B" if nB > nA else None
        rows.append(dict(id=r["comparison_id"], prompt_id=r["prompt_id"], prompt=r["text"], A=a, B=b, model_A=r["model_b"] if swap else r["model_a"], model_B=r["model_a"] if swap else r["model_b"],
                         swapped=swap, votes_A=nA, votes_B=nB, ties=ties, n_non_tie=nA + nB, agreement=max(nA, nB) / (nA + nB), majority=maj, gold=maj,
                         subset=r["source"], category=r["category"], prompt_group=hashlib.md5(norm(r["text"]).encode()).hexdigest()[:12]))
    stats["kept"] = len(rows)
    print(dict(stats))
    grp = collections.defaultdict(list)
    for r in rows: grp[r["prompt_group"]].append(r)
    prim = {g: collections.Counter(r["subset"] for r in L).most_common(1)[0][0] for g, L in grp.items()}
    gl = list(grp.items()); rng.shuffle(gl); gl.sort(key=lambda kv: (prim[kv[0]], -len(kv[1])))
    A, B = [], []; cA, cB = collections.Counter(), collections.Counter()
    for g, L in gl:
        s = prim[g]
        if cA[s] < cB[s] or (cA[s] == cB[s] and rng.random() < .5): A += L; cA[s] += len(L)
        else: B += L; cB[s] += len(L)
    for name, L in (("mp_A", A), ("mp_B", B)):
        L.sort(key=lambda r: r["id"])
        for i, r in enumerate(L): r["tid"] = i
        with open(f"data/frozen/{name}.jsonl", "w", encoding="utf8") as f:
            for r in L: f.write(json.dumps(r) + "\n")
    h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
    sizes = {n: len(L) for n, L in (("MP_A", A), ("MP_B", B))}
    txt = (f"sha256(data/frozen/mp_A.jsonl) = {h('data/frozen/mp_A.jsonl')}\nsha256(data/frozen/mp_B.jsonl) = {h('data/frozen/mp_B.jsonl')}\nsha256(source data/frozen/mp_src/multipref.parquet) = {h(SRC)}\n"
           f"seed = {SEED}\nsizes {sizes}; groups crossing: {len({r['prompt_group'] for r in A} & {r['prompt_group'] for r in B})}\nsplit by prompt_group, stratified by source\nMP_B IS SEALED: no run may read it until the owner says so.\n")
    open("data/frozen/HASH_MP.txt", "w").write(txt); print(txt)
    for n, L in (("MP_A", A), ("MP_B", B)):
        print(n, len(L), "sources", dict(collections.Counter(r["subset"] for r in L)), "majority none", sum(r["majority"] is None for r in L),
              "agreement", dict(collections.Counter(round(r["agreement"], 2) for r in L)), "median chars", sorted(len(r["prompt"]) + len(r["A"]) + len(r["B"]) for r in L)[len(L) // 2])


if __name__ == "__main__":
    main()
