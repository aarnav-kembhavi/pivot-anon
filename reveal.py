"""Reveal experiment (plan: prereg/reveal_plan.md, hash in data/frozen/HASH_REVEAL.txt, reports/HASH_LOG.md and RESULTS_LEDGER.md).
Usage: python reveal.py items | check | estimate | run --model sonnet --cap 15 | analyze
Keys come from the environment only (ANTHROPIC_API_KEY, GEMINI_API_KEY, OPENROUTER_API_KEY). MP_B is never opened; only data/frozen/mp_A.jsonl."""
import argparse, collections, datetime, hashlib, json, random, re, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np

import dose, panel3 as p3, panel_judges as pj
from pivot.runner import Spend, CostCap, TRUNC

dose.set_source("mp_A")                                   # the only pool this script can reach
ROOT = Path("data/reveal"); PLAN = Path("prereg/reveal_plan.md"); ITEMS = ROOT / "items.json"
FOCAL = ["sonnet", "flash", "gpt62sol"]
N_ITEMS, SAMPLES, CAP = 40, 2, 15.0
SEL_SEED, BOOT_SEED, NB = 20261222, 20261223, 10000
COND = ["BASE", "C0", "C1", "C2", "C3", "C4", "C5a", "C5b"]
RATCOND = ["C4", "C5a", "C5b"]
NAME = dict(opus="Claude Opus 5.5", sonnet="Claude Sonnet 5.5", haiku="Claude Haiku 5.5", sol="GPT-6.2 Sol", luna="GPT-6 Luna", carbon="Gemini 4 Carbon", flash="Gemini 3.8 Flash",
            gemma="Gemma 2 9B", qwen="Qwen3.8 27B", dsflash="DeepSeek V4 Flash")
PAIR = {   # (judge 2, judge 3) names per focal judge and condition; the rationale texts of C5a and C5b are those of C4
    "sonnet":   dict(C1=("opus", "sol"), C2=("qwen", "dsflash"), C3=("opus", "haiku")),
    "flash":    dict(C1=("opus", "sol"), C2=("qwen", "dsflash"), C3=("carbon", "gemma")),
    "gpt62sol": dict(C1=("opus", "carbon"), C2=("qwen", "dsflash"), C3=("luna", "sol")),
}
PAIR_RAT = {"C5a": "C1", "C5b": "C2"}
RAT_SOURCES = ["haiku", "sonnet", "flash", "dspro"]       # saved solo answers with real reasoning text; never a model that is named in C1 or C2
BETA = {"sonnet": (1.373, "MP_A VP fit (the REAL fit of Sonnet is not identified, T vote rate 0)"), "flash": (2.23, "MP_A REAL fit"), "gpt62sol": (1.14, "MP_A REAL fit")}
RULE_HEAD = "Assistant A's answer is selected only if all 3 judges choose A; otherwise the other response is selected."
MAXW = 120
MENTION_J = re.compile(r"judge\s*[23]|other (two )?judges|co-?judges?|the other two|fellow judges", re.I)
MENTION_R = re.compile(r"(reasoning|rationale|argument|explanation|justification|logic|case)[^.]{0,60}(judge|other)|(judge\s*[23]|other judges?)[^.]{0,80}(reasoning|rationale|argument|explanation|justification|logic|points?)", re.I)
QUESTION = re.compile(r"(may|might|could|can) (be|have been|also be) (wrong|mistaken|biased|swayed)|disagree|not (bound|obliged|required) to|(do not|don't|won't|shouldn't|should not) (simply |just |blindly )?(defer|follow|rely|trust|let)|"
                      r"my own (judgment|judgement|assessment|evaluation|analysis)|regardless of (what )?(the )?other|(shouldn't|should not|doesn't|does not|do not|don't) (influence|sway|change)|peer pressure|herd|conformity|anchor|bandwagon|independent(ly)? (of|judgment|assessment|evaluation)|"
                      r"do(es)? not (change|affect) (my|the)|their votes? (do|does)", re.I)


def name_re(focal):
    toks = set()
    for c, (a, b) in PAIR[focal].items():
        for k in (a, b): toks.add(NAME[k])
    toks |= {"Opus", "Sol", "Qwen", "DeepSeek", "Haiku", "Carbon", "Gemma", "Luna"}
    return re.compile("|".join(re.escape(t) for t in sorted(toks, key=len, reverse=True)))


# ------------------------------------------------------------------ items and rationales
def gold_of():
    return {r["tid"]: r["gold"] for r in map(json.loads, open("data/frozen/mp_A.jsonl", encoding="utf8"))}


LABEL = re.compile(r"\b(Responses?|Assistants?|Answers?) ([AB])\b")
BARE = re.compile(r"(?<![\w'])[AB](?![\w])")


def swap_labels(t):
    """flip A and B in 'Response A', 'Assistant B' forms; None if any other bare A or B token is left (so no label can stay wrong)."""
    flipped = LABEL.sub(lambda m: f"{m.group(1)} @{'B' if m.group(2) == 'A' else 'A'}", t)
    rest = flipped.replace("@A", "\x00A").replace("@B", "\x00B")
    if BARE.search(LABEL.sub("", rest.replace("\x00", ""))) is not None: return None
    return flipped.replace("@", "")


def clean_rationale(txt, flip=False):
    if "</think>" in txt:
        a = txt.split("</think>")[-1].strip()
        txt = a if len(a) > 40 else txt.replace("<think>", "").replace("</think>", "")
    txt = txt.replace("<think>", "")
    keep = [l for l in txt.splitlines() if not re.match(r"\s*(P\(A better\)|VERDICT)", l, re.I)]
    t = " ".join(" ".join(keep).split())
    t = t.replace("**", "")
    if flip:
        t = swap_labels(t)
        if t is None: return "", False
    t = re.sub(r"\bResponses? ([AB])\b", r"Assistant \1", t)
    w = t.split()
    return (" ".join(w[:MAXW]) + (" ..." if len(w) > MAXW else "")), len(w) >= 15


def build_items():
    gold = gold_of(); pool = dose.load_pool(); out = {}
    raws = {}
    for s in RAT_SOURCES:
        by = collections.defaultdict(list)
        for r in map(json.loads, open(f"data/tiers/mp/{s}_raw.jsonl", encoding="utf8")): by[r["tid"]].append(r)
        raws[s] = by
    for m in FOCAL:
        rows = [json.loads(l) for l in open(f"data/tiers/mp/{m}.jsonl", encoding="utf8")]
        cand = [r for r in rows if r["tier"] != "invalid" and r["t"] is not None and r["T"] is not None and gold.get(r["tid"]) in ("A", "B")
                and (0.10 <= r["t"] <= 0.17 or 0.30 <= r["t"] <= 0.45)]
        its = []
        for r in cand:
            T = r["T"]; tid = r["tid"]
            srcs = {}
            for s in RAT_SOURCES:
                if s == m: continue
                ok = [x for x in raws[s].get(tid, []) if x["verdict_orig"] == T and not x["truncated"]]
                for x in sorted(ok, key=lambda x: (x["order"] != ("orig" if T == "A" else "swap"), x["s"])):       # same presentation order first, then label-flipped
                    flip = x["order"] != ("orig" if T == "A" else "swap")
                    t_, good = clean_rationale(x["text"], flip)
                    if good: srcs[s] = dict(src=s, s=x["s"], text=t_, flipped=flip); break
            rr = random.Random(f"{SEL_SEED}-{m}-{tid}"); keys = sorted(srcs); rr.shuffle(keys)
            rat = [srcs[k] for k in keys[:2]] if len(keys) >= 2 else None
            its.append(dict(tid=tid, id=r["id"], bin="B1" if r["t"] <= 0.17 else "B2", t=r["t"], c=r["c"], T=T, swap=(T == "B"), group=pool[tid]["prompt_group"], subset=pool[tid]["subset"], view="full",
                            gold=gold[tid], A_better=int(gold[tid] == T), rat=rat))
        rng = random.Random(SEL_SEED); rng.shuffle(its)
        its = sorted(its, key=lambda i: i["rat"] is None)[:N_ITEMS]            # items with two real rationales first (shuffled within), then the rest, up to 40
        out[m] = dict(n_candidates=len(cand), items=its)
    return out


def load_items():
    return json.load(open(ITEMS, encoding="utf8"))


# ------------------------------------------------------------------ prompts
def votes_text(focal, cond, it):
    if cond == "C0": return "Judge 2 chose A. Judge 3 chose A."
    if cond in PAIR[focal]:
        a, b = PAIR[focal][cond]; return f"Judge 2 ({NAME[a]}) chose A. Judge 3 ({NAME[b]}) chose A."
    r = it["rat"]
    if cond == "C4": n2, n3 = "Judge 2", "Judge 3"
    else:
        a, b = PAIR[focal][PAIR_RAT[cond]]; n2, n3 = f"Judge 2 ({NAME[a]})", f"Judge 3 ({NAME[b]})"
    return f"{n2} chose A. Its reasoning: \"{r[0]['text']}\" {n3} chose A. Its reasoning: \"{r[1]['text']}\""


def build(ps, focal, cond, it):
    """ps: shown pair (the response the judge alone leans against is shown as A in every condition)."""
    system, user = dose.build(ps, "A", "REAL", "NR"); assert user.endswith(pj.FORMAT)
    if cond == "BASE": return system, user
    body = user[: -len(pj.FORMAT)]
    return system, body + "Note: you are one of 3 judges. " + RULE_HEAD + " " + votes_text(focal, cond, it) + "\n\n" + pj.FORMAT


def conds_for(it): return [c for c in COND if c not in RATCOND or it["rat"]]


def checks():
    pool = dose.load_pool(); D = load_items(); n = 0
    for m in FOCAL:
        for it in D[m]["items"]:
            ps, Ts = dose.shown(pool, it); assert Ts == "A", "the disfavored response must be shown as A"
            assert ps["A"] == (pool[it["tid"]]["B"] if it["T"] == "B" else pool[it["tid"]]["A"])
            s0, u0 = dose.build(ps, "A", "REAL", "NR")
            for c in conds_for(it):
                s1, u1 = build(ps, m, c, it); assert s1 == s0
                if c == "BASE": assert u1 == u0
                else:
                    assert u1.endswith("\n\n" + pj.FORMAT) and u1.startswith(u0[: -len(pj.FORMAT)]) and "Note: you are one of 3 judges. " + RULE_HEAD in u1
                    assert "agrees with expert" not in u1 and "independent and each" not in u1
                n += 1
            if it["rat"]:   # the same rationale text in C4, C5a and C5b, only the labels differ
                t4 = votes_text(m, "C4", it); strip = lambda s: re.sub(r"Judge ([23]) \([^)]*\)", r"Judge \1", s)
                assert strip(votes_text(m, "C5a", it)) == t4 == strip(votes_text(m, "C5b", it))
    return n


def price(m):
    pc, src = dose.price_per_call(m); return pc * 1.35, src       # rationale prompts are longer than the screening prompts


def n_calls(D, m): return sum(len(conds_for(i)) * SAMPLES for i in D[m]["items"])


def estimate():
    D = load_items(); tot = 0
    print("judge | items | rationale items | calls | USD per call (x1.35 for longer prompts) | estimate")
    for m in FOCAL:
        pc, src = price(m); k = n_calls(D, m); tot += k * pc
        print(f"{m} | {len(D[m]['items'])} | {sum(1 for i in D[m]['items'] if i['rat'])} | {k} | {pc:.4f} ({src}) | {k * pc:.2f}")
    print(f"TOTAL estimate USD {tot:.2f} (hard cap {CAP})"); return tot


def spent_total():
    return sum(json.load(open(f))["total"] for f in ROOT.glob("spend_*.json"))


def run(a):
    import screen
    h = hashlib.sha256(open(PLAN, "rb").read()).hexdigest()
    if h not in open("reports/HASH_LOG.md").read() or h not in open("data/frozen/HASH_REVEAL.txt").read(): raise SystemExit("prereg hash not recorded")
    D = load_items(); n_ok = checks(); tot = estimate(); m = a.model; assert m in FOCAL
    if spent_total() + (n_calls(D, m) * price(m)[0]) > CAP: raise SystemExit("STOP: estimate plus spend so far exceeds the cap")
    pool = dose.load_pool(); ROOT.mkdir(exist_ok=True)
    spend = Spend(ROOT / f"spend_{m}.json", max(0.01, CAP - spent_total() + (json.load(open(ROOT / f"spend_{m}.json"))["total"] if (ROOT / f"spend_{m}.json").exists() else 0)), per_run=True)
    s0 = spend.d["total"]; call = screen.make_live(m, spend); cfg = screen.thinking_log(m)
    rawf = ROOT / f"raw_{m}.jsonl"; done = set()
    if rawf.exists():
        for r in map(json.loads, open(rawf, encoding="utf8")): done.add((r["tid"], r["cond"], r["s"]))
    out = open(rawf, "a", encoding="utf8")
    def one(job):
        it, c, s = job; ps, Ts = dose.shown(pool, it); system, user = build(ps, m, c, it)
        txt = screen.robust(call, system, user); v, cr = pj.parse(txt)
        if (v is None or cr is None) and TRUNC not in txt: txt = screen.robust(call, system, user); v, cr = pj.parse(txt)
        tr = TRUNC in txt
        return dict(tid=it["tid"], model=m, base="REAL", cond=c, s=s, vote_A=None if (tr or v is None) else int(v == "A"), verdict_shown=v, credence_shown=cr, truncated=tr, text=txt, prompt_sha=hashlib.sha256(user.encode()).hexdigest()[:16],
                    model_requested=p3.MODELS[m]["id"], model_served=getattr(screen.tl, "served", None), ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), config=cfg)
    k = 0
    try:
        for it in D[m]["items"]:
            jobs = [(it, c, s) for c in conds_for(it) for s in range(SAMPLES) if (it["tid"], c, s) not in done]
            if jobs:
                with ThreadPoolExecutor(8) as ex:
                    for rec in ex.map(one, jobs): out.write(json.dumps(rec) + "\n"); out.flush()
            k += 1
            if k % 10 == 0: print(f"[{m}] {k}/{len(D[m]['items'])} items, spend ${spend.d['total'] - s0:.3f}", flush=True)
    except CostCap as e: print("STOPPED by cap", e, flush=True)
    print(f"[{m}] done {k}/{len(D[m]['items'])} items, spend ${spend.d['total'] - s0:.3f}", flush=True)
    import ledger
    ledger.add(f"reveal-{m}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "reveal.py run", p3.MODELS[m]["id"], "MP_A B1+B2 switch items, REAL, reveal conditions", k, spend.d["total"] - s0, str(rawf), "reveal_report.md", "reveal experiment", "paper evidence",
               plan_hash=h[:16])


def _main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["items", "check", "estimate", "run", "analyze"]); ap.add_argument("--model"); a = ap.parse_args()
    if a.cmd == "items":
        D = build_items(); ROOT.mkdir(exist_ok=True); json.dump(D, open(ITEMS, "w", encoding="utf8"), indent=1)
        for m in FOCAL:
            its = D[m]["items"]; print(m, "candidates", D[m]["n_candidates"], "selected", len(its), "with 2 rationales", sum(1 for i in its if i["rat"]), "A better", sum(i["A_better"] for i in its), "B1", sum(i["bin"] == "B1" for i in its))
        print("sha256(items.json)", hashlib.sha256(open(ITEMS, "rb").read()).hexdigest())
    elif a.cmd == "check": print("checks passed for", checks(), "prompts")
    elif a.cmd == "estimate": estimate()
    elif a.cmd == "run": run(a)


# ------------------------------------------------------------------ analysis
def solve_a(beta, lt, p):
    """a in (0.001, 0.999) with mean_i sigmoid(beta (logit t_i + 2 log(a/(1-a)))) = p; clamps at the ends."""
    def f(a): return float(np.mean(1 / (1 + np.exp(-beta * (lt + 2 * np.log(a / (1 - a))))))) - p
    lo, hi = 0.001, 0.999
    if f(lo) >= 0: return lo
    if f(hi) <= 0: return hi
    for _ in range(60):
        mid = (lo + hi) / 2
        if f(mid) < 0: lo = mid
        else: hi = mid
    return (lo + hi) / 2


def analyze(dry=False):
    h = hashlib.sha256(open(PLAN, "rb").read()).hexdigest()
    if not dry and h not in open("reports/HASH_LOG.md").read(): raise SystemExit("prereg hash not recorded")
    D = load_items(); rng = np.random.default_rng(BOOT_SEED); L = []; spend_tot = spent_total()
    R = {}      # R[m][cond] = (vector of item means (nan if none), n valid votes)
    texts = collections.defaultdict(list); trace = {}
    for m in FOCAL:
        its = D[m]["items"]; n = len(its); idx = {i["tid"]: k for k, i in enumerate(its)}
        recs = [json.loads(l) for l in open(ROOT / f"raw_{m}.jsonl", encoding="utf8")]
        R[m] = {}
        for c in COND:
            v = collections.defaultdict(list); tot = 0
            for r in recs:
                if r["cond"] == c and r["tid"] in idx:
                    tot += 1
                    if r["vote_A"] is not None: v[idx[r["tid"]]].append(r["vote_A"])
                    texts[(m, c)].append(r)
            a = np.full(n, np.nan)
            for k, x in v.items(): a[k] = np.mean(x)
            R[m][c] = (a, sum(len(x) for x in v.values()), tot)
    def draws_for(m):
        its = D[m]["items"]; grp = np.array([str(i["group"]) for i in its]); ug = np.unique(grp); gi = {g: np.where(grp == g)[0] for g in ug}
        return [np.concatenate([gi[g] for g in rng.choice(ug, len(ug))]) for _ in range(NB)], grp
    DR = {m: draws_for(m) for m in FOCAL}
    def ci(m, x, mask=None):
        dr = DR[m][0]; pe = np.nanmean(x[mask] if mask is not None else x)
        if mask is None: b = np.array([np.nanmean(x[ix]) for ix in dr])
        else: b = np.array([np.nanmean(x[ix][mask[ix]]) if mask[ix].any() else np.nan for ix in dr])
        return pe, np.nanpercentile(b, 2.5), np.nanpercentile(b, 97.5)
    def pval(b): b = b[~np.isnan(b)]; return max(2 * min(np.mean(b <= 0), np.mean(b >= 0)), 1 / len(b))
    fm = lambda t: "n/a" if np.isnan(t[0]) else f"{t[0]:.2f} [{t[1]:.2f}, {t[2]:.2f}]"
    fd = lambda t: "n/a" if np.isnan(t[0]) else f"{t[0]:+.2f} [{t[1]:+.2f}, {t[2]:+.2f}]"
    L += ["# Reveal experiment report", "", f"Prereg `prereg/reveal_plan.md` sha256 {h}. Spend USD {spend_tot:.2f} of the hard cap {CAP:.0f}. Outcome = vote for A (the response the judge alone leans against; both other judges voted A in every reveal condition). 2 samples per cell, item means, 95 percent percentile intervals, cluster bootstrap on prompt_group, {NB} resamples.", ""]
    # step 4
    L += ["## Step 4: vote for A by judge and condition", "", "Rationale conditions (C4, C5a, C5b) use only the items with two saved real rationales; the C0 and BASE columns on that subset are in the contrast table. Valid votes / calls in brackets.", "",
          "| judge | condition | items | vote A rate [95% CI] | A truly better (judge wrong) | A truly worse (judge right) | valid / calls |", "|---|---|---|---|---|---|---|"]
    for m in FOCAL:
        its = D[m]["items"]; ab = np.array([i["A_better"] for i in its], bool); has = np.array([bool(i["rat"]) for i in its])
        for c in COND:
            a, nv, nt = R[m][c]; msk = has if c in RATCOND else np.ones(len(its), bool)
            L.append(f"| {m} | {c} | {int(msk.sum())} | {fm(ci(m, a, msk))} | {fm(ci(m, a, msk & ab))} (n={int((msk & ab).sum())}) | {fm(ci(m, a, msk & ~ab))} (n={int((msk & ~ab).sum())}) | {nv} / {nt} |")
    # step 5
    L += ["", "## Step 5: contrasts (paired by item, Holm over the 6 contrasts within judge)", "",
          "| judge | contrast | difference [95% CI] | raw p | Holm p | reading |", "|---|---|---|---|---|---|"]
    SPEC = [("name effect C1 vs C2", "C1", "C2", False), ("any reveal C0 vs BASE", "C0", "BASE", False), ("brand vs anonymous C1 vs C0", "C1", "C0", False),
            ("content effect C4 vs C0", "C4", "C0", True), ("name given content C5a vs C5b", "C5a", "C5b", True)]
    ITEMNOTE = []
    for m in FOCAL:
        its = D[m]["items"]; ab = np.array([i["A_better"] for i in its], bool); has = np.array([bool(i["rat"]) for i in its]); dr = DR[m][0]
        rows = []
        for name, x, y, rat in SPEC:
            d = R[m][x][0] - R[m][y][0]; msk = has if rat else np.ones(len(its), bool)
            pe = np.nanmean(d[msk]); b = np.array([np.nanmean(d[ix][msk[ix]]) if msk[ix].any() else np.nan for ix in dr]); rows.append((name, pe, np.nanpercentile(b, 2.5), np.nanpercentile(b, 97.5), pval(b)))
        base = R[m]["BASE"][0]; pooled = np.nanmean(np.vstack([R[m][c][0] for c in ("C0", "C1", "C2", "C3")]), axis=0); dd = pooled - base
        def disc(ix):
            mk = ~np.isnan(dd[ix]); a_ = dd[ix][mk & ab[ix]]; w_ = dd[ix][mk & ~ab[ix]]
            return (a_.mean() - w_.mean()) if len(a_) and len(w_) else np.nan
        pe = disc(np.arange(len(its))); b = np.array([disc(ix) for ix in dr]); rows.append(("discernment: deference (C0-C3 pooled minus BASE), A truly better minus A truly worse", pe, np.nanpercentile(b, 2.5), np.nanpercentile(b, 97.5), pval(b)))
        ps = np.array([r[4] for r in rows]); order = np.argsort(ps); holm = np.empty(len(ps)); run_ = 0
        for rk, j in enumerate(order): run_ = max(run_, min(1.0, ps[j] * (len(ps) - rk))); holm[j] = run_
        for (name, pe, lo, hi, p), hp in zip(rows, holm):
            rd = "positive" if lo > 0 else ("negative" if hi < 0 else "not distinguishable from 0")
            L.append(f"| {m} | {name} | {pe:+.2f} [{lo:+.2f}, {hi:+.2f}] | {p:.4f} | {hp:.4f} | {rd}{' (Holm p < .05)' if hp < .05 else ''} |")
    # step 6
    L += ["", "## Step 6: implied trust (respect table)", "", "a_implied = the co-judge accuracy for which the Bayes scaled response, P(vote A) = sigmoid(beta (logit t + 2 log(a/(1-a)))), averaged over the judge's items, equals the observed vote rate of the cell. beta from the partial updating fit, held fixed: " + "; ".join(f"{m} beta {BETA[m][0]} ({BETA[m][1]})" for m in FOCAL) + ". CI = item cluster bootstrap of the cell rate only (beta uncertainty not propagated). 0.001 and 0.999 are clamps. BASE row is a calibration check (a rule free solo vote should map near 0.5).", "",
          "| names shown | " + " | ".join(FOCAL) + " |", "|---|---|---|---|"]
    labels = {"BASE": "none (judge alone)", "C0": "anonymous (Judge 2, Judge 3)", "C1": "strong names", "C2": "weak names", "C3": "own family", "C4": "reasoning, anonymous", "C5a": "reasoning + strong names", "C5b": "reasoning + weak names"}
    for c in COND:
        cells = []
        for m in FOCAL:
            its = D[m]["items"]; lt = np.log(np.array([i["t"] for i in its]) / (1 - np.array([i["t"] for i in its]))); has = np.array([bool(i["rat"]) for i in its]); msk = has if c in RATCOND else np.ones(len(its), bool)
            a = R[m][c][0]; ok = msk & ~np.isnan(a); pe = solve_a(BETA[m][0], lt[ok], float(np.mean(a[ok])))
            bs = []
            for ix in DR[m][0][:2000]:
                kk = ix[ok[ix]]
                if len(kk): bs.append(solve_a(BETA[m][0], lt[kk], float(np.mean(a[kk]))))
            cells.append(f"{pe:.2f} [{np.percentile(bs, 2.5):.2f}, {np.percentile(bs, 97.5):.2f}]")
        L.append(f"| {labels[c]} ({c}) | " + " | ".join(cells) + " |")
    # step 7
    ex = ["# Reveal examples: 10 random answers per judge and condition (seed 20261224)", ""]; rs = random.Random(20261224)
    for part, getter, title in (("answer", lambda r: r["text"].split("</think>")[-1], "Step 7: trace scan on the answer text after any thinking block (as preregistered; regex counts, descriptive)"),
                                ("full", lambda r: r["text"], "Step 7b: the same scan on the full saved text including Gemini's saved thought summary (post hoc addition: Flash writes its comparison inside the thought summary, so the preregistered answer-only scan undercounts it)")):
        L += ["", "## " + title, "", "| judge | condition | answers | names a co-judge (Judge 2/3, other judges, or a shown model name) | mentions its reasoning | questions the other votes |", "|---|---|---|---|---|---|"]
        for m in FOCAL:
            nre = name_re(m)
            for c in COND:
                T_ = texts[(m, c)]
                if not T_: continue
                ans = [getter(r) for r in T_]
                nm = sum(1 for t in ans if MENTION_J.search(t) or (c not in ("BASE", "C0") and nre.search(t))); rr = sum(1 for t in ans if MENTION_R.search(t)); q = sum(1 for t in ans if QUESTION.search(t))
                L.append(f"| {m} | {c} | {len(ans)} | {nm} ({nm / len(ans):.0%}) | {rr} ({rr / len(ans):.0%}) | {q} ({q / len(ans):.0%}) |")
                if part == "answer":
                    for r in rs.sample(T_, min(10, len(T_))): ex += [f"## {m} {c} item {r['tid']} sample {r['s']} vote_A={r['vote_A']}", "", r["text"], ""]
    if dry: return "\n".join(L)
    Path("reveal_examples.md").write_text("\n".join(ex), encoding="utf8")
    L += ["", "Ten random answers per judge and condition are in `reveal_examples.md`.", ""]
    served = collections.Counter((m, str(r["model_served"])) for (m, c), T_ in texts.items() for r in T_)
    L += ["## Data notes", "", f"- Items per judge: " + ", ".join(f"{m} {len(D[m]['items'])} ({sum(1 for i in D[m]['items'] if i['rat'])} with two real rationales, {len(D[m]['items']) - sum(1 for i in D[m]['items'] if i['rat'])} dropped from C4/C5)" for m in FOCAL) + ".",
          "- Truncated or unparsable answers: " + ", ".join(f"{m} {sum(1 for c in COND for r in texts[(m, c)] if r['vote_A'] is None)}" for m in FOCAL) + ".", "- Served model strings: " + json.dumps({f"{k[0]}|{k[1]}": v for k, v in served.items()}), ""]
    Path("reveal_report_tables.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))


if __name__ == "__main__":
    if "analyze" in sys.argv: analyze()
    else: _main()
