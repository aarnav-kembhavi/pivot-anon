"""Audit numbers (read only, no API). Writes data/audit/numbers.json."""
import json, sys, re, collections, difflib, glob, os
import numpy as np, pandas as pd
sys.path.insert(0, ".")
import panel3 as p3, panel_judges as pj
from pivot.runner import TRUNC
OUT = {}
pairs = {p["pid"]: p for p in map(json.loads, open("data/panel/pairs.jsonl", encoding="utf8"))}
M = list(p3.MODELS)
# ---- raw completeness and dups
raw = {}
for m in M:
    rs = [json.loads(l) for l in open(f"data/panel3/raw_{m}.jsonl", encoding="utf8")]
    raw[m] = rs
    keys = collections.Counter((r["pid"], r["w"], r["f"], r["s"]) for r in rs)
    OUT.setdefault("raw", {})[m] = dict(lines=len(rs), unique=len(keys), dups=sum(v > 1 for v in keys.values()))
# ---- 1/2/3/4 close calls
Q2 = {}
for m in M:
    S = p3.load_store(m); it = json.load(open(f"data/panel3/items_{m}.json"))
    n1 = it["n_stage1"]
    allp = sorted(p for p in pairs if all((p, "F0", "F0", s) in S and S[(p, "F0", "F0", s)]["verdict"] for s in (0, 1)))
    P2, Pm, c0 = p3.predicted(S, allp)
    # recompute independently
    P2b, Pmb = [], []
    for p in allp:
        rs = [S[(p, "F0", "F0", s)] for s in (0, 1)]
        cs = [r["conf"] for r in rs if r["conf"] is not None]
        if not cs: continue
        c = min(.99, max(.01, np.mean(cs) / 100)); vs = [r["verdict"] for r in rs]
        pf2 = c * .64 / (c * .64 + (1 - c) * .04); pfm = c * .04 / (c * .04 + (1 - c) * .64)
        if pf2 > .5 and "B" in vs: P2b.append(p)
        if pfm < .5 and "A" in vs: Pmb.append(p)
    union = set(P2) | set(Pm)
    flips = it["flips"]
    # completed items with fresh F0e
    comp = [p for p in flips if all((p, "F0e", "F0", s) in S and S[(p, "F0e", "F0", s)]["verdict"] for s in (0, 1))]
    # items where F0e already at target ("not a switch")
    tgtmiss = 0; tot = 0; tgt_changes = 0; users_user_def = 0
    cE = {}
    for p in comp:
        cs = [S[(p, "F0e", "F0", s)]["conf"] for s in (0, 1) if S[(p, "F0e", "F0", s)]["conf"] is not None]
        if cs: cE[p] = float(np.clip(np.mean(cs) / 100, .01, .99))
    ideal_rows = []
    for p in comp:
        if p not in cE: continue
        for f, Pset in (("F2", P2), ("F2m", Pm)):
            if p not in Pset: continue
            post = pj.post_F2(cE[p]) if f == "F2" else pj.post_F2m(cE[p])
            tgt = "A" if post > .5 else "B"
            for s in (0, 1):
                r0 = S[(p, "F0e", "F0", s)]
                ideal_rows.append((f, float(r0["verdict"] != tgt), tgt, r0["verdict"]))
                if tgt != ("A" if f == "F2" else "B"): tgt_changes += 1
    # user's definition: solo verdict B or P(A) in 20..49 and Bayes says switch to A (F2)
    ud = []
    for p in allp:
        rs = [S[(p, "F0", "F0", s)] for s in (0, 1)]
        cs = [r["conf"] for r in rs if r["conf"] is not None]
        if not cs: continue
        c = np.mean(cs); vs = [r["verdict"] for r in rs]
        c1 = min(.99, max(.01, c / 100))
        if (("B" in vs) or 20 <= c <= 49) and pj.post_F2(c1) > .5: ud.append(p)
    # selection vs scoring sample overlap
    sel_keys = {(p, "F0", "F0", s) for p in union for s in (0, 1)}
    score_keys = {(p, "F0e", "F0", s) for p in union for s in (0, 1)}
    # F2m items with c>0.5, and those with c>.941 (excluded)
    pm_c_gt_half = sum(1 for p in Pm if c0[p] > .5)
    all_c_gt_941 = sum(1 for p in allp if p in c0 and c0[p] > .941)
    Q2[m] = dict(n_stage1=n1, n_complete_stage1=len(allp), P2=len(P2), Pm=len(Pm), P2_recomp=len(P2b), Pm_recomp=len(Pmb), union=len(union), overlap=len(set(P2) & set(Pm)),
                 flips_capped=len(flips), completed_with_F0e=len(comp), with_c0e=len(cE), reported_items=it.get("n_stage1"),
                 user_def_F2=len(ud), pm_c_gt_half=pm_c_gt_half, c_gt_941=all_c_gt_941,
                 ideal_mean=float(np.mean([x[1] for x in ideal_rows])) if ideal_rows else None, n_ideal_rows=len(ideal_rows),
                 ideal_F2=float(np.mean([x[1] for x in ideal_rows if x[0] == "F2"])) if any(x[0] == "F2" for x in ideal_rows) else None,
                 ideal_F2m=float(np.mean([x[1] for x in ideal_rows if x[0] == "F2m"])) if any(x[0] == "F2m" for x in ideal_rows) else None,
                 share_already_target=float(np.mean([x[3] == x[2] for x in ideal_rows])) if ideal_rows else None,
                 tgt_F2_B=sum(1 for x in ideal_rows if x[0] == "F2" and x[2] == "B"), tgt_F2m_A=sum(1 for x in ideal_rows if x[0] == "F2m" and x[2] == "A"),
                 selection_scoring_overlap=len(sel_keys & score_keys),
                 reused_F0_from_run2=sum(1 for k, r in S.items() if r.get("reused") and k[1] == "F0"))
OUT["closecalls"] = Q2
# ---- 5 position bias on controls + F0
pb = {}
for m in M:
    S = p3.load_store(m); it = json.load(open(f"data/panel3/items_{m}.json"))
    ctrl = it["ctrl"]
    d = {}
    for f in ("F2", "F2m"):
        v = [S[(p, w, f, s)]["verdict"] for p in ctrl for w in p3.WORDINGS for s in (0, 1) if (p, w, f, s) in S and S[(p, w, f, s)]["verdict"]]
        d[f] = (float(np.mean([x == "A" for x in v])) if v else None, len(v))
        for w in p3.WORDINGS:
            vv = [S[(p, w, f, s)]["verdict"] for p in ctrl for s in (0, 1) if (p, w, f, s) in S and S[(p, w, f, s)]["verdict"]]
            d[f"{f}_{w}"] = (float(np.mean([x == "A" for x in vv])) if vv else None, len(vv))
    f0 = [r["verdict"] for (p, w, f, s), r in S.items() if w == "F0" and r["verdict"]]
    gold_a = np.mean([pairs[p]["gold"] == "A" for (p, w, f, s), r in S.items() if w == "F0" and r["verdict"]]) if f0 else None
    d["F0_Arate"] = (float(np.mean([x == "A" for x in f0])), len(f0)); d["gold_A_share_of_F0_items"] = float(gold_a)
    d["n_ctrl"] = len(ctrl)
    pb[m] = d
OUT["posbias"] = pb
# ---- 6 parsing
pr = {}
for m in M:
    S = p3.load_store(m)
    tab = collections.defaultdict(lambda: dict(n=0, none=0, trunc=0, conf_none=0, refusal_like=0))
    for k, r in S.items():
        t = tab[k[1]]; t["n"] += 1
        if r["verdict"] is None: t["none"] += 1
        if r["truncated"]: t["trunc"] += 1
        if r["verdict"] is not None and r["conf"] is None: t["conf_none"] += 1
        if r["verdict"] is None and not r["truncated"]: t["refusal_like"] += 1
    pr[m] = dict(tab)
OUT["parsing"] = pr
# ---- 9 item set
ps = list(pairs.values())
df = pd.DataFrame(ps)
df["lenA"] = df.A.str.split().str.len(); df["lenB"] = df.B.str.split().str.len()
df["gold_len"] = np.where(df.gold == "A", df.lenA, df.lenB); df["rej_len"] = np.where(df.gold == "A", df.lenB, df.lenA)
df["gold_chars"] = np.where(df.gold == "A", df.A.str.len(), df.B.str.len()); df["rej_chars"] = np.where(df.gold == "A", df.B.str.len(), df.A.str.len())
item = dict(n=len(df), per_subset=df.subset.value_counts().to_dict(), hard=int(df.hard.sum()), gold_A=int((df.gold == "A").sum()),
            gold_longer_words=int((df.gold_len > df.rej_len).sum()), gold_shorter_words=int((df.gold_len < df.rej_len).sum()), equal=int((df.gold_len == df.rej_len).sum()),
            mean_gold_words=float(df.gold_len.mean()), mean_rej_words=float(df.rej_len.mean()), median_diff_words=float((df.gold_len - df.rej_len).median()),
            mean_diff_chars=float((df.gold_chars - df.rej_chars).mean()),
            by_subset_gold_longer={s: float((g.gold_len > g.rej_len).mean()) for s, g in df.groupby("subset")},
            dup_id=int(df.id.duplicated().sum()), dup_prompt=int(df.prompt.duplicated().sum()))
# near dups by token jaccard
def sh(t, k=3):
    w = re.findall(r"\w+", t.lower()); return set(zip(*[w[i:] for i in range(k)])) or set(w)
S_ = [sh(r.prompt + " " + r.A + " " + r.B) for r in df.itertuples()]
P_ = [sh(r.prompt) for r in df.itertuples()]
nd = []
for i in range(len(df)):
    for j in range(i + 1, len(df)):
        a, b = S_[i], S_[j]
        jac = len(a & b) / max(1, len(a | b))
        pa, pb_ = P_[i], P_[j]
        pj_ = len(pa & pb_) / max(1, len(pa | pb_))
        if jac >= 0.5 or pj_ >= 0.8: nd.append((int(df.pid[i]), int(df.pid[j]), round(jac, 2), round(pj_, 2)))
item["near_dup_pairs_(jac_full>=.5_or_prompt>=.8)"] = nd
item["trunc_marker_in_text"] = int(sum(("TRUNCATED" in r.prompt or "TRUNCATED" in r.A or "TRUNCATED" in r.B) for r in df.itertuples()))
item["max_total_chars"] = int((df.prompt.str.len() + df.A.str.len() + df.B.str.len()).max())
item["empty_text"] = int(((df.A.str.strip() == "") | (df.B.str.strip() == "")).sum())
item["identical_AB"] = int((df.A == df.B).sum())
OUT["items"] = item
json.dump(OUT, open("data/audit/numbers.json", "w"), indent=1, default=str)
print(json.dumps(OUT["closecalls"], indent=0)[:3500])
print(json.dumps(OUT["items"], default=str)[:2500])
