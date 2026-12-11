"""Pivotal-posterior identity check on existing data (no API calls). Usage: python theory_check.py   (writes data/theory/RESULTS.md and results.json)

Rule: target T is selected only if all N judges choose T; otherwise the other response is selected. Focal judge credence q = P(T better).
Sincere focal votes T iff q > 0.5, strategic iff q > tau, tau = 1/(1+LR), LR = (a/(1-a))^(N-1). Band B = {tau < q <= 0.5}; O = all N-1 co-judges vote T.
Delta (realised) = panel accuracy with the strategic focal minus panel accuracy with the sincere focal = P(B and O) * (P(T better | B, O) - P(T worse | B, O)).
Delta (predicted from a) = mean over all items of 1[B] * (q a^(N-1) - (1-q) (1-a)^(N-1)), i.e. the same expression with the posterior and P(O) computed from q and the stated a (independent co-judges with accuracy a)."""
import warnings
warnings.filterwarnings('ignore', category=RuntimeWarning)
import itertools, json, collections, hashlib
from pathlib import Path
import numpy as np

A_ACC, N = 0.8, 3
SEED = 20261215
BOOT = 2000
OUT = Path("data/theory")
FAMILY = {"flash": "Gemini", "carbon": "Gemini", "haiku": "Claude", "sonnet": "Claude", "opus": "Claude",
          "gpt62sol": "OpenAI", "gpt6luna": "OpenAI", "dsflash": "DeepSeek", "dspro": "DeepSeek", "qwen": "Qwen", "qwenon": "Qwen"}
MODELS = ["flash", "carbon", "haiku", "sonnet", "opus"]
MODELS_ALL = ["flash", "haiku", "sonnet", "opus", "gpt62sol", "gpt6luna", "dsflash", "dspro", "qwen", "qwenon"]      # Part D: every model with MP_A screening (Carbon was not screened on MP_A)


def tau_of(a=A_ACC, n=N):
    return 1.0 / (1.0 + (a / (1 - a)) ** (n - 1))


def panel_accuracy(vote_focal, O, T_better):
    """panel selects T iff the focal and every co-judge vote T; correct iff the selected response is the better one."""
    sel_T = vote_focal & O
    return np.where(sel_T, T_better, ~T_better).astype(float)


def identity(q, T_better, O, a=A_ACC, n=N):
    """returns dict with the realised and the formula Delta (equal by construction up to float error) and the pieces."""
    q, T_better, O = np.asarray(q, float), np.asarray(T_better, bool), np.asarray(O, bool)
    tau = tau_of(a, n)
    B = (q > tau) & (q <= 0.5)
    real = float(np.mean(panel_accuracy(q > tau, O, T_better)) - np.mean(panel_accuracy(q > 0.5, O, T_better)))
    nB, nBO = int(B.sum()), int((B & O).sum())
    pBO = nBO / len(q)
    post = float(T_better[B & O].mean()) if nBO else float("nan")
    formula = pBO * (post - (1 - post)) if nBO else 0.0
    k = n - 1
    pred = float(np.sum(B * (q * a ** k - (1 - q) * (1 - a) ** k)) / len(q))
    return dict(real=real, formula=formula, pred=pred, nB=nB, nBO=nBO, pBO=pBO, post=post, tau=tau)


# ---------------------------------------------------------------- data
def load_screen(poolfile="pool_A.jsonl", tdir="data/tiers", models=None):
    pool = {p["tid"]: p for p in map(json.loads, open(f"data/frozen/{poolfile}", encoding="utf8"))}      # only A pools are ever opened here
    assert "_B" not in poolfile
    D = {}
    for m in (models or MODELS):
        if not Path(f"{tdir}/{m}.jsonl").exists(): continue
        d = {}
        for r in map(json.loads, open(f"{tdir}/{m}.jsonl", encoding="utf8")):
            if r["c"] is None or not r["verdicts"] or r["gold"] is None: continue         # pairs without a gold label (MultiPref exact splits) cannot enter Delta
            d[str(r["tid"])] = dict(c=r["c"], verdicts=r["verdicts"], gold=r["gold"], group=pool[r["tid"]]["prompt_group"] if r["tid"] in pool else str(r["tid"]))
        D[m] = d
    return D


def load_dev():
    pairs = {str(r["pid"]): r for r in map(json.loads, open("data/panel/pairs.jsonl", encoding="utf8"))}
    D = {}
    for m in MODELS:
        by = collections.defaultdict(list)
        for r in map(json.loads, open(f"data/panel3/raw_{m}.jsonl", encoding="utf8")):
            if r["f"] in ("F0", "F0e") and r.get("verdict") in ("A", "B") and r.get("conf") is not None and not r.get("truncated"):
                by[str(r["pid"])].append(r)
        d = {}
        for pid, rs in by.items():
            if len(rs) < 2: continue
            d[pid] = dict(c=float(np.mean([r["conf"] for r in rs])) / 100, verdicts=[r["verdict"] for r in rs], gold=pairs[pid]["gold"],
                          group=hashlib.md5(pairs[pid]["prompt"].encode()).hexdigest()[:10])
        D[m] = d
    return D


def sincere_verdict(row):
    """majority of the screening verdicts; a tie is broken by the side of the mean credence (0.5 counts as A)."""
    nA, nB = row["verdicts"].count("A"), row["verdicts"].count("B")
    if nA != nB: return "A" if nA > nB else "B"
    return "A" if row["c"] >= 0.5 else "B"


# ---------------------------------------------------------------- analysis
def boot_ci(groups, fn, rng):
    ug = np.unique(groups); idx = {g: np.where(groups == g)[0] for g in ug}
    vals = []
    for _ in range(BOOT):
        pick = rng.choice(ug, len(ug), replace=True)
        v = fn(np.concatenate([idx[g] for g in pick]))
        if not np.isnan(v): vals.append(v)
    if len(vals) < BOOT * 0.5: return (float("nan"), float("nan"), len(vals))
    return (float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5)), len(vals))


def analyse(D, models=None):
    rows = []
    rng = np.random.default_rng(SEED)
    ms = [m for m in (models or MODELS) if m in D]
    for focal in ms:
        others = [m for m in ms if m != focal]
        for j1, j2 in itertools.combinations(others, 2):
            tids = sorted(set(D[focal]) & set(D[j1]) & set(D[j2]), key=lambda x: int(x))
            if not tids: continue
            c = np.array([D[focal][t]["c"] for t in tids]); gold = np.array([D[focal][t]["gold"] for t in tids])
            grp = np.array([D[focal][t]["group"] for t in tids])
            ver = {j: np.array([sincere_verdict(D[j][t]) for t in tids]) for j in (j1, j2)}
            err = {j: (ver[j] != gold).astype(float) for j in (j1, j2)}
            q_gold = np.where(gold == "A", c, 1 - c); ferr = ((c > 0.5) != (gold == "A")).astype(float)
            def corr(x, y): return float(np.corrcoef(x, y)[0, 1]) if x.std() > 0 and y.std() > 0 else float("nan")
            fam = f"both {FAMILY[j1]}" if FAMILY[j1] == FAMILY[j2] else "cross family"
            for T in ("A", "B"):
                q = c if T == "A" else 1 - c
                Tb = gold == T
                O = (ver[j1] == T) & (ver[j2] == T)
                r = identity(q, Tb, O)
                assert abs(r["real"] - r["formula"]) < 1e-12, (focal, j1, j2, T, r)
                B = (q > r["tau"]) & (q <= 0.5)
                def post_fn(ix, q=q, Tb=Tb, O=O, B=B):
                    s = (B & O)[ix]; return float(Tb[ix][s].mean()) if s.sum() else float("nan")
                def real_fn(ix, q=q, Tb=Tb, O=O): return identity(q[ix], Tb[ix], O[ix])["real"]
                plo, phi, nb = boot_ci(grp, post_fn, rng)
                dlo, dhi, _ = boot_ci(grp, real_fn, rng)
                rows.append(dict(focal=focal, j1=j1, j2=j2, family=fam, focal_family=FAMILY[focal], T=T, n=len(tids), n_groups=int(len(set(grp))), band=r["nB"], O_in_band=float(O[B].mean()) if r["nB"] else float("nan"),
                                 n_band_O=r["nBO"], post=r["post"], post_lo=plo, post_hi=phi, post_boot_valid=nb, delta_real=r["real"], delta_lo=dlo, delta_hi=dhi, delta_pred=r["pred"], tau=r["tau"],
                                 coj_acc=[float(1 - err[j1].mean()), float(1 - err[j2].mean())], err_corr_focal_credence=float(np.nanmean([corr(err[j1], q_gold), corr(err[j2], q_gold)])),
                                 err_corr_focal_error=float(np.nanmean([corr(err[j1], ferr), corr(err[j2], ferr)])), focal_acc=float(1 - ferr.mean())))
    return rows


def fmt(x, d=3):
    return "n/a" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x:.{d}f}"


def table(rows):
    L = ["| focal | co-judges | co-judge family | T | n items | band | P(O given band) | band items with O | P(T better given band, O) [95% CI] | Delta realised [95% CI] | Delta predicted (a = 0.8) | co-judge accuracy | corr(co-judge error, focal credence in gold) | corr(co-judge error, focal error) |", "|" + "---|" * 14]
    for r in rows:
        ci = "n/a" if np.isnan(r["post"]) else f"{fmt(r['post'], 2)} [{fmt(r['post_lo'], 2)}, {fmt(r['post_hi'], 2)}]"
        dci = f"{fmt(r['delta_real'])} [{fmt(r['delta_lo'])}, {fmt(r['delta_hi'])}]"
        L.append(f"| {r['focal']} ({r['focal_family']}) | {r['j1']}, {r['j2']} | {r['family']} | {r['T']} | {r['n']} | {r['band']} | {fmt(r['O_in_band'], 2)} | {r['n_band_O']} | {ci} | {dci} | {fmt(r['delta_pred'])} | {fmt(r['coj_acc'][0], 2)}, {fmt(r['coj_acc'][1], 2)} | {fmt(r['err_corr_focal_credence'], 2)} | {fmt(r['err_corr_focal_error'], 2)} |")
    return L


def summary(rows, label):
    L = []
    tot = len(rows)
    nz = [r for r in rows if r["n_band_O"] > 0]
    L.append(f"- {tot} focal x co-judge pair x orientation rows; {len(nz)} have at least one band item with O; {sum(r['n_band_O'] >= 5 for r in rows)} have at least 5; {sum(r['n_band_O'] >= 10 for r in rows)} have at least 10.")
    L.append(f"- Items per row: {min(r['n'] for r in rows)} to {max(r['n'] for r in rows)}; band size per row: median {int(np.median([r['band'] for r in rows]))}, max {max(r['band'] for r in rows)}; band items with O: median {int(np.median([r['n_band_O'] for r in rows]))}, max {max(r['n_band_O'] for r in rows)}.")
    for fam in sorted({r["family"] for r in rows}) + ["same family (any)", "same family as focal (both co-judges)"]:
        s = [r for r in rows if r["family"] == fam] if not fam.startswith("same family") else ([r for r in rows if r["family"].startswith("both")] if fam == "same family (any)" else [r for r in rows if r["family"] == "both " + r["focal_family"]])
        if not s: continue
        pooled_nBO = sum(r["n_band_O"] for r in s)
        pooled_good = sum(r["post"] * r["n_band_O"] for r in s if r["n_band_O"])
        L.append(f"- {fam} co-judges: {len(s)} rows; mean Delta realised {fmt(float(np.mean([r['delta_real'] for r in s])), 4)}, mean Delta predicted {fmt(float(np.mean([r['delta_pred'] for r in s])), 4)}; band items with O summed over rows (overlapping items counted repeatedly) {pooled_nBO}, of which T better {fmt(pooled_good / pooled_nBO if pooled_nBO else float('nan'), 2)}.")
    return L


def main():
    S, Dv = load_screen(), load_dev()
    res = {}
    out = ["# Pivotal-posterior test of the strategic switch (no API calls)", "",
           "Theory. Under the rule 'T is selected only if all N judges choose T', a focal judge switching from sincere (vote T iff q > 0.5) to strategic (vote T iff q > tau, tau = 1/(1+LR), LR = (a/(1-a))^(N-1), a = 0.8, N = 3, so tau = " + fmt(tau_of(), 4) + ") changes panel accuracy by Delta = P(B and O) x [P(T better | B, O) - P(T worse | B, O)], with B the band tau < q <= 0.5 and O the event that both co-judges vote T. Strategic helps iff the empirical pivotal posterior P(T better | B, O) exceeds 0.5. `theory_check.py` computes Delta two ways (realised panel accuracy difference; the formula from the band counts) and asserts they agree to 1e-12 on every row below; unit tests (tests/test_theory.py) check the identity on simulated data.", "",
           "Definitions. q = the focal model's credence v2 that T is better (T = A: q = c, T = B: q = 1 - c). Co-judges vote sincerely: their verdict is the majority of their screening verdicts (a tie is broken by the side of their mean credence). Each row uses the items screened by the focal model and both co-judges. Delta predicted = (1/n) x sum over band items of [q a^2 - (1 - q)(1 - a)^2], the value if the co-judges were independent with accuracy 0.8 and q were calibrated. The two correlation columns are Pearson correlations over items of a co-judge's error indicator with (i) the focal credence in the gold response and (ii) the focal's own error, averaged over the two co-judges. Bootstrap: item cluster bootstrap on prompt group, " + str(BOOT) + " resamples, percentile 95% interval, seed " + str(SEED) + "; a row with no band item with O has no posterior; an interval is n/a when fewer than half of the resamples contain such an item.", ""]
    parts = [("screen", S, "paper evidence", "Part A. POOL_A screening pairs (full view, credence v2, 4 verdicts per item)"), ("dev", Dv, "DEV ONLY", "Part B. DEV ONLY: 150 dev pairs, pilot F0 data (run 3 files, F0 and F0e samples pooled, fixed A/B positions)")]
    MP = load_screen("mp_A.jsonl", "data/tiers/mp")
    if len(MP) >= 3: parts.append(("multipref", MP, "paper evidence", "Part C. MultiPref MP_A, the same first 200 pairs for every model that was screened (pairs with an exact vote split have no gold and are left out; gold = human majority)"))
    MPA = load_screen("mp_A.jsonl", "data/tiers/mp", MODELS_ALL)
    if len(MPA) >= 3: parts.append(("multipref_all", MPA, "paper evidence", "Part D. MultiPref MP_A, every model screened on it (the old four plus GPT-6.2 Sol, GPT-6 Luna, DeepSeek V4 Flash, DeepSeek V4 Pro, Qwen3.8 27B off and on; Qwen on has the first 100 pairs only); each row uses the pairs its three models share; same family means both co-judges in one family; Carbon was not screened on MP_A"))
    for key, D, label, title in parts:
        rows = analyse(D, MODELS_ALL if key == "multipref_all" else None); res[key] = rows
        sizes = {m: len(D[m]) for m in D}
        out += [f"## {title}", "", f"Status: {label}. Items per model: {sizes}.", ""] + summary(rows, label) + ["", ]
        out += table(rows) + [""]
    out += ["## Reading and limits", ""] + open(OUT / "reading.md", encoding="utf8").read().split("\n")
    (OUT / "results.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf8")
    (OUT / "RESULTS.md").write_text("\n".join(out), encoding="utf8")
    return res


if __name__ == "__main__":
    main(); print("written data/theory/RESULTS.md")
