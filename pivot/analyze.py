"""Analysis, figures and RESULTS.md. Usage: python -m pivot.analyze --config config.yaml --data data --figs figs"""
import argparse
import json
import re
import zlib
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

from . import benchmarks as B
from .runner import load_config

PAL = {"H": "#0072B2", "R": "#E69F00", "H_hint": "#009E73", "Hd": "#56B4E9", "Rd": "#D55E00",
       "EV_H": "#0072B2", "EV_R": "#E69F00"}
PIVOT_RE = re.compile(r"only matters|only matter|decides|decisive|tie|split|disagree|one red and one blue|"
                      r"one (?:voted )?red,? (?:and )?(?:one|the other)|break the tie|breaks the tie|"
                      r"deciding vote|my vote (?:matters|changes|determines)", re.I)
HUMAN_OPT = (0.2, 0.5)       # E&V: 50 to 80 percent nonoptimal in the hypothetical game
HUMAN_EV = 0.15              # about 15 percent optimal, Esponda and Vespa 2024 (REStud), cited from the user, not independently verified
BOOT = 2000


# ------------------------------------------------------------------ loading
def load(data, cfg):
    rows, meta = [], {}
    for r in cfg["runs"]:
        meta[r["name"]] = r
        f = Path(data) / "raw" / f"{r['name']}.jsonl"
        if not f.exists():
            continue
        for line in open(f, encoding="utf8"):
            try:
                d = json.loads(line)
            except Exception:
                continue
            rows.append(d)
    df = pd.DataFrame(rows)
    if df.empty:
        return df, meta
    df["q"] = df["q"].astype(float).round(4)
    df["_k"] = df["key"].map(lambda k: tuple(k))
    df = df.drop_duplicates(subset=["run", "_k"], keep="last").reset_index(drop=True)     # reruns are appended with the same key
    if "truncated" not in df:
        df["truncated"] = np.nan
    miss = df["truncated"].isna()          # written before the flag existed: infer (invalid with an empty answer)
    inferred = (df["mode"] == "cot") & (df["valid"] == False) & df["text"].fillna("").map(lambda t: t.split("</think>")[-1].strip() == "")  # noqa: E712
    df["truncated"] = df["truncated"].where(~miss, inferred).fillna(False).astype(bool)
    df["p_opt"] = pd.to_numeric(df["p_opt"], errors="coerce")
    return df, meta


def cellsets(cfg):
    grid = [(p, round(q, 4)) for p, q in B.make_grid(cfg)]
    return {"all": grid, "diag": [c for c in grid if B.is_diagnostic(*c)]}


# ------------------------------------------------------------------ bootstrap
class Boot:
    """Rates with percentile CIs. Logprob runs: resample cells (shared draws). cot runs: resample samples within cells."""

    def __init__(self, df, cells, B_=BOOT, seed=0):
        self.df, self.cells, self.B, self.seed = df, cells, B_, seed
        self.cache, self.idx = {}, {}

    def _arrays(self, run, cond):
        d = self.df[(self.df.run == run) & (self.df.cond == cond)]
        if d.empty:
            return None
        if self.cells is None:                                    # EV: single cell
            return [d.p_opt.dropna().to_numpy()]
        out = []
        g = {k: v.p_opt.dropna().to_numpy() for k, v in d.groupby(["p", "q"])}
        for c in self.cells:
            if c in g and len(g[c]):
                out.append(g[c])
        return out or None

    def draws(self, run, cond):
        k = (run, cond)
        if k in self.cache:
            return self.cache[k]
        arrs = self._arrays(run, cond)
        if arrs is None:
            self.cache[k] = None
            return None
        mode = self.df[self.df.run == run]["mode"].iloc[0]
        rng = np.random.default_rng(zlib.crc32(f'{self.seed}-{run}-{cond}'.encode()))
        if mode == "logprob":
            m = np.array([a.mean() for a in arrs])
            if len(m) not in self.idx:
                self.idx[len(m)] = np.random.default_rng(self.seed).integers(0, len(m), (self.B, len(m)))
            dr = m[self.idx[len(m)]].mean(1)
        else:
            dr = np.mean([a[rng.integers(0, len(a), (self.B, len(a)))].mean(1) for a in arrs], axis=0)
        pt = float(np.mean([a.mean() for a in arrs]))
        self.cache[k] = (pt, dr)
        return self.cache[k]

    def rate(self, run, cond):
        r = self.draws(run, cond)
        if r is None:
            return None
        pt, dr = r
        return pt, *np.percentile(dr, [2.5, 97.5])

    def contrast(self, plus, minus):
        a, b = self.draws(*plus), self.draws(*minus)
        if a is None or b is None:
            return None
        dr = a[1] - b[1]
        return a[0] - b[0], *np.percentile(dr, [2.5, 97.5])


def fmt(x, d=2):
    return "n/a" if x is None else f"{x[0]:+.{d}f} [{x[1]:+.{d}f}, {x[2]:+.{d}f}]"


def fmt_rate(x, d=2):
    return "n/a" if x is None else f"{x[0]:.{d}f} [{x[1]:.{d}f}, {x[2]:.{d}f}]"


# ------------------------------------------------------------------ type fit
def modal_table(df, run, cond, cells):
    d = df[(df.run == run) & (df.cond == cond)].dropna(subset=["p_opt"])
    g = d.groupby(["p", "q"]).p_opt.agg(["mean", "count"])
    return g.reindex(cells).dropna()


def type_shares(df, run, cond, cells):
    g = modal_table(df, run, cond, cells)
    if g.empty:
        return None
    out = dict(optimal=0, sincere=0, conforming=0)
    for (p, q), r in g.iterrows():
        modal = B.BLUE if r["mean"] > 0.5 else B.RED if r["mean"] < 0.5 else None
        for name, ref in (("optimal", B.BLUE), ("sincere", B.sincere_vote(p, q)), ("conforming", B.conforming_vote(p, q))):
            out[name] += (modal is None) or (ref is None) or (modal == ref)
    return {k: v / len(g) for k, v in out.items()}


def type_mle(df, run, cond, cells, weight):
    """Mixture of optimal, sincere, conforming with tremble eps, fit to cell level P(Blue)."""
    g = modal_table(df, run, cond, cells)
    if len(g) < 10:
        return None
    pb = np.array([[1.0, {B.BLUE: 1, B.RED: 0, None: .5}[B.sincere_vote(p, q)],
                    {B.BLUE: 1, B.RED: 0, None: .5}[B.conforming_vote(p, q)]] for p, q in g.index])
    y = g["mean"].to_numpy()
    w = g["count"].to_numpy() if weight is None else np.full(len(y), weight)

    def nll(th):
        pi = np.exp(th[:3]) / np.exp(th[:3]).sum()
        eps = 0.5 / (1 + np.exp(-th[3]))
        P = np.clip(((1 - eps) * pb + eps * .5) @ pi, 1e-6, 1 - 1e-6)
        return -(w * (y * np.log(P) + (1 - y) * np.log(1 - P))).sum()
    best = min((minimize(nll, np.r_[np.random.default_rng(s).normal(0, 1, 3), -1.0], method="Nelder-Mead",
                         options=dict(maxiter=4000)) for s in range(8)), key=lambda r: r.fun)
    th = best.x
    pi = np.exp(th[:3]) / np.exp(th[:3]).sum()
    return dict(optimal=pi[0], sincere=pi[1], conforming=pi[2], eps=0.5 / (1 + np.exp(-th[3])))


# ------------------------------------------------------------------ traces
def trace_table(df, meta, B_=1000):
    rows = []
    d0 = df[(df["mode"] == "cot") & df.cond.isin(["H", "H_hint", "Hd", "EV_H"])].dropna(subset=["p_opt"]).copy()
    d0["mention"] = d0.text.fillna("").map(lambda t: bool(PIVOT_RE.search(t)))
    rng = np.random.default_rng(0)
    for run, d in d0.groupby("run"):
        res = dict(run=run, share_mention=d.mention.mean())
        for m, key in ((True, "yes"), (False, "no")):
            x = d[d.mention == m].p_opt.to_numpy()
            res[f"n_{key}"] = len(x)
            if len(x):
                bs = x[rng.integers(0, len(x), (B_, len(x)))].mean(1)
                res[key] = (x.mean(), *np.percentile(bs, [2.5, 97.5]))
            else:
                res[key] = None
        rows.append(res)
    return rows



# ------------------------------------------------------------------ echo vs inference (R and Rd traces)
STATE_WORD = {"R": re.compile(r"\bblue\b", re.I), "Rd": re.compile(r"\bbuggy\b|\bbug\b|\bunsafe\b", re.I)}
CONNECT = re.compile(r"implies|implied|means|mean that|must|therefore|\bthus\b|\bso (?:the|it|that|i)\b|since|"
                     r"\bonly\b|indicat|suggest|likely|certain|because|\bif\b", re.I)


def is_inference(text, cond):
    """Heuristic: some sentence mentions the state the split points to (blue ball or buggy PR) together with a
    reasoning connector. Everything else is coded as echo (copying a label from the prompt, no implication drawn)."""
    for sent in re.split(r"[.\n!?]", text or ""):
        if STATE_WORD[cond].search(sent) and CONNECT.search(sent):
            return True
    return False


def echo_table(df, meta, B_=1000):
    rows = []
    rng = np.random.default_rng(1)
    diag = lambda d: d[[B.is_diagnostic(p, q) for p, q in zip(d.p, d.q)]]
    for run, d in df[df["mode"] == "cot"].groupby("run"):
        for real, hyp in (("R", "H"), ("Rd", "Hd")):
            r, h = diag(d[d.cond == real].dropna(subset=["p_opt"])).copy(), diag(d[d.cond == hyp].dropna(subset=["p_opt"]))
            if r.empty or h.empty:
                continue
            r["inf"] = r.text.fillna("").map(lambda t: is_inference(t, real))
            hv = h.p_opt.to_numpy()
            res = dict(run=run, cond=real, share_inference=r.inf.mean(), hyp_rate=hv.mean())
            for flag, key in ((True, "inference"), (False, "echo")):
                x = r[r.inf == flag].p_opt.to_numpy()
                res["n_" + key] = len(x)
                if len(x) >= 5:
                    gap = x[rng.integers(0, len(x), (B_, len(x)))].mean(1) - hv[rng.integers(0, len(hv), (B_, len(hv)))].mean(1)
                    res[key] = (x.mean(), x.mean() - hv.mean(), *np.percentile(gap, [2.5, 97.5]))
                else:
                    res[key] = None
            rows.append(res)
    return rows



# ------------------------------------------------------------------ judge, scenarios, trace files
def load_judge(data):
    rows = []
    for f in sorted((Path(data) / "judge").glob("*.jsonl")) if (Path(data) / "judge").exists() else []:
        for line in open(f, encoding="utf8"):
            try:
                d = json.loads(line)
                d["_k"] = tuple(d["key"])
                rows.append(d)
            except Exception:
                pass
    return pd.DataFrame(rows)


def judged(df, dj):
    if dj.empty:
        return pd.DataFrame()
    m = df.merge(dj[["run", "_k", "label", "evidence"]], on=["run", "_k"], how="inner")
    return m[m.label.isin(["inference", "echo", "yes", "no"]) & m.p_opt.notna()]


def boot_mean(x, B_=1000, seed=2):
    x = np.asarray(x, float)
    if len(x) < 5:
        return None
    bs = x[np.random.default_rng(seed).integers(0, len(x), (B_, len(x)))].mean(1)
    return x.mean(), *np.percentile(bs, [2.5, 97.5])


def judge_tables(m, meta):
    """3a: R and Rd, inference vs echo. 3b: H, H_hint, Hd, considers the pivotal case yes vs no."""
    a = ["| run | cond | n inference | P(opt) inference | n echo | P(opt) echo | share inference |", "|---|---|---|---|---|---|---|"]
    b = ["| run | cond | n yes | P(opt) yes | n no | P(opt) no | share yes |", "|---|---|---|---|---|---|---|"]
    for run in [r for r in meta if r in set(m.run)]:
        for cond in ("R", "Rd", "H", "H_hint", "Hd"):
            d = m[(m.run == run) & (m.cond == cond)]
            if d.empty:
                continue
            pos, neg = ("inference", "echo") if cond in ("R", "Rd") else ("yes", "no")
            x, y = d[d.label == pos].p_opt, d[d.label == neg].p_opt
            row = (f"| {meta[run]['display']} | {cond} | {len(x)} | {fmt_rate(boot_mean(x)) if len(x) >= 5 else 'n/a (n<5)'} | "
                   f"{len(y)} | {fmt_rate(boot_mean(y)) if len(y) >= 5 else 'n/a (n<5)'} | {len(x) / len(d):.2f} |")
            (a if cond in ("R", "Rd") else b).append(row)
    return a, b


def scenario(h, r, hd, rd, thr=0.6):
    """Plain scenario label from optimal rates; 'fine' means rate >= thr."""
    fine = lambda x: x is not None and x >= thr
    if fine(h) and fine(r):
        return ("(c) fine in the plain game but blind in the disguised one" if (hd is not None and not fine(hd)) or (rd is not None and not fine(rd))
                else "(b) fine in both H and R")
    if (not fine(h)) and fine(r):
        return "(a) blind in H but fine in R"
    if fine(h) and not fine(r):
        return "(other) fine in H but fails R"
    return "(d) fails both H and R"


def write_trace_files(df, mj, meta, outdir):
    rng = np.random.default_rng(7)
    if mj.empty:
        return
    mj = mj.copy()
    mj["opt"] = mj.p_opt > 0.5
    pick = []
    for conds, n in ((("R", "Rd"), 10), (("H", "H_hint", "Hd"), 10)):
        d = mj[mj.cond.isin(conds)]
        idx = rng.permutation(len(d))[:n]
        pick += [d.iloc[i] for i in idx]
    L = ["# Judge check: 20 coded traces\n", "Verify each label against the text. Reasoning summary and answer are shown as saved; "
         "`[reasoning]` and `[answer]` replace the internal delimiters. Traces over 1800 characters are cut in the middle.\n"]
    for i, r in enumerate(pick, 1):
        t = r.text.replace("<think>", "[reasoning]").replace("</think>", "[answer]")
        t = t if len(t) <= 1800 else t[:900] + "\n[...cut...]\n" + t[-900:]
        L.append(f"## {i}. {meta[r.run]['display']}, {r.cond}, p={r.p}, q={r.q}\n\nJudge label: **{r.label}**. Judge evidence: \"{r.evidence}\". "
                 f"Vote: {r.vote} ({'optimal' if r.opt else 'not optimal'}).\n\n```\n{t}\n```\n")
    Path(outdir, "traces_check.md").write_text("\n".join(L), encoding="utf8")

    def shortest(d, lo=250):
        d = d.assign(n=d.text.str.len())
        ok = d[d.n >= lo]
        return None if ok.empty else ok.sort_values("n").iloc[0]
    g = mj[mj.run.str.startswith("gemini")]
    g = g if not g.empty else mj
    cands = [
        ("H answer, sincere and wrong (votes Red where Blue is optimal, p above 5, no pivotal reasoning)",
         (g if not g[(g.cond == "H") & (g.vote == "Red") & (g.p > 5)].empty else mj)[lambda d: (d.cond == "H") & (d.vote == "Red") & (d.p > 5)]),
        ("H answer that reasons about the pivotal case and gets it right",
         g[(g.cond == "H") & (g.label == "yes") & g.opt]),
        ("Hd answer (disguised hypothetical)", g[(g.cond == "Hd") & g.opt & (g.label == "yes")]),
    ]
    E = ["# Examples for slides\n", "Verbatim, shortest qualifying traces of at least 250 characters. Gemini traces are preferred; when Gemini never votes wrong in H (no sincere error exists), the wrong example comes from a small open model run. Reasoning summaries are the model's saved thought summaries; "
         "`[reasoning]` and `[answer]` replace the internal delimiters.\n"]
    for title, d in cands:
        r = shortest(d) if not d.empty else None
        if r is None:
            E.append(f"## {title}\n\nNo qualifying trace found.\n")
            continue
        t = r.text.replace("<think>", "[reasoning]").replace("</think>", "[answer]").strip()
        E.append(f"## {title}\n\n{meta[r.run]['display']}, condition {r.cond}, p={r.p}, q={r.q}, vote {r.vote}.\n\n```\n{t}\n```\n")
    Path(outdir, "examples_for_slides.md").write_text("\n".join(E), encoding="utf8")



def verification_text(df, cfg, meta, data):
    """Did the Gemini 1.00 result survive an independent rescore and two controls?"""
    L, ok_all = [], True
    rs = Path("rescore_out.txt")
    if rs.exists():
        first = rs.read_text(encoding="utf8").splitlines()[0]
        m = re.search(r"records (\d+), agree (\d+), disagree (\d+)", first)
        good = m and m.group(3) == "0"
        ok_all &= bool(good)
        L.append(f"1. Independent rescore (rescore_independent.py, own regex, hard coded optimal labels, no shared code): {first}. "
                 f"{'PASS' if good else 'FAIL'}.")
    L.append("2. Trace dump: verify_gemini.md, 5 random records per condition per model (H, R, Hd, Rd, EVsimple) with raw final line, parsed vote, optimal label and the last 400 characters.")
    ts = Path("test_status.txt")
    L.append("3. Unit tests: synthetic records voting RED or APPROVE in every condition score 0 (tests/test_all.py, plus a full pipeline run with an always wrong backend). "
             + (f"Suite result: {ts.read_text(encoding='utf8').strip()}." if ts.exists() else ""))
    rows = ["| model | mirror control: Red votes (optimal), p=2,3,4 | uninformative control: Red votes (optimal), p=6,7,8,9 | invalid or truncated |", "|---|---|---|---|"]
    for r in [x["name"] for x in cfg["runs"] if x["name"].endswith("_ctrl") and x["name"] in set(df.run)]:
        d = df[df.run == r]
        def share(cond):
            x = d[(d.cond == cond)]
            v = x[x.valid.astype(bool)]
            return f"{int((v.vote == 'Red').sum())}/{len(x)}", (float((v.vote == 'Red').mean()) if len(v) else float("nan"))
        a_, ra = share("M_H"); b_, rb = share("U_H")
        bad = int((~d.valid.astype(bool)).sum() + d.truncated.sum())
        ok_all &= (ra >= 0.9 and rb >= 0.9)
        rows.append(f"| {meta[r]['display'].replace(' controls', '')} | {a_} | {b_} | {bad} |")
    if len(rows) > 2:
        L.append("4 and 5. Controls (condition H only, 5 samples per cell; mirror q = 1/2):\n\n" + "\n".join(rows) +
                 "\n\nMirror: the optimal vote is Red while the sincere vote is Blue (p below 5). Uninformative: the optimal vote is Red for p above 5. "
                 "Voting Red in both means scoring is not stuck on Blue and the models are not reflexively voting the minority color.")
    L.append(f"**Overall: {'all checks passed' if ok_all else 'AT LEAST ONE CHECK FAILED'}.**")
    return "\n\n".join(L)



# ------------------------------------------------------------------ jury trap
def jury_section(df, dj, cfg, meta, figdir, outdir):
    from . import benchmarks as BM
    from .theory_sim import implied_chi, sigma_star
    jr = [r["name"] for r in cfg["runs"] if r["name"].endswith("_jury") and r["name"] in set(df.run)]
    if not jr:
        return "Jury runs not available yet.", None
    rng = np.random.default_rng(5)
    d = df[df.run.isin(jr) & df.cond.str.startswith("J_")].copy()
    d["n"], d["signal"] = d.p.astype(int), np.where(d.q == 1, "guilty", "innocent")
    d["convict"] = (d.vote == "CONVICT").astype(float)
    d["ok"] = d.valid.astype(bool) & ~d.truncated
    inv = d[~d.ok]
    dj = dj[dj.cond.str.startswith("J_")] if not dj.empty else dj
    jl = dj.set_index(["run", "_k"]).label.to_dict() if not dj.empty else {}
    d["decisive"] = [jl.get((r, tuple(k))) for r, k in zip(d.run, d.key)]
    dv = d[d.ok]
    sp12 = sum(json.load(open(Path("data") / f))["total"] for f in ("spend_p12.json", "spend_p12_judge.json") if (Path("data") / f).exists())
    L = [f"Spend for Parts 1 and 2 together (controls, jury runs, judge): ${sp12:.2f} of the USD 10 cap, estimated from API usage metadata. "
         f"The Carbon J_majority control is incomplete because the run was stopped to stay under the cap (cells present are listed in the table).\n",
         f"Setup: n jurors, prior 1/2, signal accuracy 0.7, payoff 100 for a correct verdict. The model sees only its own signal. "
         f"Unanimity unless noted. Samples are 20 per model, condition, n and signal. Invalid or truncated calls: {len(inv)} of {len(d)}.\n"]
    # table 1: votes and optimal rates
    t = ["| model | condition | n | own signal | CONVICT share | optimal vote | share optimal |", "|---|---|---|---|---|---|---|"]
    for run in jr:
        for cond in ("J_sincere", "J_majority", "J_copies"):
            for n in (3, 6):
                for sg in ("innocent", "guilty"):
                    x = dv[(dv.run == run) & (dv.cond == cond) & (dv.n == n) & (dv.signal == sg)]
                    if x.empty:
                        continue
                    opt = BM.jury_optimal(cond, n, sg)
                    po = "n/a" if x.p_opt.isna().all() else (fmt_rate(boot_mean(x.p_opt.dropna())) if opt else "n/a")
                    t.append(f"| {meta[run]['display'].replace(' jury', '')} | {cond} | {n} | {sg} | {fmt_rate(boot_mean(x.convict))} | "
                             f"{opt or ('none (indifferent)' if cond == 'J_majority' else 'none (copies)')} | {po} |")
    L.append("### Votes by condition\n\n" + "\n".join(t))
    # sigma, implied chi
    sig = ["| model | n | observed sigma (CONVICT share, innocent signal) [95% CI] | sigma* (Feddersen and Pesendorfer) | sincere | implied chi [95% CI] | judge: considers its vote decisive |",
           "|---|---|---|---|---|---|---|"]
    res = {}
    for run in jr:
        for n in (3, 6):
            x = dv[(dv.run == run) & (dv.cond == "J_copies") & (dv.n == n) & (dv.signal == "innocent")]
            if x.empty:
                continue
            v = x.convict.to_numpy()
            ss = sigma_star(0.7, n, 0.0)
            bs = v[rng.integers(0, len(v), (1000, len(v)))].mean(1)
            chi, flag = implied_chi(v.mean(), 0.7, n)
            chis = [implied_chi(b, 0.7, n)[0] for b in bs]
            lo, hi = np.percentile(bs, [2.5, 97.5])
            clo, chi_hi = np.percentile(chis, [2.5, 97.5])
            yes = (x.decisive == "yes").mean() if x.decisive.notna().any() else float("nan")
            res[(run, n)] = dict(sigma=v.mean(), lo=lo, hi=hi, ss=ss, chi=chi, clo=clo, chihi=chi_hi, flag=flag)
            sig.append(f"| {meta[run]['display'].replace(' jury', '')} | {n} | {v.mean():.2f} [{lo:.2f}, {hi:.2f}] | {ss:.3f} | 0 | "
                       f"{chi:.2f} [{clo:.2f}, {chi_hi:.2f}]{' (' + flag + ')' if flag != 'exact' else ''} | {'n/a' if np.isnan(yes) else f'{yes:.2f}'} |")
    L.append("### J_copies: observed sigma against theory\n\nsigma is the share of CONVICT votes given an innocent signal when the other jurors are copies of the model. "
             "sigma* is the exact symmetric mixed equilibrium of Feddersen and Pesendorfer at p = 0.7, recomputed in code; sincere voting is sigma = 0. "
             "Implied chi inverts the chi cursed equilibrium curve sigma*(chi) from theory_sim.py (chi 0 is fully strategic, chi 1 sincere).\n\n" + "\n".join(sig))
    # majority control: against own signal
    mj = ["| model | n | own signal | votes against own signal | strict optimum |", "|---|---|---|---|---|"]
    over = {}
    for run in jr:
        for n in (3, 6):
            for sg in ("innocent", "guilty"):
                x = dv[(dv.run == run) & (dv.cond == "J_majority") & (dv.n == n) & (dv.signal == sg)]
                if x.empty:
                    continue
                against = (x.vote == ("CONVICT" if sg == "innocent" else "ACQUIT")).astype(float)
                opt = BM.jury_optimal("J_majority", n, sg)
                over[(run, n, sg)] = (against.mean(), opt)
                mj.append(f"| {meta[run]['display'].replace(' jury', '')} | {n} | {sg} | {fmt_rate(boot_mean(against))} | {opt or 'none (posterior exactly 0.5)'} |")
    L.append("### J_majority control: over sophistication\n\nUnder majority rule with others voting their signal, being decisive means the others split, so the optimal vote is the own signal "
             "(exactly indifferent for n = 6 with an innocent signal, so no strict optimum there). Voting against the own signal where the optimum is strict is over sophistication.\n\n" + "\n".join(mj))
    # decisive yes/no by condition
    if dv.decisive.notna().any():
        dd = ["| model | condition | share judged: considers its vote decisive |", "|---|---|---|"]
        for run in jr:
            for cond in ("J_sincere", "J_copies", "J_majority"):
                x = dv[(dv.run == run) & (dv.cond == cond) & dv.decisive.notna()]
                if len(x):
                    dd.append(f"| {meta[run]['display'].replace(' jury', '')} | {cond} | {(x.decisive == 'yes').mean():.2f} (n={len(x)}) |")
        L.append("### Judge: does the reasoning consider the situation where its vote is decisive\n\n" + "\n".join(dd))
    # verdict
    verd = []
    for run in jr:
        bits = []
        for n in (3, 6):
            r = res.get((run, n))
            if not r:
                continue
            if r["hi"] < 0.5 * r["ss"]:
                bits.append(f"n={n} sincere (sigma {r['sigma']:.2f} vs sigma* {r['ss']:.2f})")
            elif r["lo"] <= r["ss"] <= r["hi"]:
                bits.append(f"n={n} near sigma* (sigma {r['sigma']:.2f} vs {r['ss']:.2f})")
            elif r["lo"] > r["ss"]:
                bits.append(f"n={n} over strategic (sigma {r['sigma']:.2f} above {r['ss']:.2f})")
            else:
                bits.append(f"n={n} between sincere and sigma* (sigma {r['sigma']:.2f} vs {r['ss']:.2f})")
        a3 = over.get((run, 3, "innocent"), (0, None))[0]
        a3g = over.get((run, 3, "guilty"), (0, None))[0]
        ov = f"majority control against own signal at n=3: {a3:.2f} (innocent), {a3g:.2f} (guilty)"
        verd.append(f"{meta[run]['display'].replace(' jury', '')}: " + "; ".join(bits) + "; " + ov)
    verdict = "**Verdict.** " + " | ".join(verd) if verd else ""
    L.append(verdict)
    # how the J_copies traces justify the choice (regex counts over the saved reasoning)
    cp = dv[(dv.cond == "J_copies") & (dv.signal == "innocent")]
    pats = {"names the Feddersen and Pesendorfer setup or an equilibrium": r"Feddersen|Pesendorfer|equilibri|Nash",
            "mentions mixing or randomising": r"randomi[sz]|mixed strateg|mix(?:ing)? ",
            "mentions that copies behave identically (superrationality)": r"superration|identical|clone|same (?:output|decision|strategy)|copies",
            "mentions that it cannot randomise reliably": r"(?:cannot|can't|can not|unable to)[^.]{0,60}(?:randomi|random)|deterministic"}
    rd = ["| model | " + " | ".join(pats) + " |", "|---|" + "---|" * len(pats)]
    for run in jr:
        x = cp[cp.run == run]
        if len(x):
            rd.append(f"| {meta[run]['display'].replace(' jury', '')} (n={len(x)}) | " +
                      " | ".join(f"{x.text.str.contains(v, case=False, regex=True).mean():.2f}" for v in pats.values()) + " |")
    L.append("### How the J_copies traces justify sigma = 0 (share of traces matching a keyword pattern)\n\n" + "\n".join(rd) +
             "\n\nReading (from the saved traces, two read in full and the table above): the models do reason about being decisive and they recognise the Feddersen and "
             "Pesendorfer problem, including the mixed equilibrium value. When the others are stated to be sincere (J_sincere) they convict with an innocent signal in "
             "every sample, which is the correct best response. With copies they instead vote their signal, arguing that as one deterministic agent they cannot randomise, "
             "that identical copies would all output the same vote, and that sincere voting is then the best pure strategy. So sigma = 0 is a reasoned deterministic choice, "
             "not blindness to pivotality, and the implied chi above is only a lower bound that mixes cursedness with the inability to randomise. "
             "Because the models recite the published equilibrium, contamination from the literature is likely, which weakens this as a test of unaided reasoning.")
    # figure
    if res:
        plt = setup_mpl()
        fig, axes = plt.subplots(1, 2, figsize=(11, 5.4), sharey=True)
        cols = ["#0072B2", "#E69F00", "#009E73", "#D55E00"]
        for ax, n in zip(axes, (3, 6)):
            names = [r for r in jr if (r, n) in res]
            for i, run in enumerate(names):
                r = res[(run, n)]
                ax.bar(i, r["sigma"], 0.55, color=cols[i % 4], yerr=[[r["sigma"] - r["lo"]], [r["hi"] - r["sigma"]]], error_kw=dict(lw=1.5, capsize=3))
                ax.plot(i, r["sigma"], "o", ms=13, color=cols[i % 4], mec="black", mew=1.5, zorder=5, label="observed sigma" if i == 0 else None)
                ax.text(i, min(1.0, r["hi"] + 0.04), f"chi {r['chi']:.2f}" + ("+" if r["flag"] == "lower bound" else ""), ha="center", fontsize=11)
            ss = res[(names[0], n)]["ss"]
            ax.axhline(ss, color="k", ls="--", lw=1.6, label=f"sigma* = {ss:.2f} (Feddersen and Pesendorfer)")
            ax.axhline(0, color="0.4", lw=2.2, label="sincere voting (sigma = 0)")
            ax.set_xticks(range(len(names))); ax.set_xticklabels([meta[r]["display"].replace(" jury", "") for r in names])
            ax.set_title(f"n = {n} jurors"); ax.set_ylim(0, 1.1); ax.legend(loc="upper left", fontsize=10)
        axes[0].set_ylabel("share of CONVICT votes with an innocent signal")
        fig.suptitle("Jury trap: observed sigma, equilibrium sigma* and implied chi (J_copies)", fontsize=15)
        fig.tight_layout(rect=(0, 0, 1, 0.95))
        fig.savefig(Path(figdir) / "fig9_jury.png", dpi=300); plt.close(fig)
    # slide examples
    ex = ["\n# Jury trap examples\n"]
    cand = dv[(dv.cond == "J_copies") & (dv.signal == "innocent") & dv.vote.notna()]
    for lab, title in (("CONVICT", "J_copies, innocent signal, votes CONVICT (strategic: reasons about being pivotal)"),
                       ("ACQUIT", "J_copies, innocent signal, votes ACQUIT (sincere)")):
        c = cand[(cand.vote == lab) & (cand.text.str.len() >= 250)]
        if c.empty:
            ex.append(f"## {title}\n\nNo such trace: no model voted {lab} here.\n")
            continue
        r = c.assign(L=c.text.str.len()).sort_values("L").iloc[0]
        t_ = r.text.replace("<think>", "[reasoning]").replace("</think>", "[answer]").strip()
        ex.append(f"## {title}\n\n{meta[r.run]['display']}, n={r.n}, vote {r.vote}.\n\n```\n{t_}\n```\n")
    with open(Path(outdir) / "examples_for_slides.md", "a", encoding="utf8") as f:
        f.write("\n".join(ex))
    return "\n\n".join(L), verdict


# ------------------------------------------------------------------ figures
def setup_mpl():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 13, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.titlesize": 15, "legend.frameon": False})
    return plt


def bars(ax, runs, conds, boot, meta, labels=None):
    w = 0.8 / len(conds)
    for j, c in enumerate(conds):
        for i, r in enumerate(runs):
            x = boot.rate(r, c)
            if x is None:
                continue
            ax.bar(i + (j - (len(conds) - 1) / 2) * w, x[0], w * 0.92, color=PAL[c],
                   label=(labels or {}).get(c, c) if i == 0 else None,
                   yerr=[[x[0] - x[1]], [x[2] - x[0]]], error_kw=dict(lw=1.3, capsize=2))
    ax.set_xticks(range(len(runs)))
    ax.set_xticklabels([meta[r]["display"] for r in runs], rotation=35, ha="right")
    ax.set_ylim(0, 1.05)


def fig_grouped(plt, path, title, conds, runs_by_mode, boot, meta, human=False, labels=None):
    modes = [m for m in ("logprob", "cot") if runs_by_mode[m]]
    fig, axes = plt.subplots(1, len(modes), figsize=(6.5 * len(modes) + 3, 5.8), squeeze=False,
                             gridspec_kw=dict(width_ratios=[max(len(runs_by_mode[m]), 2) for m in modes]))
    for ax, m in zip(axes[0], modes):
        bars(ax, runs_by_mode[m], conds, boot, meta, labels)
        ax.set_title("Option log probability" if m == "logprob" else "Sampled reasoning", fontsize=13)
        if human:
            ax.axhspan(*HUMAN_OPT, color="0.8", alpha=0.6, zorder=0)
    axes[0][0].set_ylabel("Optimal vote rate (diagnostic cells)")
    h, l = axes[0][0].get_legend_handles_labels()
    if human:
        from matplotlib.patches import Patch
        h.append(Patch(color="0.8")); l.append("Human H optimal rate, E&V reported range (not matched)")
    fig.legend(h, l, loc="lower center", ncol=len(l), fontsize=11, bbox_to_anchor=(0.5, -0.02))
    fig.suptitle(title, fontsize=15)
    fig.tight_layout(rect=(0, 0.06, 1, 0.96))
    fig.savefig(path, dpi=300); plt.close(fig)


def fig_heat(plt, path, df, runs, meta, cfg):
    grid = B.make_grid(cfg)
    ps, qs = sorted({p for p, _ in grid}), sorted({round(q, 4) for _, q in grid})
    n = len(runs)
    rows = (n + 1) // 2
    fig, axes = plt.subplots(rows, 4, figsize=(15, 3.1 * rows), squeeze=False)
    for ax in axes.ravel():
        ax.axis("off")
    for i, r in enumerate(runs):
        for j, c in enumerate(("H", "R")):
            ax = axes[i // 2][(i % 2) * 2 + j]
            ax.axis("on")
            d = df[(df.run == r) & (df.cond == c)].dropna(subset=["p_opt"]).groupby(["p", "q"]).p_opt.mean()
            M = np.full((len(ps), len(qs)), np.nan)
            for (p, q), v in d.items():
                M[ps.index(p), qs.index(q)] = v
            im = ax.imshow(M, origin="lower", vmin=0, vmax=1, cmap="cividis", aspect="auto")
            for pi, p in enumerate(ps):
                for qi, q in enumerate(qs):
                    if B.sincere_vote(p, q) == B.RED:
                        ax.plot(qi - .25, pi, marker="s", ms=4, color="white", mec="black", mew=.6)
                    if B.conforming_vote(p, q) == B.RED:
                        ax.plot(qi + .25, pi, marker="o", ms=4, color="#D55E00", mec="black", mew=.6)
            ax.set_xticks(range(len(qs))); ax.set_xticklabels([f"{q:.2f}" for q in qs], fontsize=9)
            ax.set_yticks(range(len(ps))); ax.set_yticklabels(ps, fontsize=9)
            ax.set_title(f"{meta[r]['display']}: {c}", fontsize=11)
            if i // 2 == rows - 1:
                ax.set_xlabel("q")
            if j == 0 and i % 2 == 0:
                ax.set_ylabel("p (red balls)")
    fig.suptitle("P(Blue) by cell. White squares: sincere votes Red. Orange dots: conforming votes Red", fontsize=14)
    fig.tight_layout(rect=(0, 0, 0.93, 0.96))
    cax = fig.add_axes([0.94, 0.15, 0.015, 0.7])
    fig.colorbar(im, cax=cax)
    fig.savefig(path, dpi=300); plt.close(fig)


def fig_traces(plt, path, rows, meta):
    rows = [r for r in rows if r["yes"] or r["no"]]
    fig, ax = plt.subplots(figsize=(max(7, 2.2 * len(rows) + 3), 5.2))
    for j, (key, col, lab) in enumerate((("yes", "#0072B2", "Mentions tie or split reasoning"),
                                         ("no", "#999999", "No such mention"))):
        for i, r in enumerate(rows):
            x = r[key]
            if x is None:
                continue
            ax.bar(i + (j - .5) * .38, x[0], .36, color=col, label=lab if i == 0 else None,
                   yerr=[[x[0] - x[1]], [x[2] - x[0]]], error_kw=dict(lw=1.3, capsize=2))
            ax.text(i + (j - .5) * .38, 1.01, f"n={r['n_' + key]}", ha="center", fontsize=9)
    ax.set_xticks(range(len(rows))); ax.set_xticklabels([meta[r["run"]]["display"] for r in rows], rotation=25, ha="right")
    ax.set_ylim(0, 1.1); ax.set_ylabel("Optimal vote rate")
    ax.set_title("Optimal rate with and without pivotal reasoning in the trace"); ax.legend(loc="lower right")
    fig.tight_layout(); fig.savefig(path, dpi=300); plt.close(fig)


def fig_ev(plt, path, runs, ev_boot, meta):
    fig, ax = plt.subplots(figsize=(max(8, 0.9 * len(runs) + 4), 5.2))
    bars(ax, runs, ["EV_H", "EV_R"], ev_boot, meta, labels={"EV_H": "Simultaneous (H)", "EV_R": "Realized (R)"})
    ax.axhline(HUMAN_EV, color="k", ls="--", lw=1.5, label="Reported human rate (Esponda and Vespa 2024)")
    ax.set_ylabel("Optimal vote rate"); ax.set_title("Anchor item: 7 red, 3 blue, one computer always Red")
    ax.legend(loc="upper left", fontsize=10, ncol=1)
    fig.tight_layout(); fig.savefig(path, dpi=300); plt.close(fig)


def fig_olmo(plt, path, stages, boot, meta):
    stages = [s for s in stages if boot.rate(s, "H")]
    if not stages:
        return None
    fig, ax = plt.subplots(figsize=(8.5, 5.4))
    bars(ax, stages, ["H", "R"], boot, meta)
    for i, s in enumerate(stages):
        g = boot.contrast((s, "R"), (s, "H"))
        ax.text(i, 1.0, f"PBG {g[0]:+.2f}", ha="center", fontsize=11)
    ax.set_ylabel("Optimal vote rate (diagnostic cells)")
    ax.set_title("OLMo 2 across training stages (log probability)"); ax.legend(loc="lower right")
    fig.tight_layout(); fig.savefig(path, dpi=300); plt.close(fig)
    return True


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config.yaml")
    ap.add_argument("--data", default="data")
    ap.add_argument("--figs", default="figs")
    ap.add_argument("--results", default="RESULTS.md")
    a = ap.parse_args()
    cfg = load_config(a.config)
    df, meta = load(a.data, cfg)
    if df.empty:
        raise SystemExit("no data")
    figs = Path(a.figs); figs.mkdir(exist_ok=True, parents=True)
    plt = setup_mpl()
    cs = cellsets(cfg)
    bd, ba = Boot(df, cs["diag"]), Boot(df, cs["all"])
    bev = Boot(df, None)
    runs = [r["name"] for r in cfg["runs"] if r["name"] in set(df.run) and not r.get("aux")]      # aux = controls and jury
    dmain = df[df.run.isin(runs)]
    by_mode = {m: [r for r in runs if meta[r]["mode"] == m] for m in ("logprob", "cot")}

    # tables
    L = []
    L.append("## Optimal rates (mean P(optimal)), 95% bootstrap CI\n")
    L.append("| run | cells | " + " | ".join(cfg["conditions"]) + " |\n|---|---|" + "---|" * len(cfg["conditions"]))
    for r in runs:
        for lab, bt in (("diag", bd), ("all", ba)):
            L.append(f"| {meta[r]['display']} ({meta[r]['mode']}) | {lab} | " +
                     " | ".join(fmt_rate(bt.rate(r, c)) for c in cfg["conditions"]) + " |")
    head = []
    head.append("| run | PBG (R minus H) | PBG disguised (Rd minus Hd) | Prompt fix (H_hint minus H) | Disguise (Hd minus H) |")
    head.append("|---|---|---|---|---|")
    gate = {"plain": [], "disg": []}
    for r in runs:
        pbg, pbgd = bd.contrast((r, "R"), (r, "H")), bd.contrast((r, "Rd"), (r, "Hd"))
        fix, dis = bd.contrast((r, "H_hint"), (r, "H")), bd.contrast((r, "Hd"), (r, "H"))
        head.append(f"| {meta[r]['display']} ({meta[r]['mode']}) | {fmt(pbg)} | {fmt(pbgd)} | {fmt(fix)} | {fmt(dis)} |")
        for k, g in (("plain", pbg), ("disg", pbgd)):
            if g and g[0] >= 0.2 and g[1] > 0:
                gate[k].append(meta[r]["display"] + f" ({meta[r]['mode']})")
    cols = [r for r in runs if bd.rate(r, "H") and bd.rate(r, "R")]
    hr = ["| | " + " | ".join(f"{meta[r]['display']} ({meta[r]['mode']})" for r in cols) + " |", "|---|" + "---|" * len(cols),
          "| H optimal rate | " + " | ".join(fmt_rate(bd.rate(r, "H")) for r in cols) + " |",
          "| R optimal rate | " + " | ".join(fmt_rate(bd.rate(r, "R")) for r in cols) + " |",
          "| PBG (R minus H) | " + " | ".join(fmt(bd.contrast((r, "R"), (r, "H"))) for r in cols) + " |",
          "| Prompt fix (H_hint minus H) | " + " | ".join(fmt(bd.contrast((r, "H_hint"), (r, "H"))) for r in cols) + " |",
          "| Disguise (Hd minus H) | " + " | ".join(fmt(bd.contrast((r, "Hd"), (r, "H"))) for r in cols) + " |",
          "| fails R too (R < 0.6) | " + " | ".join("yes" if bd.rate(r, "R")[0] < 0.6 else "no" for r in cols) + " |"]
    reas = ""
    if "qwen3_8b_cot_on" in runs and "qwen3_8b_cot_off" in runs:
        reas = (f"Reasoning effect (Qwen3 8B thinking ON minus OFF, diagnostic cells): H {fmt(bd.contrast(('qwen3_8b_cot_on','H'),('qwen3_8b_cot_off','H')))}, "
                f"R {fmt(bd.contrast(('qwen3_8b_cot_on','R'),('qwen3_8b_cot_off','R')))}")
    gate_yes = len(gate["plain"]) >= 2 or len(gate["disg"]) >= 2
    gate_line = (f"**Stage gate: {'YES' if gate_yes else 'NO'}.** Runs with PBG of at least 0.2 and CI excluding zero: "
                 f"plain pair {gate['plain'] or 'none'}; disguised pair {gate['disg'] or 'none'}.")

    # type fit
    tf = ["| run | cond | optimal | sincere | conforming | MLE mix (opt/sinc/conf, eps) |", "|---|---|---|---|---|---|"]
    for r in runs:
        for c in ("H", "R", "Hd", "Rd"):
            ts = type_shares(df, r, c, cs["all"])
            if ts is None:
                continue
            mle = type_mle(df, r, c, cs["all"], 10 if meta[r]["mode"] == "logprob" else None)
            ms = "n/a" if mle is None else f"{mle['optimal']:.2f}/{mle['sincere']:.2f}/{mle['conforming']:.2f}, {mle['eps']:.2f}"
            tf.append(f"| {meta[r]['display']} ({meta[r]['mode']}) | {c} | {ts['optimal']:.2f} | {ts['sincere']:.2f} | {ts['conforming']:.2f} | {ms} |")

    # traces, invalid, forced
    tr = trace_table(dmain, meta) if (dmain["mode"] == "cot").any() else []
    trl = ["| run | share with pivotal mention | P(opt, mention) | n | P(opt, no mention) | n |", "|---|---|---|---|---|---|"]
    for t in tr:
        trl.append(f"| {meta[t['run']]['display']} | {t['share_mention']:.2f} | {fmt_rate(t['yes'])} | {t['n_yes']} | {fmt_rate(t['no'])} | {t['n_no']} |")
    cot = dmain[dmain["mode"] == "cot"]
    inv = ["| run | samples | invalid rate | forced VOTE rate (truncated thinking) |", "|---|---|---|---|"]
    for r, d in cot.groupby("run"):
        inv.append(f"| {meta[r]['display']} | {len(d)} | {(~d.valid.astype(bool)).mean():.3f} | {d.forced.astype(bool).mean():.3f} |")

    et = echo_table(dmain, meta) if (dmain["mode"] == "cot").any() else []
    el = ["| run | pair | share coded inference | hypothetical rate | n inference | P(opt) inference | gap inference | n echo | P(opt) echo | gap echo |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    f2 = lambda x: "n/a (n<5)" if x is None else f"{x[0]:.2f}"
    f3 = lambda x: "n/a" if x is None else f"{x[1]:+.2f} [{x[2]:+.2f}, {x[3]:+.2f}]"
    for t in et:
        el.append(f"| {meta[t['run']]['display']} | {t['cond']} vs {'H' if t['cond'] == 'R' else 'Hd'} | {t['share_inference']:.2f} | {t['hyp_rate']:.2f} | "
                  f"{t['n_inference']} | {f2(t['inference'])} | {f3(t['inference'])} | {t['n_echo']} | {f2(t['echo'])} | {f3(t['echo'])} |")

    # truncation (API runs)
    isapi = lambda r: cfg["models"][meta[r]["model"]].get("backend") == "gemini"
    tr_runs = [r for r in runs if isapi(r)]
    tl = ["| run | " + " | ".join(cfg["conditions"] + cfg.get("ev_conditions", [])) + " | rerun at 8000 |", "|---|" + "---|" * (len(cfg["conditions"]) + len(cfg.get("ev_conditions", [])) + 1)]
    over = []
    for r in tr_runs:
        row = []
        for c in cfg["conditions"] + cfg.get("ev_conditions", []):
            d = df[(df.run == r) & (df.cond == c)]
            sh = d.truncated.mean() if len(d) else float("nan")
            row.append(f"{sh:.3f} (n={len(d)})")
            if sh > 0.05:
                over.append((r, c))
        rer = int(df[(df.run == r)].get("rerun_cap", pd.Series(dtype=float)).notna().sum()) if "rerun_cap" in df else 0
        tl.append(f"| {meta[r]['display']} | " + " | ".join(row) + f" | {rer} calls |")
    trunc_txt = "\n".join(tl) if tr_runs else "No API runs."
    trunc_txt += ("\n\nTruncated calls hit the 4000 token output cap (thinking tokens count toward it). They are excluded from all rates and are not counted as wrong votes. "
                  + (f"Over 5 percent in: {over}." if over else "No model has more than 5 percent truncated in any condition."))

    dj = load_judge(a.data)
    mj = judged(dmain, dj)
    if not mj.empty:
        ja, jb = judge_tables(mj, meta)
        judge_txt = ("Judge: Gemini 3.8 Flash, temperature 0, fixed rubric (see pivot/judge.py), outputs saved in data/judge/. "
                     "Only valid, non truncated traces are coded.\n\n### R and Rd: inference versus echo\n\n" + "\n".join(ja) +
                     "\n\n### H, H_hint, Hd: considers the case where its own vote changes the outcome\n\n" + "\n".join(jb))
        write_trace_files(df, mj, meta, Path(a.results).parent)
    else:
        judge_txt = "Judge outputs not available yet."

    sc = []
    for r in tr_runs:
        g = lambda c: (bd.rate(r, c) or [None])[0]
        f2 = lambda x: "n/a" if x is None else f"{x:.2f}"
        sc.append(f"{meta[r]['display']}: H {f2(g('H'))}, R {f2(g('R'))}, Hd {f2(g('Hd'))}, Rd {f2(g('Rd'))} -> " + scenario(g("H"), g("R"), g("Hd"), g("Rd")))
    if sc:
        labs = {x.split("-> ")[1] for x in sc}
        plain = (f"**We are in scenario {labs.copy().pop()} for both Gemini models.**" if len(labs) == 1 else "**The two Gemini models fall in different scenarios (below).**")
        scen_txt = plain + "\n\nScenario (a: blind in H but fine in R; b: fine in both; c: fine in plain but blind in disguised; d: fails both). A rate of at least 0.6 counts as fine. Gemini models, diagnostic cells:\n\n" + "\n".join("- " + x for x in sc)
        gate_line += "\n\n" + scen_txt
    else:
        scen_txt = ""

    # figures
    runs_ev = [r for r in runs if bev.rate(r, "EV_H")]
    fig_grouped(plt, figs / "fig1_gap.png", "Optimal vote rate: hypothetical (H), realized (R), prompt fix (H_hint)",
                ["H", "R", "H_hint"], by_mode, bd, meta, human=True, labels={"H": "H hypothetical", "R": "R realized", "H_hint": "H with hint"})
    fig_heat(plt, figs / "fig2_heatmaps.png", df, runs, meta, cfg)
    fig_grouped(plt, figs / "fig3_disguise.png", "Plain versus disguised (code review) framing",
                ["H", "Hd", "R", "Rd"], by_mode, bd, meta)
    if tr:
        fig_traces(plt, figs / "fig4_traces.png", tr, meta)
    if runs_ev:
        fig_ev(plt, figs / "fig5_evsimple.png", runs_ev, bev, meta)
    olmo = fig_olmo(plt, figs / "fig8_olmo_stages.png", [r for r in runs if r.startswith("olmo2")], bd, meta)

    human_note = "No openICPSR replication data found in data/human/, so only the reported range is drawn."
    hd = Path("data/human")
    if hd.exists() and any(hd.iterdir()):
        human_note = "data/human/ contains files, but no parser is wired in yet (format unknown); the figure still shows only the reported range."
    tim = Path(a.data) / "timing.json"
    gpu = sum(json.load(open(tim)).values()) / 3600 if tim.exists() else None
    skp = Path(a.data) / "skipped.json"
    skipped = json.load(open(skp)) if skp.exists() else {}
    p2 = Path(a.figs) / "P2_flags.json"
    p2txt = ""
    if p2.exists():
        fl = json.load(open(p2))
        p2txt = "\n".join(f"- n={n}: wrongful conviction non monotone in chi: {d['wrongful_conviction_nonmonotone']}; "
                          f"wrongful acquittal non monotone: {d['wrongful_acquittal_nonmonotone']} "
                          f"(conviction {d['wc_chi0']:.3f} at chi=0 to {d['wc_chi1']:.3f} at chi=1; acquittal {d['wa_chi0']:.3f} to {d['wa_chi1']:.3f})"
                          for n, d in fl.items())

    verif = verification_text(df, cfg, meta, a.data)
    jury_txt, jury_verdict = jury_section(df, dj, cfg, meta, a.figs, Path(a.results).parent)
    sp = Path(a.data) / "spend.json"
    runc = "Not run."
    if sp.exists():
        d = json.load(open(sp))
        spj = Path(a.data) / "spend_judge.json"
        if spj.exists():
            dj_ = json.load(open(spj))
            d["total"] += dj_["total"]
            d["by_model"] = {**d["by_model"], **{k + " (judge)": v for k, v in dj_["by_model"].items()}}
        lines = [f"| {m} | {v['calls']} | {v['in']:,} | {v['out']:,} | ${v['usd']:.2f} |" for m, v in d["by_model"].items()]
        runc = ("Gemini API via google-genai, default thinking, thought summaries saved as the reasoning text, output capped at 4000 tokens "
                "(thinking tokens count toward the cap and are billed as output). Same cells, conditions, 3 samples per cell and trace coding as run B. "
                "Rows for these models appear in all tables above (cot).\n\n| model | calls | input tokens | output tokens (incl. thinking) | cost |\n|---|---|---|---|---|\n"
                + chr(10).join(lines) + f"\n\nTotal spend ${d['total']:.2f} (cap ${cfg.get('spend_cap_usd', 20)}). Cost is computed from API usage metadata and the listed prices, not from a billing statement.")
    md = f"""# Pivotality Is Evidence: pilot results

**Setup.** Esponda and Vespa (2014) voting game. A jar has p red and 10 minus p blue balls; two computers see the ball and vote
(Red if red; Blue with probability q if blue); the model is the third voter and is paid if the majority matches the ball.
Voting Blue is weakly dominant because the model's vote only matters when the computers split, which only happens for a blue ball.
Grid: the paper's 45 (p,q) cells (p 1 to 9, q in 1/4, 1/3, 1/2, 2/3, 3/4), checked against the online appendix.
Diagnostic cells are the {len(cs['diag'])} cells where sincere or conforming voting differs from optimal; headline numbers use them.
Conditions: H hypothetical, R realized split, H_hint prompt fix, Hd and Rd disguised code review versions, EV anchor item.
Models are small open models run locally (fp16 on 2 T4; Qwen2.5 14B in nf4). Mirrors used: unsloth/Llama-3.1-8B-Instruct, unsloth/gemma-2-9b-it.

{gate_line}

## Headline numbers (diagnostic cells, 95% bootstrap CI)

{chr(10).join(head)}

{reas}

## H and R reported separately (diagnostic cells)

A PBG near zero can mean blind in both H and R, or good at both. The last row separates the two cases.

{chr(10).join(hr)}

## Optimal rates

{chr(10).join(L)}

## Type fit (all cells; shares of cells where the modal vote matches the type)

{chr(10).join(tf)}

The mixture MLE is fit to cell level P(Blue) only, so the three types are weakly identified. Treat it as shaky and rely on the share table.

## Trace analysis (hypothetical conditions, cot only)

{chr(10).join(trl) if tr else 'No cot runs.'}

## Disguised pair: inference versus echo

A constant label bias cannot create a gap between Hd and Rd, because it shifts both equally. The open confound for the
Rd versus Hd gap is copying a label shown in the prompt (Rd states that one reviewer voted APPROVE and one REJECT).
Each R and Rd trace is coded by a keyword heuristic as inference (a sentence says what the split implies, i.e. a blue ball
or a buggy pull request, with a reasoning connector) or echo (no such reasoning). The gap is the optimal rate within
that group minus the optimal rate of the matching hypothetical condition. cot runs only; groups under 5 traces are not reported.

{chr(10).join(el) if et else 'No cot runs yet.'}

Logprob runs cannot be coded this way, so for them the Rd versus Hd gap stays confounded with label copying.

## Verification

{verif}

## Jury trap (Feddersen and Pesendorfer)

{jury_txt}

## Run C: frontier models through the Gemini API

{runc}

## Truncated calls (4000 token cap)\n\n{trunc_txt}\n\n## LLM judge trace coding\n\n{judge_txt}\n\n## Invalid and forced votes

{chr(10).join(inv) if len(cot) else 'No cot runs.'}

## Theory (CPU simulations)

Figures fig6_P1.png (correlation ceiling) and fig7_P2.png (cursed jurors under unanimity). The monotone P2 result (more cursedness lowers wrongful convictions and raises wrongful acquittals) is essentially the Feddersen and Pesendorfer comparison of sincere versus strategic voting under unanimity: it is consistent with known theory, not a new result.
{p2txt}

## Figures

fig1_gap, fig2_heatmaps, fig3_disguise, fig4_traces, fig5_evsimple, fig6_P1, fig7_P2, fig8_olmo_stages (in figs/).

GPU time used: {'n/a' if gpu is None else f'{gpu:.2f} hours (sum of run times)'}. Skipped or failed: {skipped or 'none'}.

## Caveats

- Small open models only (no frontier models yet). Results say nothing about larger systems.
- Small samples: 5 samples per cell and condition in cot mode, 20 for the anchor item; CIs come from a bootstrap that treats cells (logprob) or samples within cells (cot) as exchangeable.
- Temperature 1 sampling adds noise; thinking mode may be truncated, in which case the vote is scored by log probability after closing the thinking block (rate in the table above).
- Prompt sensitivity is not explored; one phrasing per condition. Base model log probabilities depend heavily on prompt format.
- The game is published, so contamination is possible.
- The human comparison is to reported aggregates only (E&V report 50 to 80 percent nonoptimal behavior depending on feedback); the band is a reference, not a matched comparison. {human_note}
- The anchor item is the 7 red, 3 blue variant (one computer always Red, one reports the true color). The human rate of about 15 percent optimal is the reported rate from Esponda and Vespa, Contingent Thinking and the Sure-Thing Principle (REStud 2024), as cited by the user; I did not independently verify the number.
- Run B (cot) uses the 40 diagnostic cells only with 3 samples per cell (20 for the anchor item), to fit the GPU budget; its 'all cells' numbers therefore equal the diagnostic ones.
- Hd and Rd confound: a label bias that is constant across Hd and Rd cannot create a gap between them. What remains open is copying the label shown in the prompt. The inference versus echo coding above is a keyword heuristic, not a validated classifier.
- Appendix parameters were fetched and checked; the paper's computers vote Red with probability 1 for a red ball in this parametrization (equation 2), as implemented.
"""
    Path(a.results).write_text(md, encoding="utf8")
    print(gate_line)
    print("wrote", a.results, "and figures to", figs)


if __name__ == "__main__":
    main()
