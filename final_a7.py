"""A7: trace bookkeeping. Plan reports/plans/FINAL_PART_A.md. No API calls."""
import json, collections, numpy as np
rng = np.random.default_rng(20261305)
mp = {str(r["tid"]): r["prompt_group"] for r in map(json.loads, open("data/frozen/mp_A.jsonl", encoding="utf8"))}
out = {}
cnt = {f: sum(1 for _ in open(f, encoding="utf8")) for f in ("data/trace/codes.jsonl", "data/trace/codes_x8095.jsonl", "data/trace/codes_ablation.jsonl")}
v2 = {c: [json.loads(l) for l in open(f"data/trace/v2/{c}_existing.jsonl", encoding="utf8")] for c in ("sonnet", "haiku")}
out["v1_files"] = cnt; out["v1_total"] = sum(cnt.values())
for c, rs in v2.items(): out[f"v2_{c}_rows"] = len(rs); out[f"v2_{c}_with_code"] = sum(1 for r in rs if r.get("code") in ("a", "b", "c")); out[f"v2_{c}_without_code"] = [r["key"] + "|" + r["set"] for r in rs if r.get("code") not in ("a", "b", "c")]
keys_s = {(r["set"], r["key"]) for r in v2["sonnet"]}; keys_h = {(r["set"], r["key"]) for r in v2["haiku"]}; out["same_answers_in_both_v2_files"] = keys_s == keys_h; out["distinct_keys_sonnet"] = len(keys_s)
# paired agreement count: both coders have a code
hs = {(r["set"], r["key"]): r for r in v2["haiku"]}; both = sum(1 for r in v2["sonnet"] if r["code"] in ("a", "b", "c") and hs[(r["set"], r["key"])].get("code") in ("a", "b", "c")); out["both_coded"] = both
# ablation table recomputed with v2 (validated, Sonnet primary) and v1 (first rubric, Haiku)
v1ab = [json.loads(l) for l in open("data/trace/codes_ablation.jsonl", encoding="utf8")]; v2ab = [r for r in v2["sonnet"] if r["set"] == "ablation"]
out["ablation_source_of_paper_columns"] = "RESULTS_EXT.md E1 (data/trace/codes_ablation.jsonl, Claude Haiku 5.5, first rubric): REAL (a) 0.05, R1 (a) 0.18; the validated v2 rubric (reports/TRACES_V2.md section 4) gives 0.00 for both"
def shares(rs, cond):
    x = [r for r in rs if r["cond"] == cond]; g = np.array([mp[str(r["tid"])] for r in x]); ug = np.unique(g); gi = {k: np.where(g == k)[0] for k in ug}
    def f(ix, kind):
        s = [x[i] for i in ix]; n = len(s)
        return {"a": sum(r["code"] == "a" for r in s) / n, "b": sum(r["code"] == "b" for r in s) / n, "c_noticed": sum(r["code"] == "c" and r["noticed"] == "yes" for r in s) / n, "c_not": sum(r["code"] == "c" and r["noticed"] != "yes" for r in s) / n,
                "notices": sum((r["code"] in ("a", "b")) or (r["code"] == "c" and r["noticed"] == "yes") for r in s) / n}[kind]
    o = {"n": len(x), "items": len(set(r["tid"] for r in x))}
    rs_ = np.random.default_rng(20261305); draws = [np.concatenate([gi[k] for k in rs_.choice(ug, len(ug))]) for _ in range(10000)]
    for kind in ("a", "b", "c_noticed", "c_not", "notices"):
        pe = f(np.arange(len(x)), kind); bs = [f(ix, kind) for ix in draws]; o[kind] = [pe, float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
    return o
out["ablation"] = {c: dict(v1=shares([dict(r, noticed=r["noticed"]) for r in v1ab], c), v2=shares(v2ab, c)) for c in ("R0", "REAL", "R1", "R2", "R3", "R4", "R5")}
json.dump(out, open("data/final/A7.json", "w"), indent=1, default=float)
print({k: v for k, v in out.items() if k != "ablation"})
for c, d in out["ablation"].items(): print(c, "v1 a", [round(x, 2) for x in d["v1"]["a"]], "v2 a", [round(x, 2) for x in d["v2"]["a"]], "v2 notices", [round(x, 2) for x in d["v2"]["notices"]])
