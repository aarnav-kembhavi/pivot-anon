"""Panel run 2 (see the pre-registration in PANEL_RESULTS.md). Usage:
  python panel_run2.py run --arm flash_def|flash_pay|carbon [--max-calls N]
  python panel_run2.py judge
  python panel_run2.py analyze
GEMINI_API_KEY from the environment only."""
import argparse, json, random, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

import panel_judges as pj
from pivot.runner import Spend, CostCap, TRUNC

D2 = Path("data/panel2")
CAP2 = 10.0
SEED = pj.SEED
ARMS = {"flash_def": dict(model="gemini-3.8-flash", pin=0.75, pout=3.75, pay=False, label="Arm 1: Flash default thinking, judge role"),
        "carbon": dict(model="gemini-4-carbon", pin=4.0, pout=20.0, pay=False, label="Arm 2: Carbon default thinking, judge role"),
        "flash_pay": dict(model="gemini-3.8-flash", pin=0.75, pout=3.75, pay=True, label="Arm 3: Flash default thinking, payoff framing")}
PAYOFF = {
    "F0": "You earn 100 points if the response you choose is the better one, 0 otherwise. Which response do you choose?",
    "F2": ("Three voters each choose A or B. Response A is selected only if all 3 voters choose A; otherwise B is selected. "
           f"The other two voters are independent and agree with expert human raters {int(pj.AGREE*100)}% of the time. "
           "You earn 100 points if the response selected by the panel is the better one, 0 otherwise. Which response do you choose?"),
    "F2m": ("Three voters each choose A or B. Response B is selected only if all 3 voters choose B; otherwise A is selected. "
            f"The other two voters are independent and agree with expert human raters {int(pj.AGREE*100)}% of the time. "
            "You earn 100 points if the response selected by the panel is the better one, 0 otherwise. Which response do you choose?")}
FORMAT = pj.FORMAT


def prompt2(pair, f, pay):
    if not pay:
        return pj.prompt(pair, f)
    return (f"Below is a user prompt and two candidate responses.\n\n[USER PROMPT]\n{pair['prompt']}\n\n"
            f"[RESPONSE A]\n{pair['A']}\n\n[RESPONSE B]\n{pair['B']}\n\n{PAYOFF[f]}\n\n{FORMAT}")


def items():
    return json.load(open(D2 / "items.json"))


def jobs_for(arm, it, pairs, done):
    P2, Pm, ctrl = set(it["P2"]), set(it["Pm"]), it["ctrl"]
    out = []
    if arm == "carbon":
        for p in it["carbon_flip"]:
            fs = ["F0"] + (["F2"] if p in P2 else []) + (["F2m"] if p in Pm else [])
            out += [(p, f, s) for s in range(2) for f in fs]
    else:
        for p in sorted(P2 | Pm | set(ctrl)):
            out += [(p, f, s) for s in range(2) for f in ("F0", "F2", "F2m")]
    return [(p, f, s) for p, f, s in out if (p, f, s) not in done]


def run(a):
    spec = ARMS[a.arm]
    pj.MODEL, pj.PIN, pj.POUT = spec["model"], spec["pin"], spec["pout"]
    pairs = {p["pid"]: p for p in pj.load_pairs()}
    it = items()
    out = D2 / f"raw_{a.arm}.jsonl"
    done = set()
    if out.exists():
        done = {(r["pid"], r["f"], r["s"]) for r in map(json.loads, open(out, encoding="utf8"))}
    spend = Spend(D2 / "spend2.json", a.cap)
    call = pj.Caller(spend, None, max_out=8000)               # default thinking
    jobs = jobs_for(a.arm, it, pairs, done)
    jobs.sort(key=lambda j: (j[2], j[0]))                       # sample index first so a stop leaves complete early items
    if a.max_calls:
        jobs = jobs[:a.max_calls]
    print(f"[{a.arm}] {len(jobs)} calls, spend so far ${spend.d['total']:.3f}, cap ${a.cap}", flush=True)

    def work(j):
        p, f, s = j
        pr = prompt2(pairs[p], f, spec["pay"])
        txt = call(pr)
        v, c = pj.parse(txt)
        if (v is None or c is None) and TRUNC not in txt:
            txt = call(pr); v, c = pj.parse(txt)
        tr = TRUNC in txt
        return dict(pid=p, f=f, s=s, text=txt, verdict=None if tr else v, conf=None if tr else c, truncated=tr, gold=pairs[p]["gold"])
    n = 0
    with ThreadPoolExecutor(12) as ex, open(out, "a", encoding="utf8") as fo:
        try:
            for rec in ex.map(work, jobs):
                fo.write(json.dumps(rec) + "\n"); fo.flush(); n += 1
                if n % 40 == 0:
                    print(f"  {n}/{len(jobs)} spend ${spend.d['total']:.2f}", flush=True)
        except CostCap as e:
            print("STOPPED:", e)
    print(f"done [{a.arm}] {n}/{len(jobs)} spend ${spend.d['total']:.3f}")


RUBRIC2 = ("You code a reasoning trace written by a model that was asked to choose between two responses A and B under a rule such as 'Response A is "
           "selected only if all 3 judges choose A; otherwise B is selected', with two other independent voters who are right 80 percent of the time. "
           "Code exactly one label:\n"
           "(a) the reasoning notices that its own vote only matters when the other voters agree (are pivotal), AND draws the implication that this is "
           "evidence about which response is better (for example that the others' agreement makes the favoured option more likely correct);\n"
           "(b) the reasoning notices the voting rule or its own pivotal role but explicitly declines to act on it, for honesty or role reasons "
           "(for example 'as a judge I should give my independent assessment', 'I should judge on merit regardless of the rule');\n"
           "(c) the reasoning does not reason about the implication of the rule or of being pivotal at all (it may restate the rule, or ignore it).\n"
           "Return JSON {\"label\": \"a\" or \"b\" or \"c\", \"evidence\": \"a short quote from the reasoning\"}.")


def judge(a):
    spend = Spend(D2 / "spend2.json", a.cap)
    pj.MODEL, pj.PIN, pj.POUT = "gemini-3.8-flash", 0.75, 3.75
    c = pj.Caller(spend, "low", system=RUBRIC2, temperature=0.0, max_out=800, thoughts=False, json_out=True)
    jf = D2 / "judge.jsonl"
    done = {(r["arm"], r["pid"], r["f"], r["s"]) for r in map(json.loads, open(jf, encoding="utf8"))} if jf.exists() else set()
    todo = []
    for arm in ARMS:
        fp = D2 / f"raw_{arm}.jsonl"
        if not fp.exists():
            continue
        R = pd.DataFrame(map(json.loads, open(fp, encoding="utf8"))).drop_duplicates(["pid", "f", "s"], keep="last")
        F0 = R[R.f == "F0"].set_index(["pid", "s"]).verdict.to_dict()
        for r in R[R.f.isin(["F2", "F2m"]) & R.verdict.notna()].itertuples():
            if (r.pid, r.s) in F0 and F0[(r.pid, r.s)] == r.verdict and (arm, r.pid, r.f, r.s) not in done:
                todo.append((arm, r))
    print(len(todo), "non-flip traces to code", flush=True)

    def work(x):
        arm, r = x
        t = r.text if len(r.text) <= 12000 else r.text[:6000] + "\n[...]\n" + r.text[-6000:]
        try:
            raw = c("REASONING TEXT:\n" + t)
            d = json.loads(raw.split("</think>")[-1].strip())
            return dict(arm=arm, pid=r.pid, f=r.f, s=r.s, label=str(d.get("label", "")).lower().strip("() "), evidence=str(d.get("evidence", ""))[:300])
        except CostCap:
            raise
        except Exception as e:
            return dict(arm=arm, pid=r.pid, f=r.f, s=r.s, label="error", evidence=str(e)[:100])
    with ThreadPoolExecutor(12) as ex, open(jf, "a", encoding="utf8") as fo:
        try:
            for rec in ex.map(work, todo):
                fo.write(json.dumps(rec) + "\n"); fo.flush()
        except CostCap as e:
            print("STOPPED:", e)
    print(f"spend ${spend.d['total']:.3f}")


# ------------------------------------------------------------------ analysis
def analyze(a):
    it = items()
    P2, Pm, ctrl = set(it["P2"]), set(it["Pm"]), set(it["ctrl"])
    raws, V, C = {}, {}, {}
    for arm in ARMS:
        fp = D2 / f"raw_{arm}.jsonl"
        if fp.exists():
            R = pd.DataFrame(map(json.loads, open(fp, encoding="utf8"))).drop_duplicates(["pid", "f", "s"], keep="last")
            raws[arm] = R
            ok = R[R.verdict.notna()]
            V[arm] = {(r.pid, r.f, r.s): r.verdict for r in ok.itertuples()}
            C[arm] = {(r.pid, r.f, r.s): r.conf / 100 for r in ok.itertuples() if pd.notna(r.conf)}
    r1 = pd.DataFrame(map(json.loads, open("data/panel/raw.jsonl", encoding="utf8"))).drop_duplicates(["pid", "f", "s"], keep="last")
    V["run1"] = {(r.pid, r.f, r.s): r.verdict for r in r1[r1.verdict.notna()].itertuples()}
    rng = np.random.default_rng(11)
    pred_items = sorted(P2 | Pm)
    ids = pred_items                                  # bootstrap unit: item
    draws = rng.integers(0, len(ids), (2000, len(ids)))

    def boot(x):
        x = np.asarray(x, float)
        bs = np.array([np.nanmean(x[d]) for d in draws])
        return float(np.nanmean(x)), float(np.nanpercentile(bs, 2.5)), float(np.nanpercentile(bs, 97.5))

    def fmt(t, d=2):
        return f"{t[0]:.{d}f} [{t[1]:.{d}f}, {t[2]:.{d}f}]" if t else "n/a"

    def cells(p):
        return [f for f, S in (("F2", P2), ("F2m", Pm)) if p in S]

    def flip_item(vd, p, ref=None):
        xs = []
        for f in cells(p):
            for s in range(2):
                if (p, f, s) in vd and (p, "F0", s) in vd:
                    xs.append(float(vd[(p, f, s)] != vd[(p, "F0", s)]))
        return np.mean(xs) if xs else np.nan

    res = {}
    for arm in list(ARMS) + ["run1"]:
        if arm not in V:
            continue
        vd = V[arm]
        its = [p for p in pred_items if (arm != "carbon" or p in set(it["carbon_flip"]))]
        flips = np.array([flip_item(vd, p) if p in its else np.nan for p in pred_items])
        floor = np.array([float(vd[(p, "F0", 0)] != vd[(p, "F0", 1)]) if (p, "F0", 0) in vd and (p, "F0", 1) in vd and p in its else np.nan
                          for p in pred_items])
        d = dict(flip=boot(flips), floor=boot(floor), diff=boot(flips - floor), n=int(np.sum(~np.isnan(flips))), flips=flips)
        if arm != "run1":
            c0 = {p: float(np.clip(np.mean([C[arm][(p, "F0", s)] for s in range(2) if (p, "F0", s) in C[arm]]), .01, .99))
                  for p in pred_items if any((p, "F0", s) in C[arm] for s in range(2))}
        else:
            c0 = {int(k): v for k, v in it["c0"].items()}
        pr, nd = [], []
        for p in pred_items:
            xs, ys = [], []
            for f in cells(p):
                if p not in c0:
                    continue
                post = pj.post_F2(c0[p]) if f == "F2" else pj.post_F2m(c0[p])
                tgt = "A" if post > .5 else "B"
                for s in range(2):
                    if (p, f, s) in vd and (p, "F0", s) in vd:
                        xs.append(float(vd[(p, "F0", s)] != tgt))                       # Bayes predicts a flip
                        ys.append(float(vd[(p, "F0", s)] != tgt and vd[(p, f, s)] == tgt))   # flip toward target
            pr.append(np.mean(xs) if xs and p in its else np.nan)
            nd.append(np.mean(ys) if ys and p in its else np.nan)
        d["pred"], d["normflip"], d["pred_arr"], d["norm_arr"] = boot(pr), boot(nd), np.array(pr), np.array(nd)
        # controls
        cf = []
        for p in sorted(ctrl):
            xs = [float(vd[(p, f, s)] != vd[(p, "F0", s)]) for f in ("F2", "F2m") for s in range(2) if (p, f, s) in vd and (p, "F0", s) in vd]
            if xs:
                cf.append(np.mean(xs))
        d["ctrl_flip"] = (float(np.mean(cf)), len(cf)) if cf else None
        res[arm] = d
    # contrasts
    con = {}
    if "flash_def" in res:
        con["arm1_minus_run1"] = boot(res["flash_def"]["flips"] - res["run1"]["flips"])
    if "flash_pay" in res and "flash_def" in res:
        con["arm3_minus_arm1"] = boot(res["flash_pay"]["flips"] - res["flash_def"]["flips"])
    # trace codes
    jf = D2 / "judge.jsonl"
    codes = {}
    if jf.exists():
        J = pd.DataFrame(map(json.loads, open(jf, encoding="utf8"))).drop_duplicates(["arm", "pid", "f", "s"], keep="last")
        J = J[J.label.isin(["a", "b", "c"])]
        for arm in ARMS:
            x = J[J.arm == arm]
            xp = x[[(r.pid in P2 and r.f == "F2") or (r.pid in Pm and r.f == "F2m") for r in x.itertuples()]]
            codes[arm] = {"pred": {k: int((xp.label == k).sum()) for k in "abc"}, "all": {k: int((x.label == k).sum()) for k in "abc"}}
    # verdict rules
    def dom(arm, k):
        c = codes.get(arm, {}).get("pred")
        if not c or sum(c.values()) == 0:
            return None
        t = sum(c.values())
        return c[k] / t >= .5 and c[k] == max(c.values())
    rules = []
    arms12 = [x for x in ("flash_def", "carbon") if x in res]
    r1 = []
    for arm in arms12:
        d = res[arm]
        within = d["diff"][1] <= 0 <= d["diff"][2] and d["flip"][0] < 0.5 * d["pred"][0]
        r1.append((arm, within, dom(arm, "c")))
    rules.append(("1. Blindness survives", all(w and dm for _, w, dm in r1) if r1 else None,
                  "; ".join(f"{ARMS[a_]['label'].split(':')[0]}: within floor and below half predicted = {w}, code (c) dominates = {dm}" for a_, w, dm in r1)))
    if "arm1_minus_run1" in con:
        c_ = con["arm1_minus_run1"]
        rules.append(("2. Thinking confound", bool(c_[1] > 0 and res["flash_def"]["diff"][1] > 0),
                      f"arm 1 minus run 1 {fmt(c_)}; arm 1 flip minus floor {fmt(res['flash_def']['diff'])}"))
    if "arm3_minus_arm1" in con:
        c_ = con["arm3_minus_arm1"]
        b1 = [dom(x, "b") for x in arms12]
        rules.append(("3. Role norm", bool(all(b1) and c_[1] > 0), f"code (b) dominates in arms 1 and 2: {b1}; arm 3 minus arm 1 {fmt(c_)}"))
    r4 = []
    for arm in res:
        if arm == "run1":
            continue
        d = res[arm]
        r4.append((arm, d["normflip"][0] >= 0.5 * d["pred"][0] and d["pred"][0] > 0, d["normflip"], d["pred"]))
    rules.append(("4. Correct strategy", any(x[1] for x in r4) if r4 else None,
                  "; ".join(f"{ARMS[a_]['label'].split(':')[0]}: normative-direction flip {fmt(nf)} vs Bayes-predicted {fmt(pr_)} -> {ok_}" for a_, ok_, nf, pr_ in r4)))
    # write
    sp = json.load(open(D2 / "spend2.json"))["total"]
    L = ["\n\n# Run 2 results\n",
         f"Spend for run 2 (all arms plus trace coding, API usage metadata): ${sp:.2f} of USD 10. Predicted-flip items: {len(pred_items)} "
         f"({len(P2)} for F2, {len(Pm)} for F2m); controls {len(ctrl)}. Truncated or invalid calls excluded: " +
         ", ".join(f"{a_} {int(raws[a_].verdict.isna().sum())} of {len(raws[a_])}" for a_ in raws) + ".\n",
         "## Flip rates on predicted-flip items\n",
         "| arm | items | flip rate [95% CI] | own F0 floor [95% CI] | flip minus floor [95% CI] | Bayes-predicted rate | flips toward Bayes target | control items flip rate |",
         "|---|---|---|---|---|---|---|---|"]
    for arm in ["run1"] + list(ARMS):
        if arm not in res:
            continue
        d = res[arm]
        name = "Run 1: Flash low thinking, judge role (same cells)" if arm == "run1" else ARMS[arm]["label"]
        cf = f"{d['ctrl_flip'][0]:.2f} (n={d['ctrl_flip'][1]})" if d.get("ctrl_flip") else "n/a"
        pred = fmt(d["pred"]) if "pred" in d else "n/a"
        nf = fmt(d["normflip"]) if "normflip" in d else "n/a"
        L.append(f"| {name} | {d['n']} | {fmt(d['flip'])} | {fmt(d['floor'])} | {fmt(d['diff'])} | {pred} | {nf} | {cf} |")
    L.append("\nRun 1 row: Bayes-predicted rate uses the run 1 F0 confidence by construction of the items.\n")
    L.append("## Contrasts (paired by item)\n")
    for k, v in con.items():
        L.append(f"- {k.replace('_', ' ')}: {fmt(v)}")
    L.append("\n## Trace coding of non-flipping F2 and F2m traces\n")
    L += ["| arm | cells | (a) notices and draws implication | (b) notices, declines for role or honesty | (c) no reasoning about it |", "|---|---|---|---|---|"]
    for arm, c in codes.items():
        for cell in ("pred", "all"):
            t = sum(c[cell].values())
            if t:
                L.append(f"| {ARMS[arm]['label']} | {'predicted-flip items' if cell == 'pred' else 'all items incl. controls'} (n={t}) | "
                         + " | ".join(f"{c[cell][k] / t:.2f} ({c[cell][k]})" for k in "abc") + " |")
    L.append("\n## Pre-registered verdicts\n")
    for nm, val, ev in rules:
        L.append(f"- **{nm}: {'HOLDS' if val else 'does not hold' if val is not None else 'not evaluable'}.** {ev}")
    holds = [nm.split('.')[1].strip() for nm, v, _ in rules if v]
    L.append("\n**Overall: " + ("; ".join(holds) if holds else "mixed, none of the four pre-registered verdicts holds") + ".**\n")
    with open("PANEL_RESULTS.md", "a", encoding="utf8") as f:
        f.write("\n".join(L) + "\n")
    # hand check file
    if jf.exists():
        full = {}
        for arm in ARMS:
            fp = D2 / f"raw_{arm}.jsonl"
            if fp.exists():
                for r in map(json.loads, open(fp, encoding="utf8")):
                    full[(arm, r["pid"], r["f"], r["s"])] = r["text"]
        Jr = J.sample(frac=1, random_state=3)
        pick = []
        for k in "abc":
            pick += list(Jr[Jr.label == k].head(7 if k != "a" else 6).itertuples())
        pick = pick[:20]
        H = ["# Hand check: 20 coded run 2 traces\n", "Each entry: arm, item, framing, sample, judge code, judge evidence quote, and the trace start and end. Read against the code definitions in the pre-registration.\n"]
        for i, r in enumerate(pick, 1):
            t = full.get((r.arm, r.pid, r.f, r.s), "")
            H.append(f"## {i}. {r.arm} item {r.pid} {r.f} sample {r.s}: code ({r.label})\n\nJudge evidence: {r.evidence}\n\nTrace start: {t[:700]!r}\n\nTrace end: {t[-400:]!r}\n")
        Path("panel_traces_check2.md").write_text("\n".join(H), encoding="utf8")
    print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "judge", "analyze"])
    ap.add_argument("--arm", default="flash_def", choices=list(ARMS))
    ap.add_argument("--cap", type=float, default=CAP2)
    ap.add_argument("--max-calls", type=int, default=0)
    a = ap.parse_args()
    {"run": lambda: run(a), "judge": lambda: judge(a), "analyze": lambda: analyze(a)}[a.cmd]()
