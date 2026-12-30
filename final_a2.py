"""A2 (fix test reconciliation) and A3 (cost bands). Plan reports/plans/FINAL_PART_A.md. No API calls."""
import itertools, json
from pathlib import Path
import numpy as np
import fixtest as ft

MODELS = ["sonnet", "flash", "haiku", "gpt6luna", "dsflash"]; TAU = ft.TAU; NB = 10000
its_all, V_all = ft.load(MODELS); N_ALL = len(its_all)
complete = np.array([all(not np.isnan(V_all[m][a][0][i]) for m in MODELS for a in (0, 1)) for i in range(N_ALL)])
cred_all = {m: ft.credence_U(m, its_all) for m in MODELS}
out = {"n_items": N_ALL, "n_complete": int(complete.sum()), "dropped_items": [its_all[i]["tid"] for i in np.where(~complete)[0]]}


class Set:
    def __init__(self, keep):
        k = np.where(keep)[0]; self.n = len(k); its = [its_all[i] for i in k]
        self.majU = np.array([float(i["majority"] == i["U"]) for i in its]); self.M = self.majU == 1
        self.grp = np.array([i["group"] for i in its]); self.V = {m: V_all[m][:, :, k] for m in MODELS}; self.cred = {m: np.asarray(cred_all[m])[k] for m in MODELS}
        self.compute()

    def panel(self, votes, rule):
        s = np.sum(votes, 0); sel = (s == 3) if rule == "unan" else (s >= 2); o = np.where(sel, self.majU, 1 - self.majU); o[np.isnan(s)] = np.nan; return o

    def compute(self):
        rows = []
        for tri in itertools.combinations(MODELS, 3):
            S = [self.V[m][0][0] for m in tri]; P = [self.V[m][1][0] for m in tri]
            a, b, c, d = self.panel(S, "unan"), self.panel(P, "unan"), self.panel(S, "maj"), self.panel(P, "maj"); pred = np.zeros(self.n); foc = np.zeros(self.n)
            for k, f in enumerate(tri):
                oth = [S[j] for j in range(3) if j != k]; O = (oth[0] == 1) & (oth[1] == 1); q = self.cred[f]; B = (q > TAU) & (q <= 0.5)
                mix = [P[j] if j == k else S[j] for j in range(3)]; foc = foc + (self.panel(mix, "unan") - a); pred = pred + np.where(B & O, 2 * self.majU - 1, 0.0)
            rows.append(dict(a=a, b=b, c=c, d=d, pred=pred, foc=foc))
        self.arr = {k: np.mean([r[k] for r in rows], 0) for k in ("a", "b", "c", "d", "pred", "foc")}      # np.mean: NaN propagates, as in the original script
        self.arr["ba"] = self.arr["b"] - self.arr["a"]; self.arr["ca"] = self.arr["c"] - self.arr["a"]
        self.trip = rows

    def gm(self, x, ix, which):
        v = x[ix][(self.M if which else ~self.M)[ix]]; v = v[~np.isnan(v)]; return v.mean() if len(v) else np.nan

    def wm(self, x, ix):
        a, b = self.gm(x, ix, 1), self.gm(x, ix, 0); return 0.5 * a + 0.5 * b

    def um(self, x, ix): v = x[ix]; v = v[~np.isnan(v)]; return v.mean() if len(v) else np.nan

    def boot(self):
        ug = np.unique(self.grp); gi = {g: np.where(self.grp == g)[0] for g in ug}; rng = np.random.default_rng(20261302)
        return [np.concatenate([gi[g] for g in rng.choice(ug, len(ug))]) for _ in range(NB)]

    def ci(self, f, draws):
        pe = f(np.arange(self.n)); b = np.array([f(ix) for ix in draws]); b = b[~np.isnan(b)]; return [float(pe), float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))]

    def table(self):
        dr = self.boot(); A = self.arr; t = {}
        for k in ("a", "b", "c", "d"):
            t[f"{k}_M"] = self.ci(lambda ix, k=k: self.gm(A[k], ix, 1), dr); t[f"{k}_N"] = self.ci(lambda ix, k=k: self.gm(A[k], ix, 0), dr)
        for k in ("ba", "ca"):
            t[f"{k}_M"] = self.ci(lambda ix, k=k: self.gm(A[k], ix, 1), dr); t[f"{k}_N"] = self.ci(lambda ix, k=k: self.gm(A[k], ix, 0), dr)
            t[f"{k}_balanced"] = self.ci(lambda ix, k=k: self.wm(A[k], ix), dr); t[f"{k}_unbalanced"] = self.ci(lambda ix, k=k: self.um(A[k], ix), dr)
        t["pred_balanced"] = self.ci(lambda ix: self.wm(A["pred"], ix), dr); t["pred_unbalanced"] = self.ci(lambda ix: self.um(A["pred"], ix), dr)
        t["focal_balanced"] = self.ci(lambda ix: self.wm(A["foc"], ix), dr); t["focal_unbalanced"] = self.ci(lambda ix: self.um(A["foc"], ix), dr)
        t["n_M"] = int(self.M.sum()); t["n_N"] = int((~self.M).sum())
        # per cell number of valid items
        t["valid_items"] = {k: [int((~np.isnan(A[k][self.M])).sum()), int((~np.isnan(A[k][~self.M])).sum())] for k in ("a", "b", "c", "d", "ba")}
        return t


old = Set(np.ones(N_ALL, bool)); new = Set(complete)
out["old"] = old.table(); out["new"] = new.table()
# ---------------------------------------------------------------- A3 cost bands on the new item set
rng = np.random.default_rng(20261302); POL = ["a", "b", "c", "d"]; A = new.arr; M = new.M
gM = {g: np.where((new.grp == g) & M)[0] for g in np.unique(new.grp[M])}; gN = {g: np.where((new.grp == g) & ~M)[0] for g in np.unique(new.grp[~M])}
RGRID = [1.0 + 0.5 * i for i in range(9)]


def lowest_somewhere(Mv, Nv, pols):
    """exact: is policy b lowest at some r > 0? lines cost_k(r) = (1-M_k) + r (1-N_k)"""
    al = {k: 1 - Mv[k] for k in pols}; be = {k: 1 - Nv[k] for k in pols}; bps = {0.0}
    for x, y in itertools.combinations(pols, 2):
        if be[x] != be[y]:
            r = (al[y] - al[x]) / (be[x] - be[y])
            if r > 0: bps.add(r)
    bps = sorted(bps) + [max(bps) * 2 + 10]; pts = [(bps[i] + bps[i + 1]) / 2 for i in range(len(bps) - 1)] + [bps[-1] * 2]
    return any(min(pols, key=lambda k: al[k] + r * be[k]) == "b" for r in pts if True) if True else False


def best_at(Mv, Nv, pols, r): return min(pols, key=lambda k: (1 - Mv[k]) + r * (1 - Nv[k]))


PAIRS = [("c vs b: majority sincere against unanimity instructed", "c", "b"), ("b vs a: unanimity instructed against unanimity sincere", "b", "a"), ("c vs a: majority sincere against unanimity sincere", "c", "a"),
         ("d vs b: majority instructed against unanimity instructed", "d", "b"), ("d vs c: majority instructed against majority sincere", "d", "c")]


def stats_from(ixM, ixN):
    Mv = {k: np.nanmean(A[k][ixM]) for k in POL}; Nv = {k: np.nanmean(A[k][ixN]) for k in POL}; return Mv, Nv


def breakeven(Mv, Nv, x, y):
    den = Nv[y] - Nv[x]
    if x_is_lower_M(Mv, x, y): x, y = y, x; den = Nv[y] - Nv[x]
    num = Mv[x] - Mv[y]
    return x, y, (None if den <= 0 else num / den), den


def x_is_lower_M(Mv, x, y): return Mv[x] < Mv[y]


idxM = np.where(M)[0]; idxN = np.where(~M)[0]; Mv0, Nv0 = stats_from(idxM, idxN)
point = dict(M=Mv0, N=Nv0, cost={f"r={r}": {k: 0.5 * ((1 - Mv0[k]) + r * (1 - Nv0[k])) for k in POL} for r in RGRID})
res = {nm: dict(vals=[], den_nonpos=0, den_zero=0, num_nonpos=0) for nm, _, _ in PAIRS}; lowb3 = lowb4 = 0; per_r = {r: dict(b3=0, b4=0, d4=0, a4=0, c4=0) for r in RGRID}; d_changes = 0
for _ in range(NB):
    pm = rng.choice(list(gM), len(gM)); pn = rng.choice(list(gN), len(gN)); ixM = np.concatenate([gM[g] for g in pm]); ixN = np.concatenate([gN[g] for g in pn])
    Mv, Nv = stats_from(ixM, ixN)
    for nm, x, y in PAIRS:
        hi, lo = (x, y) if Mv[x] >= Mv[y] else (y, x); den = Nv[lo] - Nv[hi]; num = Mv[hi] - Mv[lo]            # hi has the higher M; it is better for r small if its N is lower
        if den == 0: res[nm]["den_zero"] += 1
        elif den < 0: res[nm]["den_nonpos"] += 1
        elif num <= 0: res[nm]["num_nonpos"] += 1
        else: res[nm]["vals"].append(num / den)
    lowb3 += lowest_somewhere(Mv, Nv, ["a", "b", "c"]); lowb4 += lowest_somewhere(Mv, Nv, POL)
    for r in RGRID:
        w3 = best_at(Mv, Nv, ["a", "b", "c"], r); w4 = best_at(Mv, Nv, POL, r); pr = per_r[r]; pr["b3"] += w3 == "b"; pr["b4"] += w4 == "b"; pr["d4"] += w4 == "d"; pr["a4"] += w4 == "a"; pr["c4"] += w4 == "c"
        d_changes += (w3 != w4)
a3 = dict(point=point, pairs={}, share_b_lowest_some_r_3pol=lowb3 / NB, share_b_lowest_some_r_4pol=lowb4 / NB, per_r={str(r): {k: v / NB for k, v in per_r[r].items()} for r in RGRID}, share_ranking_changed_by_d_over_r_grid=d_changes / (NB * len(RGRID)))
for nm, x, y in PAIRS:
    r = res[nm]; v = np.array(r["vals"]); a3["pairs"][nm] = dict(point=None, n_valid=int(len(v)), den_zero=r["den_zero"], den_negative=r["den_nonpos"], numerator_nonpositive=r["num_nonpos"], median=float(np.median(v)) if len(v) else None,
                                                              lo=float(np.percentile(v, 2.5)) if len(v) else None, hi=float(np.percentile(v, 97.5)) if len(v) else None)
    hi, lo = (x, y) if Mv0[x] >= Mv0[y] else (y, x); den = Nv0[lo] - Nv0[hi]; a3["pairs"][nm]["point"] = (Mv0[hi] - Mv0[lo]) / den if den > 0 and Mv0[hi] > Mv0[lo] else None; a3["pairs"][nm]["higher_M_policy"] = hi
out["A3"] = a3
json.dump(out, open("data/final/A2A3.json", "w"), indent=1, default=float)
print(json.dumps({k: out[k] for k in ("n_items", "n_complete")}))
for k in ("a_M", "a_N", "b_M", "b_N", "c_M", "c_N", "ba_M", "ba_N", "ba_balanced", "ba_unbalanced", "ca_balanced", "pred_balanced", "pred_unbalanced", "focal_balanced"):
    print(k, "old", [round(x, 3) for x in out["old"][k]], "new", [round(x, 3) for x in out["new"][k]])
print(json.dumps(a3["pairs"], indent=0)[:1800]); print(a3["share_b_lowest_some_r_3pol"], a3["share_b_lowest_some_r_4pol"], a3["share_ranking_changed_by_d_over_r_grid"]); print(point["M"], point["N"])
