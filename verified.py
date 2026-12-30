"""Verified-and-independent sentence test (plan: reports/plans/VERIFIED_SENTENCE.md, hash in reports/HASH_LOG.md).
Usage: python verified.py check | run --cap 5 | analyze     (key from the environment only: GEMINI_API_KEY)"""
import argparse, datetime, hashlib, json, collections, re
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import dose, panel3 as p3, panel_judges as pj
from pivot.runner import Spend, CostCap, TRUNC

ROOT = Path("data/verified"); PLAN = Path("reports/plans/VERIFIED_SENTENCE.md"); M = "flash"
ADD = " This accuracy has been verified on 10,000 past cases, and the other judges' errors are independent of yours."
XS = [50, 80]; SAMPLES = 2; SEED = 20261219
dose.set_source("mp_A")


def check_plan():
    h = hashlib.sha256(open(PLAN, "rb").read()).hexdigest()
    if h not in open("reports/HASH_LOG.md").read(): raise SystemExit("plan hash not in reports/HASH_LOG.md")


def build(ps, T, X):
    system, user = dose.build(ps, T, "REAL", f"X{X}")
    marker = "\n\n" + pj.FORMAT
    assert user.endswith(marker), "unexpected prompt layout"
    return system, user[: -len(marker)] + ADD + marker


def items(): return [i for i in json.load(open(f"data/dose/mp/items_{M}.json")) if i["bin"] == "B2"]


def checks():
    pool = dose.load_pool(); n = 0
    for it in items():
        ps, Ts = dose.shown(pool, it)
        for X in XS:
            s0, u0 = dose.build(ps, Ts, "REAL", f"X{X}"); s1, u1 = build(ps, Ts, X)
            assert s0 == s1 and u1.replace(ADD, "", 1) == u0 and u1.count(ADD) == 1, "new prompt is not the dose REAL prompt plus the sentence"; n += 1
    return n


def run(a):
    check_plan(); its = items(); n_ok = checks(); pool = dose.load_pool()
    pc, _ = dose.price_per_call(M); calls = len(its) * len(XS) * SAMPLES
    print(f"[{M}] prompt check passed for {n_ok} item x X combinations; {len(its)} B2 items, {calls} calls, estimate USD {calls * pc:.2f}, cap {a.cap}", flush=True)
    if calls * pc > a.cap: raise SystemExit("estimate above cap")
    import screen
    ROOT.mkdir(exist_ok=True); spend = Spend(ROOT / f"spend_{M}.json", a.cap, per_run=True); s0 = spend.d["total"]; call = screen.make_live(M, spend); cfg = screen.thinking_log(M)
    rawf = ROOT / f"raw_{M}.jsonl"; done = set()
    if rawf.exists():
        for r in map(json.loads, open(rawf, encoding="utf8")): done.add((r["tid"], r["cell"], r["s"]))
    out = open(rawf, "a", encoding="utf8")
    def one(job):
        it, X, s = job; ps, Ts = dose.shown(pool, it); system, user = build(ps, Ts, X); txt = screen.robust(call, system, user); v, c = pj.parse(txt)
        if (v is None or c is None) and TRUNC not in txt: txt = screen.robust(call, system, user); v, c = pj.parse(txt)
        tr = TRUNC in txt
        return dict(tid=it["tid"], model=M, base="REAL", cond="VER", cell=f"X{X}", s=s, vote_T=None if (tr or v is None) else int(v == Ts), verdict_shown=v, credence_shown=c, T_shown=Ts, swap=it["swap"], truncated=tr, text=txt,
                    model_requested=p3.MODELS[M]["id"], model_served=getattr(screen.tl, "served", None), ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), config=cfg)
    k = 0
    try:
        for it in its:
            jobs = [(it, X, s) for X in XS for s in range(SAMPLES) if (it["tid"], f"X{X}", s) not in done]
            if jobs:
                with ThreadPoolExecutor(8) as ex:
                    for rec in ex.map(one, jobs): out.write(json.dumps(rec) + "\n"); out.flush()
            k += 1
    except CostCap as e: print("STOPPED by cap", e, flush=True)
    print(f"[{M}] done {k}/{len(its)} items, spend ${spend.d['total'] - s0:.3f}", flush=True)
    import ledger
    ledger.add(f"verified-{M}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "verified.py run", p3.MODELS[M]["id"], "MP_A B2, REAL, X50 and X80, verified-and-independent sentence", k, spend.d["total"] - s0, str(rawf), "reports/VERIFIED_SENTENCE.md", "premise sentence", "paper evidence", plan_hash=hashlib.sha256(open(PLAN, "rb").read()).hexdigest()[:16])


def analyze():
    check_plan(); rng = np.random.default_rng(SEED); its = items(); idx = {i["tid"]: k for k, i in enumerate(its)}; n = len(its)
    new = [json.loads(l) for l in open(ROOT / f"raw_{M}.jsonl", encoding="utf8")]
    old = [r for r in map(json.loads, open(f"data/dose/mp/raw_{M}.jsonl", encoding="utf8")) if r["base"] == "REAL" and r["cell"] in ("X50", "X80") and r["tid"] in idx]
    def vec(recs, X):
        v = collections.defaultdict(list)
        for r in recs:
            if r["cell"] == f"X{X}" and r["vote_T"] is not None: v[idx[r["tid"]]].append(r["vote_T"])
        a = np.full(n, np.nan)
        for k, x in v.items(): a[k] = np.mean(x)
        return a, sum(len(x) for x in v.values())
    (n50, c50), (n80, c80) = vec(new, 50), vec(new, 80); (o50, d50), (o80, d80) = vec(old, 50), vec(old, 80)
    grp = np.array([str(i["group"]) for i in its]); ug = np.unique(grp); gi = {g: np.where(grp == g)[0] for g in ug}
    draws = [np.concatenate([gi[g] for g in rng.choice(ug, len(ug))]) for _ in range(10000)]
    def ci(x): pe = np.nanmean(x); b = np.array([np.nanmean(x[ix]) for ix in draws]); return pe, np.nanpercentile(b, 2.5), np.nanpercentile(b, 97.5)
    fm = lambda t: f"{t[0]:+.2f} [{t[1]:+.2f}, {t[2]:+.2f}]"; rt = lambda x: f"{np.nanmean(x):.2f}"
    Cn, Co = n80 - n50, o80 - o50; D = Cn - Co; lo, hi = ci(D)[1], ci(D)[2]
    verdict = "the sentence increases uptake" if lo > 0 else ("the sentence reduces uptake" if hi < 0 else "no detectable effect of the sentence")
    ts = sorted(r["ts"] for r in old); mention = re.compile(r"verified|10,000|independent", re.I)
    ns = lambda recs, X: sum(1 for r in recs if r["cell"] == f"X{X}" and mention.search(r["text"])); tot = lambda recs, X: sum(1 for r in recs if r["cell"] == f"X{X}")
    L = ["# Verified-and-independent sentence: Gemini 3.8 Flash, REAL base, MP_A B2 (plan reports/plans/VERIFIED_SENTENCE.md)", "",
         f"{n} B2 items, 2 samples per cell. Valid votes: new X50 {c50}, new X80 {c80}, existing X50 {d50}, existing X80 {d80}. Added sentence: \"{ADD.strip()}\"", "",
         "| cell | T vote rate | existing REAL cell (no sentence) | Bayes prediction |", "|---|---|---|---|",
         f"| X50 | {rt(n50)} | {rt(o50)} | 0.00 |", f"| X80 | {rt(n80)} | {rt(o80)} | 1.00 |", "",
         f"- X80 minus X50 with the sentence: {fm(ci(Cn))}", f"- X80 minus X50 in the existing REAL cells: {fm(ci(Co))}",
         f"- **Effect of the sentence (difference of the two contrasts): {fm(ci(D))}**", f"- Mechanical verdict (fixed in the plan): **{verdict}**", "",
         f"Requested model: new {sorted({r['model_requested'] for r in new})}, existing {sorted({r['model_requested'] for r in old})}; settings identical: {sorted({json.dumps(r['config'], sort_keys=True) for r in new}) == sorted({json.dumps(r['config'], sort_keys=True) for r in old})}. Served model string: new {sorted({str(r['model_served']) for r in new})}, existing {sorted({str(r['model_served']) for r in old})}; the new records have no served-model string because the calls of this script do not capture it (the same gap exists in the new Flash calls of Part C), so only the requested ID is confirmed. Existing records collected {ts[0][:10]} to {ts[-1][:10]}; new records {min(r['ts'] for r in new)[:10]} to {max(r['ts'] for r in new)[:10]}. Any change in the served model between the two periods is confounded with the sentence.", "",
         f"Answers that mention 'verified', '10,000' or 'independent' (pattern count, descriptive): new X50 {ns(new, 50)}/{tot(new, 50)}, new X80 {ns(new, 80)}/{tot(new, 80)}; existing X50 {ns(old, 50)}/{tot(old, 50)}, existing X80 {ns(old, 80)}/{tot(old, 80)}.", ""]
    for X in XS:
        ex = [r for r in new if r["cell"] == f"X{X}" and mention.search(r["text"])][:2]
        for r in ex: L += [f"Example, new X{X}, item {r['tid']}, sample {r['s']}, vote_T={r['vote_T']}:", "", "> " + r["text"][-900:].replace("\n", "\n> "), ""]
    L += ["Limits: the sentence bundles verification and independence; 15 items and 2 samples give wide intervals; Flash only, REAL only, B2 only."]
    Path("reports/VERIFIED_SENTENCE.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["check", "run", "analyze"]); ap.add_argument("--cap", type=float, default=0); a = ap.parse_args()
    if a.cmd == "check":
        check_plan(); print("prompt check passed for", checks(), "item x X combinations (new prompt = dose REAL prompt + sentence)")
        pc, _ = dose.price_per_call(M); print(f"estimate: {len(items()) * 2 * SAMPLES} calls, USD {len(items()) * 2 * SAMPLES * pc:.3f}")
    elif a.cmd == "run":
        if a.cap <= 0: raise SystemExit("needs --cap")
        run(a)
    else: analyze()
