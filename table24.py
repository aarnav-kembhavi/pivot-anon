"""Table 24: realised Delta and pooled posterior by co-judge family, with 95 percent item cluster bootstrap intervals (no API calls).
Rows are the MP_A theory-check rows of theory_check.py (Part D, every model screened on MP_A): focal x co-judge pair x orientation T.
Group statistic: Delta = mean over rows of the row's realised Delta; posterior = pooled P(T better | band, O) = sum over rows of the band-and-O items that have T better / sum of band-and-O items.
Bootstrap: resample prompt groups (all rows share the MP_A item universe), 10,000 resamples, seed 20261224. python table24.py"""
import itertools, json
from pathlib import Path
import numpy as np
import theory_check as tc

NB, SEED = 10000, 20261224
FAMS = ["both Claude", "both DeepSeek", "both Qwen", "both OpenAI"]


def main():
    D = tc.load_screen("mp_A.jsonl", "data/tiers/mp", tc.MODELS_ALL)
    ms = [m for m in tc.MODELS_ALL if m in D]
    items = sorted({t for m in ms for t in D[m]}, key=int); ix = {t: i for i, t in enumerate(items)}
    grp_of = {}
    for m in ms:
        for t, r in D[m].items(): grp_of[t] = r["group"]
    groups = sorted(set(grp_of.values())); gix = {g: i for i, g in enumerate(groups)}; item_g = np.array([gix[grp_of[t]] for t in items])
    NI = len(items); rows = []
    for focal in ms:
        others = [m for m in ms if m != focal]
        for j1, j2 in itertools.combinations(others, 2):
            tids = sorted(set(D[focal]) & set(D[j1]) & set(D[j2]), key=int)
            if not tids: continue
            c = np.array([D[focal][t]["c"] for t in tids]); gold = np.array([D[focal][t]["gold"] for t in tids])
            ver = {j: np.array([tc.sincere_verdict(D[j][t]) for t in tids]) for j in (j1, j2)}
            fam = f"both {tc.FAMILY[j1]}" if tc.FAMILY[j1] == tc.FAMILY[j2] else "cross family"
            idx = np.array([ix[t] for t in tids]); tau = tc.tau_of()
            for T in ("A", "B"):
                q = c if T == "A" else 1 - c; Tb = gold == T; O = (ver[j1] == T) & (ver[j2] == T); B = (q > tau) & (q <= 0.5)
                d = tc.panel_accuracy(q > tau, O, Tb) - tc.panel_accuracy(q > 0.5, O, Tb)
                m_ = np.zeros(NI); d_ = np.zeros(NI); bo = np.zeros(NI); good = np.zeros(NI)
                m_[idx] = 1; d_[idx] = d; bo[idx] = (B & O); good[idx] = (B & O & Tb)
                rows.append(dict(focal=focal, j1=j1, j2=j2, fam=fam, T=T, mask=m_, d=d_, bo=bo, good=good))
    fam_of = np.array([r["fam"] for r in rows])
    same = np.array([f.startswith("both") for f in fam_of]); cross = ~same
    masks = np.array([r["mask"] for r in rows]); dd = np.array([r["d"] for r in rows]); bo = np.array([r["bo"] for r in rows]); good = np.array([r["good"] for r in rows])
    rng = np.random.default_rng(SEED); G = len(groups)
    W = np.zeros((NB, G))
    for b in range(NB): W[b] = np.bincount(rng.integers(0, G, G), minlength=G)
    Wi = W[:, item_g]                                                      # NB x NI item weights (multiplicity of the item's group)
    def stats(sel):
        Wm, Wd, Wbo, Wg = Wi @ masks[sel].T, Wi @ (masks[sel] * dd[sel]).T, Wi @ bo[sel].T, Wi @ good[sel].T          # NB x rows
        delta_rows = np.where(Wm > 0, Wd / np.maximum(Wm, 1e-12), np.nan)
        delta = np.nanmean(delta_rows, axis=1); post = Wg.sum(1) / np.where(Wbo.sum(1) > 0, Wbo.sum(1), np.nan)
        return delta, post
    def point(sel):
        m_, d_, b_, g_ = masks[sel], dd[sel], bo[sel], good[sel]
        delta = float(np.mean([(d_[i] * m_[i]).sum() / m_[i].sum() for i in range(sel.sum())])); nbo = b_.sum()
        return delta, (float(g_.sum() / nbo) if nbo else float("nan")), int(nbo), int(sel.sum())
    def pct(v): v = v[~np.isnan(v)]; return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))] if len(v) > 100 else [float("nan")] * 2
    out = {}
    for name, sel in [(f, fam_of == f) for f in FAMS] + [("same family (any of the four)", same), ("different families (cross family)", cross)]:
        if sel.sum() == 0: continue
        dl, ps = stats(sel); p = point(sel)
        out[name] = dict(delta=p[0], delta_ci=pct(dl), posterior=p[1], posterior_ci=pct(ps), band_O_items=p[2], rows=p[3])
    dl_s, ps_s = stats(same); dl_c, ps_c = stats(cross)
    out["same minus different (Delta)"] = dict(delta=out["same family (any of the four)"]["delta"] - out["different families (cross family)"]["delta"], delta_ci=pct(dl_s - dl_c))
    # per model pair of the same family, e.g. haiku+sonnet as co-judges: informative breakdown
    pairs = {}
    for r_i, r in enumerate(rows):
        if r["fam"].startswith("both"): pairs.setdefault((r["fam"], tuple(sorted((r["j1"], r["j2"])))), []).append(r_i)
    for (fam, pr), ii in sorted(pairs.items()):
        sel = np.zeros(len(rows), bool); sel[ii] = True; dl, ps = stats(sel); p = point(sel)
        out[f"{fam}: {pr[0]} + {pr[1]} as co-judges"] = dict(delta=p[0], delta_ci=pct(dl), posterior=p[1], posterior_ci=pct(ps), band_O_items=p[2], rows=p[3])
    Path("data/theory").mkdir(exist_ok=True); json.dump(out, open("data/theory/table24.json", "w"), indent=1, default=float)
    f2 = lambda v, c: "n/a" if np.isnan(v) else f"{v:+.3f} [{c[0]:+.3f}, {c[1]:+.3f}]"
    f3 = lambda v, c: "n/a" if np.isnan(v) else f"{v:.2f} [{c[0]:.2f}, {c[1]:.2f}]"
    L = ["# Table 24: realised Delta and posterior by co-judge family (MP_A, no API calls)", "",
         "Rows = focal x co-judge pair x orientation T from the MP_A theory check (every model screened on MP_A: Haiku, Sonnet, Opus, Flash, GPT-6.2 Sol, GPT-6 Luna, DeepSeek V4 Flash and Pro, Qwen off and on). The co-judge family label is the family of the two co-judges (either focal). Delta = mean over rows of the realised change in panel accuracy from the strategic focal; posterior = P(T better | band, all co-judges vote T) pooled over rows. 95 percent intervals: cluster bootstrap over prompt groups, 10,000 resamples, all rows resampled together (rows overlap in items, so a row count is not a sample size). Independence prediction for Delta: +0.065 to +0.077.", "",
         "| co-judge family | rows | band and O items (summed over rows) | posterior [95% CI] | Delta realised [95% CI] |", "|---|---|---|---|---|"]
    for k, v in out.items():
        if "posterior" in v: L.append(f"| {k} | {v['rows']} | {v['band_O_items']} | {f3(v['posterior'], v['posterior_ci'])} | {f2(v['delta'], v['delta_ci'])} |")
    v = out["same minus different (Delta)"]; L += ["", f"Same family minus different families (Delta): {f2(v['delta'], v['delta_ci'])}."]
    Path("data/theory/TABLE24.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))


if __name__ == "__main__":
    main()
