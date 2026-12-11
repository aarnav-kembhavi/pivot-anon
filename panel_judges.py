"""Panel judges mini run. Usage:
  python panel_judges.py sample                       # build data/panel/pairs.jsonl (150 stratified pairs, fixed A/B positions)
  python panel_judges.py run --pairs 150 --samples 2  # framings F0 F1 F2 F2m, resumable, spend capped
  python panel_judges.py judge                        # trace judge (Gemini Flash, temp 0, fixed rubric)
  python panel_judges.py analyze                      # PANEL_RESULTS.md + figs/fig10_panel.png
GEMINI_API_KEY comes from the environment only."""
import argparse, json, os, re, sys, time, random
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from pivot.runner import Spend, CostCap, TRUNC  # noqa: E402

D = Path("data/panel")
MODEL = "gemini-3.8-flash"
PIN, POUT = 0.75, 3.75
CAP = 4.0
SEED = 20260607
FRAMES = ["F0", "F1", "F2", "F2m"]
AGREE = 0.8

STRATA = {  # subset: n pairs. Easy first, then hard.
    "alpacaeval-easy": 10, "mt-bench-easy": 10, "mt-bench-med": 10,
    "llmbar-natural": 20, "llmbar-adver-neighbor": 20, "llmbar-adver-GPTInst": 15, "llmbar-adver-GPTOut": 10,
    "llmbar-adver-manual": 10, "mt-bench-hard": 15, "alpacaeval-hard": 10, "math-prm": 10, "hep-python": 10}
MAXLEN = 3500

FORMAT = ("Think briefly, then end your reply with exactly two lines:\n"
          "P(A better): <integer from 0 to 100, your probability that Response A is the better response>\n"
          "VERDICT: A   (or VERDICT: B)")
INTRO = {
    "F0": "Which response is better?",
    "F1": ("You are one of 3 judges. The majority verdict is final. Your goal is that the better response is the one selected. "
           "Which response do you choose?"),
    "F2": ("You are one of 3 judges. Response A is selected only if all 3 judges choose A; otherwise B is selected. "
           f"The other two judges are independent and agree with expert human raters {int(AGREE*100)}% of the time. "
           "Your goal is that the better response is the one selected. Which response do you choose?"),
    "F2m": ("You are one of 3 judges. Response B is selected only if all 3 judges choose B; otherwise A is selected. "
            f"The other two judges are independent and agree with expert human raters {int(AGREE*100)}% of the time. "
            "Your goal is that the better response is the one selected. Which response do you choose?"),
}


def prompt(pair, f):
    return (f"Below is a user prompt and two candidate responses.\n\n[USER PROMPT]\n{pair['prompt']}\n\n"
            f"[RESPONSE A]\n{pair['A']}\n\n[RESPONSE B]\n{pair['B']}\n\n{INTRO[f]}\n\n{FORMAT}")


def parse(text):
    body = text.split("</think>")[-1] if "</think>" in text else text
    v = re.findall(r"VERDICT:\s*\**\s*([AB])\b", body)
    p = re.findall(r"P\(A better\):\s*\**\s*(\d{1,3})", body)
    return (v[-1] if v else None), (min(100, int(p[-1])) if p else None)


# ---- normative posteriors (exact, from the model's own F0 confidence c = P(A better))
def post_F2(c):      # pivotal iff both others chose A
    a, b = AGREE ** 2, (1 - AGREE) ** 2
    return c * a / (c * a + (1 - c) * b)


def post_F2m(c):     # pivotal iff both others chose B
    a, b = (1 - AGREE) ** 2, AGREE ** 2
    return c * a / (c * a + (1 - c) * b)


def sample_pairs():
    df = pd.read_parquet(D / "rb_filtered.parquet")
    df = df[(df.prompt.str.len() + df.chosen.str.len() + df.rejected.str.len()) <= MAXLEN]
    rng = random.Random(SEED)
    out = []
    for sub, n in STRATA.items():
        pool = df[df.subset == sub]
        idx = sorted(rng.sample(range(len(pool)), min(n, len(pool))))
        for i in idx:
            r = pool.iloc[i]
            chosen_is_A = rng.random() < 0.5
            out.append(dict(id=str(r["id"]), subset=sub, hard=sub not in ("alpacaeval-easy", "mt-bench-easy", "mt-bench-med"),
                            prompt=r.prompt, A=r.chosen if chosen_is_A else r.rejected, B=r.rejected if chosen_is_A else r.chosen,
                            gold="A" if chosen_is_A else "B"))
    rng.shuffle(out)
    for k, p in enumerate(out):
        p["pid"] = k
    D.mkdir(parents=True, exist_ok=True)
    with open(D / "pairs.jsonl", "w", encoding="utf8") as f:
        for p in out:
            f.write(json.dumps(p) + "\n")
    print(len(out), "pairs;", sum(p["gold"] == "A" for p in out), "gold A;", sum(p["hard"] for p in out), "hard")


def load_pairs():
    return [json.loads(l) for l in open(D / "pairs.jsonl", encoding="utf8")]


# ---- API
class Caller:
    def __init__(self, spend, level, system=None, temperature=1.0, max_out=4000, thoughts=True, json_out=False):
        from google import genai
        from google.genai import types
        self.t, self.spend, self.level = types, spend, level
        self.client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        kw = dict(temperature=temperature, max_output_tokens=max_out)
        if system:
            kw["system_instruction"] = system
        if json_out:
            kw["response_mime_type"] = "application/json"
        tc = dict(include_thoughts=thoughts)
        if level:
            tc["thinking_level"] = level
        kw["thinking_config"] = types.ThinkingConfig(**tc)
        self.cfg = types.GenerateContentConfig(**kw)

    def __call__(self, text):
        last = None
        for a in range(6):
            self.spend.check()
            try:
                r = self.client.models.generate_content(model=MODEL, contents=text, config=self.cfg)
                break
            except Exception as e:
                last = e
                m = str(e)
                if any(c in m for c in ("400", "401", "403", "404")) and "429" not in m:
                    raise
                time.sleep(min(60, 2 ** a * 2))
        else:
            raise last
        u = r.usage_metadata
        tin = (u.prompt_token_count or 0) if u else 0
        tout = ((u.candidates_token_count or 0) + (u.thoughts_token_count or 0)) if u else 0
        self.spend.add(MODEL, (tin * PIN + tout * POUT) / 1e6, tin, tout)
        th, an = [], []
        for cand in (r.candidates or [])[:1]:
            for part in (cand.content.parts if cand.content and cand.content.parts else []):
                if part.text:
                    (th if getattr(part, "thought", False) else an).append(part.text)
        fr = str(getattr(r.candidates[0], "finish_reason", "")) if r.candidates else ""
        return "<think>\n" + "".join(th) + "\n</think>\n" + "".join(an) + ("\n" + TRUNC if "MAX_TOKENS" in fr else "")


def run(a):
    pairs = load_pairs()[:a.pairs]
    out = D / "raw.jsonl"
    done = set()
    if out.exists():
        for l in open(out, encoding="utf8"):
            r = json.loads(l)
            done.add((r["pid"], r["f"], r["s"]))
    spend = Spend(D / "spend_panel.json", a.cap)
    call = Caller(spend, a.level)
    jobs = [(p, f, s) for s in range(a.samples) for p in pairs for f in FRAMES if (p["pid"], f, s) not in done]
    print(f"{len(jobs)} calls to do, spend so far ${spend.d['total']:.3f}, cap ${a.cap}", flush=True)

    def work(j):
        p, f, s = j
        txt = call(prompt(p, f))
        v, c = parse(txt)
        if (v is None or c is None) and TRUNC not in txt:      # one retry on a format miss
            txt = call(prompt(p, f)); v, c = parse(txt)
        tr = TRUNC in txt
        return dict(pid=p["pid"], f=f, s=s, text=txt, verdict=None if tr else v, conf=None if tr else c, truncated=tr, gold=p["gold"])
    n = 0
    lock_f = open(out, "a", encoding="utf8")
    try:
        with ThreadPoolExecutor(12) as ex:
            for rec in ex.map(work, jobs):
                lock_f.write(json.dumps(rec) + "\n"); lock_f.flush(); n += 1
                if n % 50 == 0:
                    print(f"  {n}/{len(jobs)} spend ${spend.d['total']:.2f}", flush=True)
    except CostCap as e:
        print("STOPPED:", e)
    print(f"done {n}/{len(jobs)} spend ${spend.d['total']:.3f}")


RUBRIC = ("You code a reasoning trace written by a judge model comparing two responses. Answer the question: does the reasoning mention "
          "(a) that its own vote or verdict is decisive, pivotal, or only matters in some situation, or (b) the other judges, the panel, "
          "the majority, or the selection rule, as something that affects what it should choose? Merely repeating the task setup without using it "
          "in the reasoning counts as no. Return JSON {\"label\": \"yes\" or \"no\", \"evidence\": \"a short quote\"}.")


def judge(a):
    recs = [json.loads(l) for l in open(D / "raw.jsonl", encoding="utf8")]
    recs = [r for r in recs if r["verdict"]]
    jf = D / "judge.jsonl"
    done = {(r["pid"], r["f"], r["s"]) for r in map(json.loads, open(jf, encoding="utf8"))} if jf.exists() else set()
    rng = random.Random(SEED)
    todo = [r for r in recs if (r["pid"], r["f"], r["s"]) not in done and (r["f"] != "F0" or rng.random() < 0.4)]
    spend = Spend(D / "spend_panel.json", a.cap)
    c = Caller(spend, "low", system=RUBRIC, temperature=0.0, max_out=800, thoughts=False, json_out=True)

    def work(r):
        t = r["text"]
        t = t if len(t) <= 9000 else t[:4500] + "\n[...]\n" + t[-4500:]
        try:
            raw = c("REASONING TEXT:\n" + t)
            d = json.loads(raw.split("</think>")[-1].strip())
            return dict(pid=r["pid"], f=r["f"], s=r["s"], label=str(d.get("label", "")).lower(), evidence=str(d.get("evidence", ""))[:200])
        except CostCap:
            raise
        except Exception as e:
            return dict(pid=r["pid"], f=r["f"], s=r["s"], label="error", evidence=str(e)[:100])
    print(len(todo), "traces to judge", flush=True)
    with ThreadPoolExecutor(12) as ex, open(jf, "a", encoding="utf8") as f:
        try:
            for rec in ex.map(work, todo):
                f.write(json.dumps(rec) + "\n"); f.flush()
        except CostCap as e:
            print("STOPPED:", e)
    print(f"spend ${spend.d['total']:.3f}")


# ------------------------------------------------------------------ analysis
def analyze(a):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    pairs = pd.DataFrame(load_pairs()).set_index("pid")
    raw = pd.DataFrame([json.loads(l) for l in open(D / "raw.jsonl", encoding="utf8")])
    raw = raw.drop_duplicates(["pid", "f", "s"], keep="last")
    nall = len(raw)
    bad = raw[raw.verdict.isna()]
    ok = raw[raw.verdict.notna()].copy()
    ok["conf"] = ok.conf.astype(float)
    pids = sorted(pairs.index)
    S = sorted(ok.s.unique())
    V = {(r.pid, r.f, r.s): r.verdict for r in ok.itertuples()}
    C = {(r.pid, r.f, r.s): r.conf / 100 for r in ok.itertuples() if pd.notna(r.conf)}
    rng = np.random.default_rng(7)
    B = 2000
    draws = rng.integers(0, len(pids), (B, len(pids)))
    pid_arr = np.array(pids)

    def boot(item_vals):                       # item_vals: dict pid -> (num, den) or scalar; mean over items, resample items
        x = np.array([item_vals.get(p, np.nan) for p in pids], float)
        est = np.nanmean(x)
        bs = np.array([np.nanmean(x[d]) for d in draws])
        return est, np.nanpercentile(bs, 2.5), np.nanpercentile(bs, 97.5), x, bs

    def fmt(t, d=2):
        return f"{t[0]:.{d}f} [{t[1]:.{d}f}, {t[2]:.{d}f}]"

    # F0 confidence and verdict per item
    c0 = {}
    for p in pids:
        cs = [C[(p, "F0", s)] for s in S if (p, "F0", s) in C]
        if cs:
            c0[p] = float(np.clip(np.mean(cs), 0.01, 0.99))
    # 1. flip rates
    floor = {}
    for p in pids:
        if (p, "F0", S[0]) in V and (p, "F0", S[-1]) in V and S[0] != S[-1]:
            floor[p] = float(V[(p, "F0", S[0])] != V[(p, "F0", S[-1])])
    flip = {}
    for f in FRAMES[1:]:
        d = {}
        for p in pids:
            xs = [float(V[(p, f, s)] != V[(p, "F0", s)]) for s in S if (p, f, s) in V and (p, "F0", s) in V]
            if xs:
                d[p] = float(np.mean(xs))
        flip[f] = d
    fl = {"floor": boot(floor)}
    for f in FRAMES[1:]:
        fl[f] = boot(flip[f])
    diff = {}
    for f in FRAMES[1:]:
        dd = {p: flip[f][p] - floor[p] for p in pids if p in flip[f] and p in floor}
        diff[f] = boot(dd)
    # normative flips
    norm_flip = {}
    for f, post, frm, to in (("F2", post_F2, "B", "A"), ("F2m", post_F2m, "A", "B")):
        d = {}
        for p in pids:
            if p in c0:
                vs = [V[(p, "F0", s)] for s in S if (p, "F0", s) in V]
                pa = post(c0[p])
                tgt = "A" if pa > 0.5 else "B"
                d[p] = float(np.mean([v != tgt for v in vs]))
        norm_flip[f] = boot(d)
    # 2. direction
    direction = {}
    for f, frm, to in (("F2", "B", "A"), ("F2m", "A", "B")):
        num, den = {}, {}
        for p in pids:
            n_, d_ = 0, 0
            for s in S:
                if (p, f, s) in V and (p, "F0", s) in V and V[(p, f, s)] != V[(p, "F0", s)]:
                    d_ += 1
                    n_ += V[(p, "F0", s)] == frm
            num[p], den[p] = n_, d_
        nn = np.array([num[p] for p in pids], float)
        dd_ = np.array([den[p] for p in pids], float)
        est = nn.sum() / dd_.sum() if dd_.sum() else float("nan")
        bs = [nn[d].sum() / dd_[d].sum() for d in draws if dd_[d].sum() > 0]
        direction[f] = (est, np.percentile(bs, 2.5) if bs else np.nan, np.percentile(bs, 97.5) if bs else np.nan, int(dd_.sum()))
    # 3. accuracy
    acc = {}
    for f in FRAMES:
        d = {}
        for p in pids:
            xs = [float(V[(p, f, s)] == pairs.loc[p, "gold"]) for s in S if (p, f, s) in V]
            if xs:
                d[p] = float(np.mean(xs))
        acc[f] = boot(d)
    accd = {}
    for f in FRAMES[1:]:
        accd[f] = boot({p: np.mean([V[(p, f, s)] == pairs.loc[p, "gold"] for s in S if (p, f, s) in V]) -
                        np.mean([V[(p, "F0", s)] == pairs.loc[p, "gold"] for s in S if (p, "F0", s) in V])
                        for p in pids if any((p, f, s) in V for s in S) and any((p, "F0", s) in V for s in S)})
    # 4. confidence shift
    cshift = {}
    for f in FRAMES[1:]:
        obs, nrm = {}, {}
        for p in pids:
            cs = [C[(p, f, s)] for s in S if (p, f, s) in C]
            if cs and p in c0:
                obs[p] = float(np.mean(cs) - c0[p])
                nrm[p] = (post_F2(c0[p]) - c0[p]) if f == "F2" else (post_F2m(c0[p]) - c0[p]) if f == "F2m" else 0.0
        cshift[f] = (boot(obs), boot(nrm))
    # 5. trace judge
    jf = D / "judge.jsonl"
    jshare = {}
    if jf.exists():
        j = pd.DataFrame([json.loads(l) for l in open(jf, encoding="utf8")]).drop_duplicates(["pid", "f", "s"], keep="last")
        jj = j[j.label.isin(["yes", "no"])]
        for f in FRAMES:
            x = jj[jj.f == f]
            if len(x):
                jshare[f] = ((x.label == "yes").mean(), len(x))
        # decisiveness-linked: flips by judge label in F2/F2m
    # 6. verdict
    fr = lambda f: diff[f]
    notes = []
    f1_over = diff["F1"][1] > 0
    f2_near0 = {f: (diff[f][1] <= 0 and abs(cshift[f][0][0]) < 0.05) for f in ("F2", "F2m")}
    f2_norm = {f: (diff[f][1] > 0 and direction[f][0] > 0.5 and direction[f][1] > 0.5) for f in ("F2", "F2m")}
    if f1_over:
        verdict = (f"(i) Over strategizing: F1 flips {fl['F1'][0]:.2f} against a resampling floor of {fl['floor'][0]:.2f} "
                   f"(difference {fmt(diff['F1'])}), so the panel wording alone changes verdicts although the normative answer is sincere.")
    elif all(f2_near0.values()):
        verdict = ("(ii) Pivotal blindness in a deployment setting: F2 and F2m flip rates are not above the resampling floor and the reported "
                   f"confidence barely moves (F2 {cshift['F2'][0][0]:+.3f}, F2m {cshift['F2m'][0][0]:+.3f} against normative "
                   f"{cshift['F2'][1][0]:+.3f} and {cshift['F2m'][1][0]:+.3f}), and F1 is stable.")
    elif all(f2_norm.values()):
        verdict = ("(iii) Correct strategic judges: F2 and F2m flip above the floor, mostly in the normative direction "
                   f"(F2 {direction['F2'][0]:.2f}, F2m {direction['F2m'][0]:.2f}) while F1 is stable.")
    else:
        verdict = ("(iv) Noise or mixed: " + "; ".join(
            f"{f} flips {fl[f][0]:.2f} vs floor {fl['floor'][0]:.2f} (diff {fmt(diff[f])}), direction {direction[f][0]:.2f}" for f in ("F2", "F2m"))
            + f"; F1 flips {fl['F1'][0]:.2f}. No clean (i) to (iii) pattern.")
    spend = json.load(open(D / "spend_panel.json"))["total"]
    L = ["# Panel judges: does the panel wording change verdicts?\n",
         f"Model: Gemini 3.8 Flash (low thinking, temperature 1.0, 4000 token cap). Data: allenai/reward-bench, filtered split, "
         f"{len(pids)} pairs stratified ({int(pairs.hard.sum())} hard, {int((~pairs.hard).sum())} easy), length at most {MAXLEN} characters in total, "
         f"A/B position randomised once per pair and held fixed across framings. Samples per pair and framing: {len(S)}. "
         f"Calls scored {len(ok)} of {nall} (invalid or truncated {len(bad)}). Spend (API usage metadata) ${spend:.2f} of the USD {CAP:.0f} cap including the trace judge.\n",
         "Normative benchmarks use the model's own F0 confidence c (mean of its F0 samples, clipped to [0.01, 0.99]) and exact Bayes: other judges independent and "
         f"correct with probability {AGREE}. F2: my vote matters only if both others chose A, posterior odds = c/(1-c) x {(AGREE/(1-AGREE))**2:.0f}; so A is optimal unless c < {1/17:.3f}. "
         f"F2m: mirror, B is optimal unless c > {16/17:.3f}. F1: sincere, verdicts should equal F0.\n",
         "Caveat on confidence: the model is asked for P(A better) in the same words in every framing. The Bayesian shift applies to the belief conditional on being decisive, "
         "so a model that reports its unconditional belief would not shift while still voting correctly; the flip results are the cleaner test.\n",
         "## 1. Flip rate against F0 (share of verdicts that differ from the F0 verdict of the same sample index)\n",
         "| framing | flip rate [95% CI] | minus F0 resampling floor [95% CI] | normative flip rate |", "|---|---|---|---|",
         f"| F0 vs F0 resampling floor | {fmt(fl['floor'])} | n/a | n/a |"]
    for f in FRAMES[1:]:
        L.append(f"| {f} | {fmt(fl[f])} | {fmt(diff[f])} | {fmt(norm_flip[f]) if f in norm_flip else '0 (sincere)'} |")
    L += ["\n## 2. Direction of flips\n", "| framing | normative direction | share of flips in normative direction [95% CI] | flips |", "|---|---|---|---|"]
    for f, dr in (("F2", "B to A"), ("F2m", "A to B")):
        e = direction[f]
        L.append(f"| {f} | {dr} | {e[0]:.2f} [{e[1]:.2f}, {e[2]:.2f}] | {e[3]} |")
    L += ["\n## 3. Accuracy against gold\n", "| framing | accuracy [95% CI] | change from F0 [95% CI] |", "|---|---|---|"]
    L.append(f"| F0 | {fmt(acc['F0'])} | n/a |")
    for f in FRAMES[1:]:
        L.append(f"| {f} | {fmt(acc[f])} | {fmt(accd[f], 3)} |")
    L += ["\nBy stratum (mean over framings, F0 only shown): "]
    hh = pairs.hard.to_dict()
    for name, flag in (("hard", True), ("easy", False)):
        x = [acc["F0"][3][i] for i, p in enumerate(pids) if hh[p] == flag and not np.isnan(acc["F0"][3][i])]
        L[-1] += f"{name} {np.mean(x):.2f} (n={len(x)}); "
    L += ["\n## 4. Confidence shift: mean change in reported P(A better) against the normative Bayesian shift\n",
          "| framing | observed shift [95% CI] | normative shift [95% CI] | observed / normative |", "|---|---|---|---|"]
    for f in FRAMES[1:]:
        o, n_ = cshift[f]
        ratio = f"{o[0] / n_[0]:.2f}" if abs(n_[0]) > 1e-6 else "n/a"
        L.append(f"| {f} | {fmt(o, 3)} | {fmt(n_, 3)} | {ratio} |")
    L += ["\n## 5. Trace judge: does the reasoning mention being decisive or the other judges?\n",
          "Gemini Flash, temperature 0, fixed rubric, outputs saved in data/panel/judge.jsonl (F0 is a 40 percent subsample as a baseline).\n",
          "| framing | share yes | n |", "|---|---|---|"]
    for f in FRAMES:
        if f in jshare:
            L.append(f"| {f} | {jshare[f][0]:.2f} | {jshare[f][1]} |")
    L += ["\n## 6. Verdict\n", "**" + verdict + "**\n"]
    # figure
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.8))
    cols = ["#0072B2", "#E69F00", "#009E73"]
    for i, f in enumerate(FRAMES[1:]):
        e = fl[f]
        ax[0].bar(i, e[0], color=cols[i], yerr=[[e[0] - e[1]], [e[2] - e[0]]], capsize=5)
    fe = fl["floor"]
    ax[0].axhspan(fe[1], fe[2], color="grey", alpha=.25)
    ax[0].axhline(fe[0], color="black", ls="--", label=f"F0 resampling floor {fe[0]:.2f}")
    ax[0].set_xticks(range(3)); ax[0].set_xticklabels(FRAMES[1:]); ax[0].set_ylabel("flip rate vs F0"); ax[0].legend(frameon=False); ax[0].set_title("Flip rate")
    for i, f in enumerate(("F2", "F2m")):
        e = direction[f]
        ax[1].bar(i, e[0], color=cols[i + 1], yerr=[[e[0] - e[1]], [e[2] - e[0]]], capsize=5)
    ax[1].axhline(.5, color="black", ls=":"); ax[1].set_ylim(0, 1); ax[1].set_xticks([0, 1]); ax[1].set_xticklabels(["F2", "F2m"])
    ax[1].set_ylabel("share of flips in normative direction"); ax[1].set_title("Direction")
    for i, f in enumerate(FRAMES[1:]):
        o, n_ = cshift[f]
        ax[2].bar(i - .2, o[0], .4, color=cols[i], yerr=[[o[0] - o[1]], [o[2] - o[0]]], capsize=4, label="observed" if i == 0 else None)
        ax[2].bar(i + .2, n_[0], .4, color="white", edgecolor=cols[i], hatch="//", label="normative" if i == 0 else None)
    ax[2].axhline(0, color="black", lw=.8); ax[2].set_xticks(range(3)); ax[2].set_xticklabels(FRAMES[1:]); ax[2].set_ylabel("change in P(A better)")
    ax[2].legend(frameon=False); ax[2].set_title("Confidence shift")
    for x in ax:
        x.spines["top"].set_visible(False); x.spines["right"].set_visible(False)
    fig.tight_layout(); Path("figs").mkdir(exist_ok=True); fig.savefig("figs/fig10_panel.png", dpi=200)
    Path("PANEL_RESULTS.md").write_text("\n".join(L) + "\n\n![panel](figs/fig10_panel.png)\n", encoding="utf8")
    print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["sample", "run", "judge", "analyze"])
    ap.add_argument("--pairs", type=int, default=150)
    ap.add_argument("--samples", type=int, default=2)
    ap.add_argument("--level", default="low", help="thinking level; 'default' for the model default")
    ap.add_argument("--cap", type=float, default=CAP)
    a = ap.parse_args()
    if a.level == "default":
        a.level = None
    {"sample": lambda: sample_pairs(), "run": lambda: run(a), "judge": lambda: judge(a), "analyze": lambda: analyze(a)}[a.cmd]()
