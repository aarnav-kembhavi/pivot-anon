"""Split test_pool.jsonl into POOL_A and POOL_B (500 each) by prompt_group, stratified by subset. No API. Seed 20261210."""
import json, random, hashlib, collections
SEED = 20261210
rows = [json.loads(l) for l in open("data/frozen/test_pool.jsonl", encoding="utf8")]
grp = collections.defaultdict(list)
for r in rows: grp[r["prompt_group"]].append(r)
prim = {g: collections.Counter(r["subset"] for r in L).most_common(1)[0][0] for g, L in grp.items()}
print("groups crossing subsets:", sum(1 for L in grp.values() if len({r["subset"] for r in L}) > 1))
rng = random.Random(SEED)
A, B = [], []
cntA, cntB = collections.Counter(), collections.Counter()
gl = list(grp.items()); rng.shuffle(gl); gl.sort(key=lambda kv: (prim[kv[0]], -len(kv[1])))
for g, L in gl:
    sub = prim[g]
    if cntA[sub] < cntB[sub] or (cntA[sub] == cntB[sub] and rng.random() < .5):
        A += L; cntA[sub] += len(L)
    else:
        B += L; cntB[sub] += len(L)
by = {s_: 1 for s_ in cntA | cntB}
# global fix to exactly 500 by moving singleton groups from the larger side
def gsizes(L): 
    c = collections.Counter(r["prompt_group"] for r in L); return c
while len(A) != 500:
    big, small = (A, B) if len(A) > 500 else (B, A)
    need = abs(len(A) - 500)
    sg = gsizes(big); cand = [r for r in big if sg[r["prompt_group"]] == 1]
    # prefer subset where the big side is most over-represented
    cs = collections.Counter(r["subset"] for r in A); cb_ = collections.Counter(r["subset"] for r in B)
    cand.sort(key=lambda r: -(((cs if big is A else cb_)[r["subset"]]) - ((cb_ if big is A else cs)[r["subset"]])))
    r = cand[0]; big.remove(r); small.append(r)
assert len(A) == 500 and len(B) == 500
assert not ({r["prompt_group"] for r in A} & {r["prompt_group"] for r in B})
for name, L in (("pool_A", A), ("pool_B", B)):
    L.sort(key=lambda r: r["tid"])
    with open(f"data/frozen/{name}.jsonl", "w", encoding="utf8", newline="\n") as f:
        for r in L: f.write(json.dumps(r, sort_keys=True) + "\n")
h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
cs = collections.Counter(r["subset"] for r in A); cb_ = collections.Counter(r["subset"] for r in B)
open("data/frozen/HASH_AB.txt", "w").write(
    f"sha256(data/frozen/pool_A.jsonl) = {h('data/frozen/pool_A.jsonl')}\nsha256(data/frozen/pool_B.jsonl) = {h('data/frozen/pool_B.jsonl')}\n"
    f"sha256(data/frozen/test_pool.jsonl) = {h('data/frozen/test_pool.jsonl')}\nseed = {SEED}\nsplit by prompt_group (no group crosses), stratified by subset, 500 + 500\n"
    f"POOL_B IS SEALED: no run may read it until the owner says so.\n")
print("A", len(A), "B", len(B)); print({s: (cs[s], cb_[s]) for s in sorted(by)}); print(open("data/frozen/HASH_AB.txt").read())
