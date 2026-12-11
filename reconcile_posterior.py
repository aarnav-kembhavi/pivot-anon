"""Reconcile the theory check posteriors (R15) with the fix test posteriors (no API). Writes data/fixtest/RECONCILE.md. Usage: python reconcile_posterior.py"""
import itertools, json, collections
from pathlib import Path
import numpy as np
import fixtest as ft
from theory_check import sincere_verdict

MODELS = ["sonnet", "flash", "haiku", "gpt6luna", "dsflash"]; CLAUDE = {"sonnet", "haiku"}; TAU = ft.TAU
its, V = ft.load(MODELS); n = len(its); tids = [i["tid"] for i in its]; U = np.array([i["U"] for i in its]); gold = np.array([i["majority"] for i in its])
scr = {m: {str(r["tid"]): r for r in map(json.loads, open(f"data/tiers/mp/{m}.jsonl", encoding="utf8")) if r["c"] is not None and r["verdicts"]} for m in MODELS}
c = {m: np.array([scr[m][str(t)]["c"] if str(t) in scr[m] else np.nan for t in tids]) for m in MODELS}
sv = {m: np.array([sincere_verdict(scr[m][str(t)]) if str(t) in scr[m] else "" for t in tids]) for m in MODELS}
def post(mask, Tb):
    k = int(mask.sum()); return k, (float(Tb[mask].mean()) if k else float("nan")), len(set(np.where(mask)[0]))
rows = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0.0, set()]))
def add(key, focal, pair, mask, Tb, idx_offset=0):
    for i in np.where(mask)[0]:
        r = rows[key][focal]; r[0] += 1; r[1] += float(Tb[i]); r[2].add(int(i))
fam = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0.0]))
for f in MODELS:
    for j1, j2 in itertools.combinations([m for m in MODELS if m != f], 2):
        famk = "both Claude co-judges" if {j1, j2} <= CLAUDE else "other co-judge pair"
        # (A) theory check definition: T = the focal's disfavoured side, O = both co-judges' screening verdicts are T
        for T in ("A", "B"):
            q = c[f] if T == "A" else 1 - c[f]; Tb = gold == T; B = (q > TAU) & (q <= 0.5); O = (sv[j1] == T) & (sv[j2] == T); m_ = B & O & ~np.isnan(q)
            add("A: theory definition (T = focal's disfavoured response, O = screening verdicts, all 150 items, both orientations)", f, (j1, j2), m_, Tb)
            for i in np.where(m_)[0]: fam["A"][famk][0] += 1; fam["A"][famk][1] += float(Tb[i])
        # (C) hybrid: U fixed at random, band on U, O = screening verdicts for U
        q = np.where(U == "A", c[f], 1 - c[f]); Tb = gold == U; B = (q > TAU) & (q <= 0.5); O = (sv[j1] == U) & (sv[j2] == U); m_ = B & O & ~np.isnan(q)
        add("C: fixed random U, band on U, O = screening verdicts", f, (j1, j2), m_, Tb)
        # (B) fix test definition: O = REAL arm S sample 0 votes for U of both co-judges
        O = (V[j1][0][0] == 1) & (V[j2][0][0] == 1); m_ = B & O & ~np.isnan(q)
        add("B: fix test definition (fixed random U, band on U, O = REAL arm S sample 0 votes for U)", f, (j1, j2), m_, Tb)
        for i in np.where(m_)[0]: fam["B"][famk][0] += 1; fam["B"][famk][1] += float(Tb[i])
L = ["# Reconciling the pivotal posteriors (no API)", "", "Posterior = P(the response under unanimity is the human majority | focal credence in band 1/17 < q <= 0.5, both co-judges vote for it). Counts pool each focal model over its 6 co-judge pairs (items repeat across pairs); distinct items in brackets.", "",
     "| definition | " + " | ".join(MODELS) + " |", "|---|" + "---|" * len(MODELS)]
for key, d in rows.items():
    L.append(f"| {key} | " + " | ".join((f"{d[m][1] / d[m][0]:.2f} ({d[m][0]}; {len(d[m][2])} items)" if d[m][0] else "n/a") for m in MODELS) + " |")
L += ["", "By co-judge pair family (all focals pooled):", "", "| definition | co-judge pair | counts | posterior |", "|---|---|---|---|"]
for k, nm in (("A", "A theory definition"), ("B", "B fix test definition")):
    for fk in ("both Claude co-judges", "other co-judge pair"):
        v = fam[k][fk]; L.append(f"| {nm} | {fk} | {v[0]} | {v[1] / v[0]:.2f} |" if v[0] else f"| {nm} | {fk} | 0 | n/a |")
# co-judge vote source
agree = []; pu_scr = []; pu_real = []
for m in MODELS:
    ok = (sv[m] != "") & ~np.isnan(V[m][0][0]); agree.append(np.mean(((sv[m] == U).astype(float))[ok] == V[m][0][0][ok])); pu_scr.append(np.mean((sv[m] == U)[ok])); pu_real.append(np.nanmean(V[m][0][0]))
L += ["", "Co-judge votes for U, screening verdict (plain prompt, no rule) versus REAL arm S sample 0 vote (rule note, MTB system prompt):", "", "| model | share voting U, screening | share voting U, REAL S | agreement item by item |", "|---|---|---|---|"]
for m, a, b, g in zip(MODELS, pu_scr, pu_real, agree): L.append(f"| {m} | {a:.2f} | {b:.2f} | {g:.2f} |")
Path("data/fixtest/RECONCILE.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))
