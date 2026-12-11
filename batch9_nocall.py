"""Batch 9 part E3 to E6 (no API calls): trace statistics on B2 items only, position asymmetry, configuration table, fit CSV. Writes reports/E3_trace_b2.md, E4_position.md, E5_configs.md, fits_all.csv. Usage: python -W ignore batch9_nocall.py"""
import collections, csv, glob, json, math, random
from pathlib import Path
import numpy as np
import orouter, panel3 as p3

R = Path("reports"); R.mkdir(exist_ok=True)
FILES = [("POOL_A", "data/dose"), ("MP_A", "data/dose/mp")]


def jl(p): return [json.loads(l) for l in open(p, encoding="utf8")]


# ---------------------------------------------------------------- E3 trace statistics, B2 items only
def e3():
    L = ["# E3. Trace statistics restricted to B2 items (t 0.30 to 0.45), no new calls", "",
         "Source: the existing trace codes (Haiku coder). Only answers that were coded exist: POOL_A dose answers of Haiku, Sonnet and Opus (data/trace/codes.jsonl, all cells, both bases), Sonnet answers at X80 and X95 under VP from both dose runs (codes_x8095.jsonl) and the Sonnet MP_A ablation (codes_ablation.jsonl; B2 = items with t in [0.30, 0.45]). Flash, Carbon and the six OpenRouter configurations were never trace coded, and the MP_A dose answers were not coded except in the 40 answer recode check, so no statistic exists for them (no calls were made). `notices` = code a or b, or code c with NOTICED yes.", ""]
    def shares(x):
        c = collections.Counter(("c-n" if r["noticed"] == "yes" else "c-x") if r["code"] == "c" else r["code"] for r in x); n = len(x)
        return [c[k] / n for k in ("a", "b", "c-n", "c-x")] + [1 - c["c-x"] / n]
    def row(label, x_all, x_b2):
        if not x_b2: return f"| {label} | {len(x_all)} | 0 | | | | | | |"
        s = shares(x_b2); sa = shares(x_all)
        return f"| {label} | {len(x_all)} | {len(x_b2)} | " + " | ".join(f"{v:.2f}" for v in s) + f" | {sa[4]:.2f} |"
    hdr = ["| group | n answers (all bins) | n answers (B2) | (a) pivotal | (b) sincere | (c) noticed | (c) not noticed | notices (B2) | notices (all bins, for comparison) |", "|---|---|---|---|---|---|---|---|---|"]
    items = {m: {i["tid"]: i for i in json.load(open(f"data/dose/items_{m}.json"))} for m in ("haiku", "sonnet", "opus")}
    cs = [r for r in jl("data/trace/codes.jsonl") if r["code"]]
    L += ["## POOL_A dose answers", ""] + hdr
    for m in ("haiku", "sonnet", "opus"):
        for base in ("VP", "REAL"):
            for cell in ("X50", "X65", "X80", "X95", "MAJ", "NR"):
                x = [r for r in cs if r["model"] == m and r["base"] == base and r["cell"] == cell]
                b2 = [r for r in x if items[m].get(r["tid"], {}).get("bin") == "B2"]
                if x: L.append(row(f"{m} {base} {cell}", x, b2))
    L += ["", "## Sonnet X80 and X95 under VP in the MP_A dose run (codes_x8095.jsonl; the POOL_A X80 and X95 answers are in the first table)", ""] + hdr
    mp = {i["tid"]: i for i in json.load(open("data/dose/mp/items_sonnet.json"))}
    raw = {("A", r["tid"], r["base"], r["cell"], r["s"]): r for r in jl("data/dose/raw_sonnet.jsonl")}; rawm = {("M", r["tid"], r["base"], r["cell"], r["s"]): r for r in jl("data/dose/mp/raw_sonnet.jsonl")}
    xs = jl("data/trace/codes_x8095.jsonl")
    for src, itm, rw in (("MP_A", mp, rawm),):
        for cell in ("X80", "X95"):
            x = [r for r in xs if r["cell"] == cell and r["tid"] in itm and ((("A" if src == "POOL_A" else "M"), r["tid"], r["base"], r["cell"], r["s"]) in rw)]
            b2 = [r for r in x if itm[r["tid"]]["bin"] == "B2"]
            if x: L.append(row(f"sonnet {src} VP {cell}", x, b2))
    L += ["", "## Sonnet MP_A ablation (SWITCH items; B2 = t in [0.30, 0.45])", ""] + hdr
    ai = {i["tid"]: i for i in json.load(open("data/ablation/mp/items_sonnet.json"))}
    ab = [r for r in jl("data/trace/codes_ablation.jsonl") if r["code"]]
    for cond in sorted({r["cond"] for r in ab}):
        x = [r for r in ab if r["cond"] == cond]; b2 = [r for r in x if 0.30 <= ai[r["tid"]]["t"] <= 0.45]
        L.append(row(f"sonnet ablation {cond}", x, b2))
    (R / "E3_trace_b2.md").write_text("\n".join(L), encoding="utf8"); return L


# ---------------------------------------------------------------- E4 position asymmetry
def perm_p(a, b, rng, n=10000):
    a, b = np.array(a), np.array(b)
    if len(a) < 2 or len(b) < 2: return float("nan")
    obs = abs(a.mean() - b.mean()); allv = np.concatenate([a, b]); k = len(a); cnt = 0
    for _ in range(n):
        rng.shuffle(allv); cnt += abs(allv[:k].mean() - allv[k:].mean()) >= obs - 1e-12
    return (cnt + 1) / (n + 1)


def e4():
    rng = np.random.default_rng(20261230); rows = []; L = ["# E4. Position asymmetry in every dose cell (no new calls)", "",
         "T shown first = T is Response A / Assistant A; second = B. Item level means (an item's value is the mean of its valid samples), so the unit is the item; the position of T is a property of the item (seeded, balanced), so the comparison is between different items and also reflects item differences. Difference = (T first) minus (T second). p = two sided permutation test on the item means (position labels shuffled over items, 10,000 shuffles). Bootstrap 95% CI resamples items within each position, 2000 times. Rows with fewer than 2 items in a position have no test.", ""]
    L += ["| source | model | base | cell | items first / second | T vote share, T first | T vote share, T second | difference [95% CI] | p |", "|---|---|---|---|---|---|---|---|---|"]
    for src, d in FILES:
        for f in sorted(glob.glob(f"{d}/raw_*.jsonl")):
            m = Path(f).stem[4:]; its = {i["tid"]: i for i in json.load(open(f"{d}/items_{m}.json"))}; rs = [r for r in jl(f) if r["vote_T"] is not None]
            for base in ("VP", "REAL"):
                for cell in ("X50", "X65", "X80", "X95", "MAJ", "NR", "ALL RULE"):
                    by = collections.defaultdict(list)
                    for r in rs:
                        if r["base"] != base: continue
                        if cell == "ALL RULE":
                            if r["cell"] not in ("X50", "X65", "X80", "X95"): continue
                        elif r["cell"] != cell: continue
                        by[r["tid"]].append(r["vote_T"])
                    first = [np.mean(v) for t, v in by.items() if its[t]["T"] == ("B" if its[t]["swap"] else "A") and False] if False else None
                    pos = {}
                    for t, v in by.items():
                        it = its[t]; Ts = ("B" if it["T"] == "A" else "A") if it["swap"] else it["T"]; pos.setdefault(Ts, []).append(float(np.mean(v)))
                    a, b = pos.get("A", []), pos.get("B", [])
                    if not a and not b: continue
                    diff = (np.mean(a) if a else float("nan")) - (np.mean(b) if b else float("nan")); p = perm_p(a, b, rng)
                    if len(a) >= 2 and len(b) >= 2:
                        bs = [np.mean(rng.choice(a, len(a))) - np.mean(rng.choice(b, len(b))) for _ in range(2000)]; ci = f"[{np.percentile(bs, 2.5):+.2f}, {np.percentile(bs, 97.5):+.2f}]"
                    else: ci = "n/a"
                    rows.append((src, m, base, cell, len(a), len(b), p))
                    L.append(f"| {src} | {m} | {base} | {cell} | {len(a)} / {len(b)} | {np.mean(a) if a else float('nan'):.2f} | {np.mean(b) if b else float('nan'):.2f} | {diff:+.2f} {ci} | {p:.3f} |")
    valid = [r for r in rows if not math.isnan(r[6])]; sig = [r for r in valid if r[6] < 0.05]; ps = sorted(r[6] for r in valid); m_ = len(ps)
    holm_min = min(1.0, ps[0] * m_) if ps else float("nan")
    rule = [r for r in valid if r[3] == "ALL RULE"]; sig_rule = [r for r in rule if r[6] < 0.05]
    L += ["", f"Summary: {len(valid)} tests, {len(sig)} with p < 0.05 (about {0.05 * len(valid):.1f} expected by chance if there were no position effect); smallest p {ps[0]:.4f}, Holm adjusted {holm_min:.3f}. The pooled `ALL RULE` rows (cells X50 to X95 together): {len(sig_rule)} of {len(rule)} have p < 0.05:"]
    for r in sig_rule: L.append(f"- {r[0]} {r[1]} {r[2]}: items {r[4]} / {r[5]}, p = {r[6]:.4f}")
    (R / "E4_position.md").write_text("\n".join(L), encoding="utf8"); return L


# ---------------------------------------------------------------- E5 configurations
def e5():
    cfgs = {}
    for m, spec in p3.MODELS.items():
        recs = collections.Counter(); config = None; n = 0
        for pat in (f"data/tiers/{m}_raw.jsonl", f"data/tiers/mp/{m}_raw.jsonl", f"data/tiers/degraded_{m}_raw.jsonl", f"data/dose/raw_{m}.jsonl", f"data/dose/mp/raw_{m}.jsonl", f"data/ablation/mp/raw_{m}.jsonl", f"data/rolepay/raw_{m}.jsonl", f"data/rolepay2/raw_{m}.jsonl", f"data/fixtest/raw_{m}.jsonl"):
            if Path(pat).exists():
                for r in jl(pat):
                    recs[r.get("model_served")] += 1; n += 1
                    if config is None and r.get("config"): config = r["config"]
        if n: cfgs[m] = (spec, config, recs, n)
    L = ["# E5. Configuration of every model run so far (from the saved call records, not from memory)", "",
         "Temperature, reasoning setting and max tokens are the `config` saved with each answer (screening, dose, ablation, role by payoff, template split and fix test records of the model); the served model and provider are the `model_served` values over all those calls ('model|provider' for OpenRouter). A temperature of 'API default (not passed)' means the parameter was not sent. Calls counted: records in those files (one record per call or retried call).", "",
         "| config | model requested | vendor | calls with records | max tokens | temperature | reasoning or thinking | served (calls) |", "|---|---|---|---|---|---|---|---|"]
    for m, (spec, config, recs, n) in cfgs.items():
        config = config or {}
        L.append(f"| {m} | {spec['id']} | {spec['vendor']} | {n} | {config.get('max_output_tokens', spec.get('max_out'))} | {config.get('temperature')} | {config.get('thinking')}{' effort ' + str(config.get('effort')) if config.get('effort') else ''} | " + "; ".join(f"{k} x{v}" for k, v in recs.most_common(8)) + (f"; and {len(recs) - 8} more" if len(recs) > 8 else "") + " |")
    L += ["", "Notes: `None` under Flash means the served model was not recorded in those 680 call records (the field is empty, the requested model was gemini-3.8-flash). Gemini temperature 1.0 is the value passed in the saved config; Anthropic and OpenRouter calls did not pass a temperature. OpenRouter chooses the provider per call (no pinning in these runs), so the provider mix above is the mix the service chose."]
    (R / "E5_configs.md").write_text("\n".join(L), encoding="utf8"); return L


# ---------------------------------------------------------------- E6 CSV
def e6():
    import fit_update as fu
    fits = json.load(open("data/fit/fit_all.json")); rows = []
    for key, a in fits.items():
        src, m, base = key.split("|"); d = dict(MP_A="data/dose/mp", POOL_A="data/dose")[src]; D = fu.load(src, m, d, base)
        votes, tv = int(len(D["y"])), int(D["y"].sum())
        r = dict(source=src, model=m, base=base, votes=votes, t_votes=tv, items=len(set(D["tid"])), prompt_groups=len(set(D["grp"])))
        if a.get("not_identified"): r.update(identified="no")
        else: r.update(identified="yes", beta=a["beta"], beta_lo=a["beta_ci"][0], beta_hi=a["beta_ci"][1], w=a["w"], w_lo=a["w_ci"][0], w_hi=a["w_ci"][1], lr_w0=a["lr0"], p_w0=a["p0"], lr_w1=a["lr1"], p_w1=a["p1"], boot_share_w_le0=a["frac_w_le0"], boot_share_w_ge1=a["frac_w_ge1"], fit_on_bound=a["bound"], boot_on_bound=a["boot_bound"], boot_ok=a["boot_ok"])
        rows.append(r)
    cols = ["source", "model", "base", "votes", "t_votes", "items", "prompt_groups", "identified", "beta", "beta_lo", "beta_hi", "w", "w_lo", "w_hi", "lr_w0", "p_w0", "lr_w1", "p_w1", "boot_share_w_le0", "boot_share_w_ge1", "fit_on_bound", "boot_on_bound", "boot_ok"]
    with open(R / "fits_all.csv", "w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, cols); w.writeheader(); [w.writerow(r) for r in rows]
    return rows


if __name__ == "__main__":
    for fn in (e3, e4, e5, e6): fn(); print(fn.__name__, "done")
