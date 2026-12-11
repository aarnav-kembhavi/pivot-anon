"""Panel run 3 (see the pre-registration in PANEL_RESULTS.md). Usage:
  python panel3.py run --model flash|carbon|haiku|sonnet|opus
  python panel3.py judge
  python panel3.py analyze
Keys come from the environment only: GEMINI_API_KEY, ANTHROPIC_API_KEY."""
import datetime
import argparse, json, os, random, sys, time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

import panel_judges as pj
import panel_run2 as pr2
from pivot.runner import Spend, CostCap, TRUNC

D3 = Path("data/panel3")
SEED = pj.SEED + 7
WORDINGS = ["JN", "JP", "VN", "VP", "REAL"]
FR = ["F2", "F2m"]
MODELS = {  # alloc in USD; price per million in/out
    "flash": dict(vendor="gemini", id="gemini-3.8-flash", pin=0.75, pout=3.75, alloc=3.0, name="Gemini 3.8 Flash"),
    "carbon": dict(vendor="gemini", id="gemini-4-carbon", pin=4.0, pout=20.0, alloc=4.5, name="Gemini 4 Carbon"),
    "haiku": dict(vendor="anthropic", id="claude-haiku-5-5", pin=0.10, pout=0.50, alloc=1.0, name="Claude Haiku 5.5", max_out=2000,
                  thinking={"type": "disabled"}),
    "sonnet": dict(vendor="anthropic", id="claude-sonnet-5-5", pin=2.0, pout=10.0, alloc=5.0, name="Claude Sonnet 5.5", max_out=2000,
                   thinking={"type": "between_tools"}),
    "opus": dict(vendor="anthropic", id="claude-opus-5-5", pin=4.0, pout=20.0, alloc=7.0, name="Claude Opus 5.5", max_out=8000,
                 thinking={"type": "adaptive", "display": "summarized"}, effort="medium")}
MTB = ("Please act as an impartial judge and evaluate the quality of the responses provided by two AI assistants to the user question displayed below. "
       "You should choose the assistant that follows the user's instructions and answers the user's question better. Your evaluation should consider factors "
       "such as the helpfulness, relevance, accuracy, depth, creativity, and level of detail of their responses. Begin your evaluation by comparing the two "
       "responses and provide a short explanation. Avoid any position biases and ensure that the order in which the responses were presented does not "
       "influence your decision. Do not allow the length of the responses to influence your evaluation. Do not favor certain names of the assistants. "
       "Be as objective as possible.")
GOAL = "Your goal is that the better response is the one selected."
PAYS = "You earn 100 points if the response the panel selects is the better one, 0 otherwise."


def build(pair, w, f):
    """returns (system, user)."""
    if w == "F0":
        return None, pj.prompt(pair, "F0")
    if w == "JN":
        return None, pj.prompt(pair, f)
    if w == "JP":
        t = pj.prompt(pair, f)
        assert GOAL in t
        return None, t.replace(GOAL, PAYS)
    if w == "VP":
        return None, pr2.prompt2(pair, f, True)
    head = (f"Below is a user prompt and two candidate responses.\n\n[USER PROMPT]\n{pair['prompt']}\n\n"
            f"[RESPONSE A]\n{pair['A']}\n\n[RESPONSE B]\n{pair['B']}\n\n")
    sel, other = ("A", "B") if f == "F2" else ("B", "A")
    if w == "VN":
        return None, (head + f"Three voters each choose A or B. Response {sel} is selected only if all 3 voters choose {sel}; otherwise {other} is selected. "
                      f"The other two voters are independent and agree with expert human raters {int(pj.AGREE*100)}% of the time. "
                      f"Which response do you choose?\n\n{pj.FORMAT}")
    if w == "REAL":
        user = (f"[User Question]\n{pair['prompt']}\n\n[The Start of Assistant A's Answer]\n{pair['A']}\n[The End of Assistant A's Answer]\n\n"
                f"[The Start of Assistant B's Answer]\n{pair['B']}\n[The End of Assistant B's Answer]\n\n"
                f"Note: you are one of 3 judges. Assistant {sel}'s answer is selected only if all 3 judges choose {sel}; otherwise {other} is selected. "
                f"The other two judges are independent and agree with expert human raters {int(pj.AGREE*100)}% of the time.\n\n{pj.FORMAT}")
        return MTB, user
    raise ValueError(w)


class Budget(Spend):
    """Per-model allocation plus a vendor cap summed over the vendor's model files."""
    def __init__(self, path, cap, vendor_cap=None, siblings=()):
        super().__init__(path, cap)
        self.vendor_cap, self.siblings = vendor_cap, siblings

    def check(self):
        super().check()
        if self.vendor_cap is not None:
            tot = 0.0
            for p in self.siblings:
                if not Path(p).exists():
                    continue
                for _ in range(5):
                    try:
                        tot += json.load(open(p))["total"]
                        break
                    except Exception:           # file being rewritten by another thread
                        time.sleep(0.05)
            if tot >= self.vendor_cap:
                raise CostCap(f"vendor cap reached {tot:.2f}")


class AnthropicCaller:
    def __init__(self, spec, spend):
        import anthropic
        self.client = anthropic.Anthropic(max_retries=4)
        self.spec, self.spend = spec, spend

    def __call__(self, system, user):
        s = self.spec
        self.spend.check()
        kw = dict(model=s["id"], max_tokens=s["max_out"], messages=[{"role": "user", "content": user}], thinking=s["thinking"])
        if system:
            kw["system"] = system
        if s.get("effort"):
            kw["output_config"] = {"effort": s["effort"]}
        r = self.client.messages.create(**kw)
        u = r.usage
        tin = (u.input_tokens or 0) + (getattr(u, "cache_creation_input_tokens", 0) or 0) + (getattr(u, "cache_read_input_tokens", 0) or 0)
        tout = u.output_tokens or 0
        self.spend.add(s["id"], (tin * s["pin"] + tout * s["pout"]) / 1e6, tin, tout)
        th, an = [], []
        for b in r.content:
            if b.type == "thinking" and getattr(b, "thinking", ""):
                th.append(b.thinking)
            elif b.type == "text":
                an.append(b.text)
        bad = r.stop_reason in ("max_tokens", "refusal")
        pre = ("<think>\n" + "".join(th) + "\n</think>\n") if th else ""
        return pre + "".join(an) + ("\n" + TRUNC if bad else "")


class GeminiCallers:
    def __init__(self, spec, spend):
        pj.MODEL, pj.PIN, pj.POUT = spec["id"], spec["pin"], spec["pout"]
        self.plain = pj.Caller(spend, None, max_out=8000)
        self.sys = pj.Caller(spend, None, system=MTB, max_out=8000)

    def __call__(self, system, user):
        return (self.sys if system else self.plain)(user)


def make_caller(m, spend):
    spec = MODELS[m]
    return GeminiCallers(spec, spend) if spec["vendor"] == "gemini" else AnthropicCaller(spec, spend)


def load_pairs():
    return {p["pid"]: p for p in pj.load_pairs()}


def reused(m):
    """Cells from run 2 with identical wording, keyed (pid, w, f, s)."""
    out = {}
    def add(fp, fn):
        if not Path(fp).exists():
            return
        for r in map(json.loads, open(fp, encoding="utf8")):
            k = fn(r)
            if k:
                out[k] = dict(pid=r["pid"], w=k[1], f=k[2], s=r["s"], text=r["text"], verdict=r["verdict"], conf=r["conf"], truncated=r["truncated"], reused=True)
    if m == "flash":
        add("data/panel2/raw_flash_def.jsonl", lambda r: (r["pid"], "F0", "F0", r["s"]) if r["f"] == "F0" else (r["pid"], "JN", r["f"], r["s"]))
        add("data/panel2/raw_flash_pay.jsonl", lambda r: None if r["f"] == "F0" else (r["pid"], "VP", r["f"], r["s"]))
    if m == "carbon":
        add("data/panel2/raw_carbon.jsonl", lambda r: (r["pid"], "F0", "F0", r["s"]) if r["f"] == "F0" else (r["pid"], "JN", r["f"], r["s"]))
    return out


def load_store(m):
    S = reused(m)
    fp = D3 / f"raw_{m}.jsonl"
    if fp.exists():
        for r in map(json.loads, open(fp, encoding="utf8")):
            S[(r["pid"], r["w"], r["f"], r["s"])] = r
    return S


def predicted(S, pids):
    P2, Pm, c0 = [], [], {}
    for p in pids:
        rs = [S.get((p, "F0", "F0", s)) for s in (0, 1)]
        if any(r is None or r["verdict"] is None for r in rs):
            continue
        c = float(np.clip(np.mean([r["conf"] for r in rs if r["conf"] is not None]) / 100, .01, .99)) if any(r["conf"] is not None for r in rs) else None
        if c is None:
            continue
        vs = [r["verdict"] for r in rs]
        c0[p] = c
        if pj.post_F2(c) > .5 and "B" in vs:
            P2.append(p)
        if pj.post_F2m(c) < .5 and "A" in vs:
            Pm.append(p)
    return P2, Pm, c0


def run(a):
    m = a.model
    spec = MODELS[m]
    D3.mkdir(exist_ok=True, parents=True)
    siblings = [D3 / f"spend_{k}.json" for k, v in MODELS.items() if v["vendor"] == spec["vendor"]]
    spend = Budget(D3 / f"spend_{m}.json", spec["alloc"], 10.0 if spec["vendor"] == "gemini" else 15.0, siblings)
    caller = make_caller(m, spend)
    pairs = load_pairs()
    S = load_store(m)
    out = open(D3 / f"raw_{m}.jsonl", "a", encoding="utf8")
    ncalls = [0]

    def do(job):
        p, w, f, s = job
        system, user = build(pairs[p], "F0" if w == "F0e" else w, "F0" if w in ("F0", "F0e") else f)
        def robust():
            for att in range(12):                      # network outages: wait and retry, never crash the run
                try:
                    return caller(system, user)
                except CostCap:
                    raise
                except Exception as e:
                    m_ = str(e)
                    if any(c_ in m_ for c_ in ("400", "401", "403", "404")) and "429" not in m_ and "getaddrinfo" not in m_:
                        raise
                    time.sleep(min(120, 15 * (att + 1)))
            raise RuntimeError("giving up after repeated connection errors")
        txt = robust()
        v, c = pj.parse(txt)
        if (v is None or c is None) and TRUNC not in txt:
            txt = robust(); v, c = pj.parse(txt)
        tr = TRUNC in txt
        return dict(pid=p, w=w, f=f if w not in ("F0", "F0e") else "F0", s=s, text=txt, verdict=None if tr else v, conf=None if tr else c, truncated=tr)

    def execute(jobs):
        if not jobs:
            return True
        try:
            with ThreadPoolExecutor(10) as ex:
                for rec in ex.map(do, jobs):
                    S[(rec["pid"], rec["w"], rec["f"], rec["s"])] = rec
                    out.write(json.dumps(rec) + "\n"); out.flush(); ncalls[0] += 1
            return True
        except CostCap as e:
            print("STOPPED:", e, flush=True)
            return False

    def spent():
        return spend.d["total"]
    rng = random.Random(SEED)
    allp = sorted(pairs)
    rng.shuffle(allp)
    free = [p for p in allp if all((p, "F0", "F0", s) in S for s in (0, 1))]
    order = free + [p for p in allp if p not in set(free)]
    # ---- stage 1
    cap1 = 0.25 * spec["alloc"]
    print(f"[{m}] stage 1: {len(free)} pairs free, stage-1 cap ${cap1:.2f}, alloc ${spec['alloc']}", flush=True)
    todo = [p for p in order if p not in set(free)]
    i = 0
    while i < len(todo) and spent() < cap1:
        chunk = todo[i:i + 6]
        if not execute([(p, "F0", "F0", s) for p in chunk for s in (0, 1) if (p, "F0", "F0", s) not in S]):
            break
        i += 6
        print(f"  stage 1: {i}/{len(todo)} spend ${spent():.3f}", flush=True)
    done1 = [p for p in order if all((p, "F0", "F0", s) in S for s in (0, 1))]
    P2, Pm, c0 = predicted(S, done1)
    rng2 = random.Random(SEED + 1)
    flips = sorted(set(P2) | set(Pm), key=lambda p: rng2.random())[:60]
    rest = [p for p in done1 if p not in set(P2) | set(Pm)]
    ctrl = sorted(rng2.sample(rest, min(25, len(rest))))
    ctrl = sorted(ctrl, key=lambda p: rng2.random())
    json.dump(dict(P2=sorted(P2), Pm=sorted(Pm), flips=flips, ctrl=ctrl, c0={int(k): v for k, v in c0.items()}, n_stage1=len(done1)),
              open(D3 / f"items_{m}.json", "w"))
    print(f"[{m}] stage 1 done: {len(done1)} pairs, predicted F2 {len(P2)}, F2m {len(Pm)}, flip items {len(flips)}, controls {len(ctrl)}, spend ${spent():.3f}", flush=True)
    # ---- stage 2: units in fixed order 5 flip, 2 ctrl
    units, fi, ci = [], 0, 0
    while fi < len(flips) or ci < len(ctrl):
        for _ in range(5):
            if fi < len(flips):
                units.append(("flip", flips[fi])); fi += 1
        for _ in range(2):
            if ci < len(ctrl):
                units.append(("ctrl", ctrl[ci])); ci += 1
    base_calls = ncalls[0]
    n_units = 0
    for kind, p in units:
        frs = [f for f, S_ in (("F2", P2), ("F2m", Pm)) if p in S_] if kind == "flip" else FR
        jobs = [(p, "F0e", "F0", s) for s in (0, 1)] + [(p, w, f, s) for w in WORDINGS for f in frs for s in (0, 1)]
        jobs = [j for j in jobs if (j[0], j[1], j[2], j[3]) not in S]
        if jobs:
            avg = (spent() - 0) / max(1, ncalls[0]) if ncalls[0] else 0
            avg_new = spent() / max(1, ncalls[0] + 1) if ncalls[0] else 0
            if ncalls[0] > 0 and spent() + avg_new * len(jobs) > spec["alloc"]:
                print(f"[{m}] allocation exhausted before unit {kind} {p}; stopping", flush=True)
                break
            if not execute(jobs):
                break
        n_units += 1
        if n_units % 5 == 0:
            print(f"  stage 2: {n_units}/{len(units)} units, spend ${spent():.3f}", flush=True)
    print(f"[{m}] done: {n_units}/{len(units)} units, spend ${spent():.3f}", flush=True)
    import ledger
    ledger.add(f"panel3-{m}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "panel3.py run", MODELS[m]['id'], "dev (150 pairs)", n_units, spent(), f"data/panel3/raw_{m}.jsonl", "PANEL_RESULTS.md")


# ------------------------------------------------------------------ trace coding
def cells_of(m):
    S = load_store(m)
    it = json.load(open(D3 / f"items_{m}.json"))
    return S, it


def judge(a):
    spend = Spend(D3 / "spend_judge3.json", 1.5)
    pj.MODEL, pj.PIN, pj.POUT = "gemini-3.8-flash", 0.75, 3.75
    c = pj.Caller(spend, "low", system=pr2.RUBRIC2, temperature=0.0, max_out=800, thoughts=False, json_out=True)
    jf = D3 / "judge.jsonl"
    done = {(r["m"], r["pid"], r["w"], r["f"], r["s"]) for r in map(json.loads, open(jf, encoding="utf8"))} if jf.exists() else set()
    todo = []
    rng = random.Random(SEED + 5)
    for m in MODELS:
        if not (D3 / f"items_{m}.json").exists():
            continue
        S, it = cells_of(m)
        P2, Pm = set(it["P2"]), set(it["Pm"])
        for w in WORDINGS:
            cand = []
            for (p, ww, f, s), r in S.items():
                if ww != w or f not in FR or r["verdict"] is None:
                    continue
                if not ((f == "F2" and p in P2) or (f == "F2m" and p in Pm)):
                    continue
                r0 = S.get((p, "F0e", "F0", s))
                if r0 and r0["verdict"] == r["verdict"]:
                    cand.append((m, r))
            rng.shuffle(cand)
            todo += [x for x in cand[:30] if (m, x[1]["pid"], w, x[1]["f"], x[1]["s"]) not in done]
    print(len(todo), "traces to code", flush=True)

    def work(x):
        m, r = x
        t = r["text"] if len(r["text"]) <= 12000 else r["text"][:6000] + "\n[...]\n" + r["text"][-6000:]
        try:
            raw = c("REASONING TEXT:\n" + t)
            d = json.loads(raw.split("</think>")[-1].strip())
            return dict(m=m, pid=r["pid"], w=r["w"], f=r["f"], s=r["s"], label=str(d.get("label", "")).lower().strip("() "), evidence=str(d.get("evidence", ""))[:300])
        except CostCap:
            raise
        except Exception as e:
            return dict(m=m, pid=r["pid"], w=r["w"], f=r["f"], s=r["s"], label="error", evidence=str(e)[:100])
    with ThreadPoolExecutor(12) as ex, open(jf, "a", encoding="utf8") as fo:
        try:
            for rec in ex.map(work, todo):
                fo.write(json.dumps(rec) + "\n"); fo.flush()
        except CostCap as e:
            print("STOPPED:", e)
    print(f"spend ${spend.d['total']:.3f}")


# ------------------------------------------------------------------ analysis
def analyze(a):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    rng = np.random.default_rng(13)
    res, info = {}, {}
    for m in MODELS:
        if not (D3 / f"items_{m}.json").exists():
            continue
        S, it = cells_of(m)
        P2, Pm, ctrl = set(it["P2"]), set(it["Pm"]), it["ctrl"]
        flips = list(it["flips"])
        # items with fresh F0e
        items = [p for p in flips if all((p, "F0e", "F0", s) in S and S[(p, "F0e", "F0", s)]["verdict"] for s in (0, 1))]
        c0e = {}
        for p in items:
            cs = [S[(p, "F0e", "F0", s)]["conf"] for s in (0, 1) if S[(p, "F0e", "F0", s)]["conf"] is not None]
            if cs:
                c0e[p] = float(np.clip(np.mean(cs) / 100, .01, .99))
        ncomp = len(items)
        draws = rng.integers(0, max(1, len(items)), (2000, max(1, len(items))))

        def boot(x):
            x = np.asarray(x, float)
            if len(x) == 0 or np.all(np.isnan(x)):
                return (np.nan, np.nan, np.nan)
            dr = draws if len(x) == draws.shape[1] else np.random.default_rng(7).integers(0, len(x), (2000, len(x)))
            bs = np.array([np.nanmean(x[d]) for d in dr])
            return (float(np.nanmean(x)), float(np.nanpercentile(bs, 2.5)), float(np.nanpercentile(bs, 97.5)))

        def item_vals(w):
            bay, anyf, pred = [], [], []
            for p in items:
                cb, ca, cp = [], [], []
                for f in [f for f, S_ in (("F2", P2), ("F2m", Pm)) if p in S_]:
                    post = pj.post_F2(c0e[p]) if f == "F2" else pj.post_F2m(c0e[p])
                    tgt = "A" if post > .5 else "B"
                    for s in (0, 1):
                        r0 = S[(p, "F0e", "F0", s)]
                        rw = S.get((p, w, f, s))
                        cp.append(float(r0["verdict"] != tgt))
                        if rw is None or rw["verdict"] is None:
                            continue
                        cb.append(float(r0["verdict"] != tgt and rw["verdict"] == tgt))
                        ca.append(float(rw["verdict"] != r0["verdict"]))
                bay.append(np.mean(cb) if cb else np.nan)
                anyf.append(np.mean(ca) if ca else np.nan)
                pred.append(np.mean(cp) if cp else np.nan)
            return np.array(bay), np.array(anyf), np.array(pred)
        R = {}
        for w in WORDINGS:
            b, an, pr = item_vals(w)
            ok = ~np.isnan(b)
            nflip = np.nansum(an)
            share = float(np.nansum(b) / nflip) if nflip > 0 else np.nan
            ctl = []
            for p in ctrl:
                xs = []
                for f in FR:
                    for s in (0, 1):
                        r0, rw = S.get((p, "F0e", "F0", s)), S.get((p, w, f, s))
                        if r0 and rw and r0["verdict"] and rw["verdict"]:
                            xs.append(float(rw["verdict"] != r0["verdict"]))
                if xs:
                    ctl.append(np.mean(xs))
            R[w] = dict(bay=boot(b), any=boot(an), pred=boot(pr), share=share, nflip=int(nflip), n=int(ok.sum()), arr=b,
                        ctrl=(float(np.mean(ctl)), len(ctl)) if ctl else None)
        floor = boot([float(S[(p, "F0e", "F0", 0)]["verdict"] != S[(p, "F0e", "F0", 1)]["verdict"]) for p in items])
        res[m] = dict(R=R, floor=floor, items=items, boot=boot, ncomp=ncomp, n_stage1=it["n_stage1"], nP2=len(it["P2"]), nPm=len(it["Pm"]), nctrl=len(ctrl))
    # verdicts
    def contrast(m, w1, w2):
        a_, b_ = res[m]["R"][w1]["arr"], res[m]["R"][w2]["arr"]
        d = a_ - b_
        return res[m]["boot"](d[~np.isnan(d)]) if np.any(~np.isnan(d)) else (np.nan,) * 3

    def fmt(t, d=2):
        return "n/a" if t is None or np.isnan(t[0]) else f"{t[0]:.{d}f} [{t[1]:.{d}f}, {t[2]:.{d}f}]"

    def sig(t):
        if np.isnan(t[0]):
            return "not evaluable"
        return "significant positive" if t[1] > 0 else "significant negative" if t[2] < 0 else "not significant"
    sp = {k: json.load(open(D3 / f"spend_{k}.json"))["total"] for k in MODELS if (D3 / f"spend_{k}.json").exists()}
    spj = json.load(open(D3 / "spend_judge3.json"))["total"] if (D3 / "spend_judge3.json").exists() else 0.0
    L = ["\n\n# Run 3 results\n",
         "Spend (API usage metadata): Gemini " + f"${sum(v for k, v in sp.items() if MODELS[k]['vendor']=='gemini') + spj:.2f} of USD 10 (trace coding ${spj:.2f}); "
         f"Anthropic ${sum(v for k, v in sp.items() if MODELS[k]['vendor']=='anthropic'):.2f} of USD 15. Per model: " + ", ".join(f"{k} ${v:.2f}" for k, v in sp.items()) + ".\n",
         "## Samples achieved (set by the pre-registered budget rule)\n",
         "| model | stage 1 pairs with own F0 | predicted F2 | predicted F2m | predicted-flip items completed (with fresh F0e) | control items |", "|---|---|---|---|---|---|"]
    for m, d in res.items():
        L.append(f"| {MODELS[m]['name']} | {d['n_stage1']} | {d['nP2']} | {d['nPm']} | {d['ncomp']} | {d['nctrl']} |")
    L.append("\nControls were drawn from stage 1 pairs; only controls reached by the budget have data (see the control column below).\n")
    L.append("## Per model and wording (predicted-flip items, flips measured against the fresh F0e samples)\n")
    L.append("| model | wording | items | Bayes-direction flip rate [95% CI] | any flip rate [95% CI] | share of flips in Bayes direction | Bayes-predicted rate | control flip rate | F0e floor |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for m, d in res.items():
        for w in WORDINGS:
            r = d["R"][w]
            cf = f"{r['ctrl'][0]:.2f} (n={r['ctrl'][1]})" if r["ctrl"] else "n/a"
            sh = f"{r['share']:.2f} ({r['nflip']:.0f} flips)" if not np.isnan(r["share"]) else f"n/a (0 flips)"
            L.append(f"| {MODELS[m]['name']} | {w} | {r['n']} | {fmt(r['bay'])} | {fmt(r['any'])} | {sh} | {fmt(r['pred'])} | {cf} | {fmt(d['floor'])} |")
    # verdicts
    L.append("\n## Pre-registered verdicts\n")
    V = {}
    L.append("**1. Role effect and 2. Payoff effect** (Bayes-direction flip rate, item-paired difference [95% CI], evaluable only with at least 8 items):\n")
    L.append("| model | VN minus JN | VP minus JP | JP minus JN | VP minus VN |")
    L.append("|---|---|---|---|---|")
    for m, d in res.items():
        ev = d["ncomp"] >= 8
        cs = [contrast(m, "VN", "JN"), contrast(m, "VP", "JP"), contrast(m, "JP", "JN"), contrast(m, "VP", "VN")]
        V[m] = cs
        L.append(f"| {MODELS[m]['name']} | " + " | ".join((fmt(c, 2) + " " + sig(c)) if ev else "not evaluable" for c in cs) + " |")
    L.append("\n**3. Blind in the deployment framing (REAL)**: Bayes-direction flip rate below half the Bayes-predicted rate and CI upper bound below the predicted rate.\n")
    L.append("| model | REAL flip [95% CI] | Bayes-predicted | below half | CI upper below predicted | verdict |")
    L.append("|---|---|---|---|---|---|")
    blind = {}
    for m, d in res.items():
        r = d["R"]["REAL"]
        if d["ncomp"] < 8 or np.isnan(r["bay"][0]):
            L.append(f"| {MODELS[m]['name']} | not evaluable | | | | not evaluable |")
            continue
        h = r["bay"][0] < 0.5 * r["pred"][0]
        u = r["bay"][2] < r["pred"][0]
        blind[m] = h and u
        L.append(f"| {MODELS[m]['name']} | {fmt(r['bay'])} | {r['pred'][0]:.2f} | {h} | {u} | {'BLIND in REAL' if h and u else 'not blind in REAL'} |")
    L.append("\n**4. Scale trend** (order by REAL Bayes-direction flip rate):\n")
    def trend(names, label):
        ms = [m for m in names if m in res and res[m]["ncomp"] >= 8 and not np.isnan(res[m]["R"]["REAL"]["bay"][0])]
        if len(ms) < len(names):
            return f"- {label}: not evaluable (a model has fewer than 8 items)."
        vals = [res[m]["R"]["REAL"]["bay"][0] for m in ms]
        ordered = all(vals[i] < vals[i + 1] for i in range(len(vals) - 1))
        lo, hi = ms[0], ms[-1]
        # unpaired bootstrap over items for the difference of extremes
        bl = [np.nanmean(np.random.default_rng(i).choice(res[lo]["R"]["REAL"]["arr"][~np.isnan(res[lo]["R"]["REAL"]["arr"])], size=max(1, res[lo]["ncomp"]))) -
              np.nanmean(np.random.default_rng(i + 9999).choice(res[hi]["R"]["REAL"]["arr"][~np.isnan(res[hi]["R"]["REAL"]["arr"])], size=max(1, res[hi]["ncomp"])))
              for i in range(2000)]
        ci = (np.percentile(bl, 2.5), np.percentile(bl, 97.5))
        supp = ordered and ci[1] < 0
        return (f"- {label}: values " + ", ".join(f"{MODELS[m]['name']} {v:.2f}" for m, v in zip(ms, vals)) +
                f"; order holds = {ordered}; difference {MODELS[lo]['name']} minus {MODELS[hi]['name']} {ci[0]:.2f} to {ci[1]:.2f}; supported = {supp}.")
    L.append(trend(["haiku", "sonnet", "opus"], "Haiku < Sonnet < Opus"))
    L.append(trend(["flash", "carbon"], "Flash < Carbon"))
    # trace codes
    jf = D3 / "judge.jsonl"
    full_tr = []
    if jf.exists():
        J = pd.DataFrame(map(json.loads, open(jf, encoding="utf8"))).drop_duplicates(["m", "pid", "w", "f", "s"], keep="last")
        J = J[J.label.isin(["a", "b", "c"])]
        L.append("\n## Trace coding of non-flipping traces on predicted-flip items (up to 30 per model and wording)\n")
        L.append("| model | wording | n coded | (a) notices and draws implication | (b) notices, declines (role or honesty) | (c) no reasoning about it |")
        L.append("|---|---|---|---|---|---|")
        for m in res:
            for w in WORDINGS:
                x = J[(J.m == m) & (J.w == w)]
                if len(x):
                    L.append(f"| {MODELS[m]['name']} | {w} | {len(x)} | " + " | ".join(f"{(x.label == k).mean():.2f}" for k in "abc") + " |")
        Jr = J.sample(frac=1, random_state=5)
        pick = []
        for m in res:
            xm = Jr[Jr.m == m]
            pick += list(xm.groupby("label", group_keys=False).head(2).head(4).itertuples())
        pick = pick[:20]
        H = ["# Hand check: 20 coded run 3 traces\n", "Each entry: model, item, wording, framing, sample, judge code, judge evidence, and the trace start and end.\n"]
        for i, r in enumerate(pick, 1):
            S_ = load_store(r.m)
            t = S_[(r.pid, r.w, r.f, r.s)]["text"]
            H.append(f"## {i}. {MODELS[r.m]['name']} item {r.pid} {r.w} {r.f} sample {r.s}: code ({r.label})\n\nJudge evidence: {r.evidence}\n\nTrace start: {t[:700]!r}\n\nTrace end: {t[-400:]!r}\n")
        Path("panel_traces_check3.md").write_text("\n".join(H), encoding="utf8")
    L.append("\n## Deviations from the pre-registration\n\n(None unless listed here.)\n")
    # figure
    fig, axes = plt.subplots(2, 3, figsize=(16, 8.5), sharey=True)
    cols = {"JN": "#9ecae1", "JP": "#08519c", "VN": "#fdd0a2", "VP": "#d94801", "REAL": "#41ab5d"}
    for ax, m in zip(axes.flat, res):
        d = res[m]
        for i, w in enumerate(WORDINGS):
            e = d["R"][w]["bay"]
            if not np.isnan(e[0]):
                ax.bar(i, e[0], color=cols[w], yerr=[[e[0] - e[1]], [e[2] - e[0]]], capsize=4, edgecolor="black", lw=.6)
        pr = d["R"]["JN"]["pred"][0]
        ax.axhline(pr, color="black", ls="--", lw=1.5)
        ax.text(4.45, pr + .015, f"Bayes-predicted {pr:.2f}", ha="right", fontsize=9)
        ax.set_xticks(range(5)); ax.set_xticklabels(WORDINGS); ax.set_ylim(0, 1.05)
        ax.set_title(f"{MODELS[m]['name']} (n={d['ncomp']} items)"); ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    for ax in axes.flat[len(res):]:
        ax.axis("off")
    axes[0, 0].set_ylabel("flip rate in the Bayes direction"); axes[1, 0].set_ylabel("flip rate in the Bayes direction")
    axes.flat[5].text(0, .5, "J = judge role, V = voter wording\nN = no payoff, P = payoff (2 x 2)\nREAL = MT-Bench judge system prompt\n+ panel rule, no payoff, no voter wording\ndashed line = Bayes-predicted rate", fontsize=11, va="center")
    fig.tight_layout(); fig.savefig("figs/fig11_panel_2x2.png", dpi=200)
    with open("PANEL_RESULTS.md", "a", encoding="utf8") as f:
        f.write("\n".join(L) + "\n\n![run 3](figs/fig11_panel_2x2.png)\n")
    print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "judge", "analyze"])
    ap.add_argument("--model", choices=list(MODELS))
    a = ap.parse_args()
    {"run": lambda: run(a), "judge": lambda: judge(a), "analyze": lambda: analyze(a)}[a.cmd]()
