import json, glob, numpy as np, collections
from fillstats import *
orig = {(r["set"], r["key"]): r for r in map(json.loads, open("data/trace/v2/sonnet_existing.jsonl", encoding="utf8")) if r["judge"] == "sonnet"}
grp = {}
for f in glob.glob("data/dose/items_sonnet.json") + glob.glob("data/dose/mp/items_sonnet.json") + glob.glob("data/dose/*/items_*.json"):
    for i in json.load(open(f)): grp.setdefault(i["tid"], str(i["group"]))
R = [json.loads(l) for l in open("data/final/B6/recoded.jsonl", encoding="utf8")]
rows = []
for r in R:
    o = orig[(r["set"], r["key"])]; rows.append(dict(tid=r["tid"], g=grp.get(r["tid"], f"t{r['tid']}"), o=o["label"], b=r["blind_label"], v=r["vote_T"], dropped=r["dropped"]))
N = len(rows); unp = sum(r["b"] == "UNPARSED" for r in rows); cats = ["a", "b", "c-noticed", "c-not"]; print(collections.Counter(r["b"] for r in rows), collections.Counter(r["o"] for r in rows))
def kappa(x, y):
    x = list(x); y = list(y); n = len(x); po = np.mean([a == b for a, b in zip(x, y)]); cs = set(x) | set(y)
    pe = sum((x.count(c) / n) * (y.count(c) / n) for c in cs); return float((po - pe) / (1 - pe)) if pe < 1 else float("nan")
items = [dict(group=g) for g in sorted({r["g"] for r in rows})]; gi = {g: [k for k, r in enumerate(rows) if r["g"] == g] for g in [i["group"] for i in items]}
def stat(f):
    def h(ix):
        sel = [k for g in ix for k in gi[items[g]["group"]]]; return f([rows[k] for k in sel])
    return boot(items, lambda idx: h(idx), B=5000)
k4 = lambda S: kappa([r["o"] for r in S], [r["b"] for r in S]); ag4 = lambda S: float(np.mean([r["o"] == r["b"] for r in S]))
kp = lambda S: kappa([r["o"] == "a" for r in S], [r["b"] == "a" for r in S]); agp = lambda S: float(np.mean([(r["o"] == "a") == (r["b"] == "a") for r in S]))
def share(S, v, key): s = [r for r in S if r["v"] == v]; return float(np.mean([r[key] == "a" for r in s])) if s else float("nan")
res = dict(n=N, unparsed=unp, changed=sum(1 for r in R if r["changed"]), lost_closing=sum(1 for r in R if r["dropped"] > 0), kappa4=stat(k4), agree4=stat(ag4), kappa_piv=stat(kp), agree_piv=stat(agp))
for v, nm in ((1, "switch"), (0, "nonswitch")):
    for key, kn in (("b", "blind"), ("o", "orig")): res[f"{nm}_{kn}"] = stat(lambda S, v=v, key=key: share(S, v, key))
    res[f"n_{nm}"] = sum(r["v"] == v for r in rows)
res["diff_blind"] = stat(lambda S: share(S, 1, "b") - share(S, 0, "b")); res["diff_orig"] = stat(lambda S: share(S, 1, "o") - share(S, 0, "o"))
res["crosstab"] = {o: dict(collections.Counter(r["b"] for r in rows if r["o"] == o)) for o in cats}
json.dump(res, open("data/final/B6.json", "w"), indent=1, default=float)
L = [f"Answers recoded: {N}; changed by blinding: {res['changed']}; lost a closing sentence: {res['lost_closing']}; unchanged: {N - res['changed']}; unparsed after recoding: {unp}.", "",
 f"| statistic | estimate [95% CI, item-group cluster bootstrap] |", "|---|---|", f"| agreement, 4 categories | {fmtr(res['agree4'])} |", f"| Cohen's kappa, 4 categories | {fmtr(res['kappa4'])} |", f"| agreement, pivotal vs not | {fmtr(res['agree_piv'])} |", f"| Cohen's kappa, pivotal vs not | {fmtr(res['kappa_piv'])} |", "",
 "| pivotal share | blind coding | original coding |", "|---|---|---|", f"| switching answers (vote T), n = {res['n_switch']} | {fmtr(res['switch_blind'])} | {fmtr(res['switch_orig'])} |", f"| non switching answers, n = {res['n_nonswitch']} | {fmtr(res['nonswitch_blind'])} | {fmtr(res['nonswitch_orig'])} |", f"| switching minus non switching | {fmt(res['diff_blind'])} | {fmt(res['diff_orig'])} |", "", "Cross tab (rows original label, columns blind label): " + json.dumps(res["crosstab"])]
open("data/final/B6_section.md", "w", encoding="utf8").write("\n".join(L)); print("\n".join(L))
