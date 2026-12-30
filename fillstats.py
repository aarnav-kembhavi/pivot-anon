import json, numpy as np, collections
def item_rates(recs, keyf, items, cell):
    """items: list of item dicts (tid, group). returns array of per item mean vote_T for records with keyf(r)==cell (nan if none valid)."""
    d = collections.defaultdict(list)
    for r in recs:
        if keyf(r) == cell and r["vote_T"] is not None: d[r["tid"]].append(r["vote_T"])
    return np.array([np.mean(d[i["tid"]]) if d[i["tid"]] else np.nan for i in items])
def boot(items, f, B=10000, seed=1):
    """f(idx array)->scalar; cluster bootstrap over item group. returns (est, lo, hi)."""
    g = collections.defaultdict(list)
    for k, i in enumerate(items): g[i["group"]].append(k)
    G = list(g.values()); rng = np.random.default_rng(seed); est = f(np.arange(len(items))); out = []
    for _ in range(B):
        idx = np.concatenate([G[j] for j in rng.integers(0, len(G), len(G))]); out.append(f(idx))
    out = np.array(out, float); return est, float(np.nanpercentile(out, 2.5)), float(np.nanpercentile(out, 97.5))
def m(a, idx): return float(np.nanmean(a[idx]))
def fmt(t, d=2): return f"{t[0]:+.{d}f} [{t[1]:+.{d}f}, {t[2]:+.{d}f}]"
def fmtr(t, d=2): return f"{t[0]:.{d}f} [{t[1]:.{d}f}, {t[2]:.{d}f}]"
def counts(recs): return len(recs), sum(1 for r in recs if r.get("truncated")), sum(1 for r in recs if r["vote_T"] is None and not r.get("truncated"))
