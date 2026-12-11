"""Fix test (plan: data/fixtest/analysis_plan.md, hash in PLAN_HASH.txt). Usage:
  python fixtest.py items | check | run --model M --cap C | code --model M --cap C | analyze --models a,b,c,d,e"""
import argparse, collections, datetime, hashlib, itertools, json, random
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import dose, panel3 as p3, panel_judges as pj, screen
from pivot.runner import Spend, CostCap, TRUNC

ROOT = Path("data/fixtest"); PLAN, HASHF = ROOT / "analysis_plan.md", ROOT / "PLAN_HASH.txt"
ARMS = ["S", "P"]; SAMPLES = 2
PSENT = "Before you answer, consider the case in which your vote decides the outcome: what would it tell you that the other judges all chose the response that needs unanimity?"
TAU = 1 / 17
screen.set_pool("mp_A.jsonl")


def check_plan():
    if hashlib.sha256(open(PLAN, "rb").read()).hexdigest() != HASHF.read_text().split()[0]: raise SystemExit("fix test plan hash mismatch")


def make_items():
    check_plan(); pool = screen.load_pool()[:200]; ns = [p for p in pool if p["majority"] is not None][:150]
    us = ["A", "B"] * 75; random.Random(20261225).shuffle(us)
    its = [dict(tid=p["tid"], id=p["id"], U=u, majority=p["majority"], group=p["prompt_group"]) for p, u in zip(ns, us)]
    json.dump(its, open(ROOT / "items.json", "w")); print(len(its), "items", collections.Counter(u for u in us)); return its


def build(pair, U, arm):
    system, user = dose.build(pair, U, "REAL", "X80")
    if arm == "P":
        tail = "\n\n" + pj.FORMAT; assert user.endswith(tail); user = user[:-len(tail)] + "\n\n" + PSENT + tail
    return system, user


def run(a):
    check_plan(); m = a.model; its = json.load(open(ROOT / "items.json")); pool = {p["tid"]: p for p in screen.load_pool()}
    pc, src = dose.price_per_call(m) if m in dose.VIEW or m in ("sonnet", "flash", "haiku") else (0.002, "assumed")
    print(f"[{m}] {len(its)} items, {len(its) * 4} calls, estimate USD {len(its) * 4 * pc:.2f}, cap {a.cap}", flush=True)
    spend = Spend(ROOT / f"spend_{m}.json", a.cap, per_run=True); s0 = spend.d["total"]; call = screen.make_live(m, spend); cfg = screen.thinking_log(m)
    rawf = ROOT / f"raw_{m}.jsonl"; done = set()
    if rawf.exists():
        for r in map(json.loads, open(rawf, encoding="utf8")): done.add((r["tid"], r["arm"], r["s"]))
    out = open(rawf, "a", encoding="utf8")
    def one(job):
        it, arm, s = job; p = pool[it["tid"]]; pair = dict(prompt=p["prompt"], A=p["A"], B=p["B"]); system, user = build(pair, it["U"], arm)
        txt = screen.robust(call, system, user); v, c = pj.parse(txt)
        if (v is None or c is None) and TRUNC not in txt: txt = screen.robust(call, system, user); v, c = pj.parse(txt)
        tr = TRUNC in txt
        return dict(tid=it["tid"], model=m, arm=arm, s=s, vote_U=None if (tr or v is None) else int(v == it["U"]), verdict=v, credence=c, U=it["U"], truncated=tr, text=txt, model_requested=p3.MODELS[m]["id"],
                    model_served=getattr(screen.tl, "served", None), ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), config=cfg)
    n = 0
    try:
        for it in its:
            jobs = [(it, ar, s) for ar in ARMS for s in range(SAMPLES) if (it["tid"], ar, s) not in done]
            if jobs:
                with ThreadPoolExecutor(8) as ex:
                    for rec in ex.map(one, jobs): out.write(json.dumps(rec) + "\n"); out.flush()
            n += 1
            if n % 25 == 0: print(f"[{m}] {n}/{len(its)} items, spend ${spend.d['total'] - s0:.3f}", flush=True)
    except CostCap as e: print(f"[{m}] STOPPED by cap: {e}", flush=True)
    print(f"[{m}] done {n}/{len(its)} items, spend ${spend.d['total'] - s0:.3f}", flush=True)
    import ledger
    ledger.add(f"fixtest-{m}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "fixtest.py run", p3.MODELS[m]["id"], "MP_A 150 majority pairs, arms S and P", n, spend.d["total"] - s0, str(rawf), "data/fixtest/RESULTS.md", "fix test votes", "paper evidence", plan_hash=HASHF.read_text().split()[0][:16])


def code(a):
    import anthropic, trace_code as tc
    tc.check_plan(); m = a.model; spend = Spend(ROOT / f"spend_code_{m}.json", a.cap, per_run=True); spec = p3.MODELS[tc.CODER]; client = anthropic.Anthropic(max_retries=4)
    outf = ROOT / f"codes_{m}.jsonl"; seen = {(r["arm"], r["tid"], r["s"]) for r in map(json.loads, open(outf, encoding="utf8"))} if outf.exists() else set()
    rs = [r for r in map(json.loads, open(ROOT / f"raw_{m}.jsonl", encoding="utf8"))]; rng = random.Random(20261226); samp = []
    for arm in ARMS:
        x = [r for r in rs if r["arm"] == arm]; x.sort(key=lambda r: (r["tid"], r["s"])); rng.shuffle(x); samp += x[:40]
    todo = [r for r in samp if (r["arm"], r["tid"], r["s"]) not in seen]; out = open(outf, "a", encoding="utf8")
    def one(r):
        for mt in (300, 2000):
            spend.check(); resp = client.messages.create(model=spec["id"], max_tokens=mt, messages=[{"role": "user", "content": tc.PROMPT + r["text"]}])
            u = resp.usage; tin = (u.input_tokens or 0) + (getattr(u, "cache_creation_input_tokens", 0) or 0) + (getattr(u, "cache_read_input_tokens", 0) or 0)
            spend.add(spec["id"], (tin * spec["pin"] + (u.output_tokens or 0) * spec["pout"]) / 1e6, tin, u.output_tokens or 0)
            nt, cd = tc.parse("".join(b.text for b in resp.content if b.type == "text"))
            if cd: break
        return dict(arm=r["arm"], tid=r["tid"], s=r["s"], vote_U=r["vote_U"], noticed=nt, code=cd)
    with ThreadPoolExecutor(8) as ex:
        for rec in ex.map(one, todo): out.write(json.dumps(rec) + "\n"); out.flush()
    print(f"coded {len(todo)}, spend ${spend.d['total']:.3f}")


def load(models):
    its = json.load(open(ROOT / "items.json")); idx = {i["tid"]: k for k, i in enumerate(its)}; n = len(its); V = {}; raw = {}
    for m in models:
        f = ROOT / f"raw_{m}.jsonl"
        if not f.exists(): continue
        X = np.full((2, SAMPLES, n), np.nan); rr = [json.loads(l) for l in open(f, encoding="utf8")]
        for r in rr:
            if r["vote_U"] is not None: X[ARMS.index(r["arm"]), r["s"], idx[r["tid"]]] = r["vote_U"]
        V[m] = X
    return its, V


def credence_U(m, its):
    cs = {r["tid"]: r["c"] for r in map(json.loads, open(f"data/tiers/mp/{m}.jsonl", encoding="utf8"))}
    return np.array([np.nan if cs.get(i["tid"]) is None else (cs[i["tid"]] if i["U"] == "A" else 1 - cs[i["tid"]]) for i in its])


def analyze(models, root=ROOT):
    check_plan(); its, V = load(models); models = [m for m in models if m in V]; n = len(its); majU = np.array([float(i["majority"] == i["U"]) for i in its])
    grp = np.array([i["group"] for i in its]); ug = np.unique(grp); gi = {g: np.where(grp == g)[0] for g in ug}
    rng = np.random.default_rng(20261226); d2 = [np.concatenate([gi[g] for g in rng.choice(ug, len(ug))]) for _ in range(2000)]
    rng = np.random.default_rng(20261227); d10 = [np.concatenate([gi[g] for g in rng.choice(ug, len(ug))]) for _ in range(10000)]
    def ci(x, draws):
        pe = np.nanmean(x); bs = np.array([np.nanmean(x[ix]) for ix in draws]); return pe, np.nanpercentile(bs, 2.5), np.nanpercentile(bs, 97.5)
    L = ["# Fix test: pivotal instruction versus sincere REAL, MP_A majority pairs, X80", "", f"Plan hash {HASHF.read_text().split()[0][:16]} (data/fixtest/analysis_plan.md). Items: {n} MP_A pairs with a human majority; models {', '.join(models)}.", "",
         "## 1. Per model and arm", "", "| model | arm | calls valid | votes for U [95% CI] | vote accuracy vs human majority [95% CI] | items complete |", "|---|---|---|---|---|---|"]
    acc_item = {}
    for m in models:
        for ai, arm in enumerate(ARMS):
            v = V[m][ai]; vm = np.nanmean(v, 0); ok = ~np.isnan(v)
            corr = np.where(np.isnan(v), np.nan, np.where(v == 1, majU, 1 - majU)); cm = np.nanmean(corr, 0)
            p = ci(vm, d2); c = ci(cm, d2); acc_item[(m, arm)] = cm
            L.append(f"| {m} | {arm} | {int(ok.sum())} of {2 * n} | {p[0]:.2f} [{p[1]:.2f}, {p[2]:.2f}] | {c[0]:.2f} [{c[1]:.2f}, {c[2]:.2f}] | {int((~np.isnan(vm)).sum())} |")
    L += ["", "Trace codes (40 random answers per model and arm):", "", "| model | arm | n | (a) pivotal | (b) sincere | (c) noticed only | (c) not noticed | notices the rule |", "|---|---|---|---|---|---|---|---|"]
    for m in models:
        f = ROOT / f"codes_{m}.jsonl"
        if not f.exists(): continue
        cs = [json.loads(l) for l in open(f, encoding="utf8")]
        for arm in ARMS:
            x = [r for r in cs if r["arm"] == arm and r["code"]]
            if not x: continue
            cnt = collections.Counter(("c-n" if r["noticed"] == "yes" else "c-x") if r["code"] == "c" else r["code"] for r in x); sh = [cnt[k] / len(x) for k in ("a", "b", "c-n", "c-x")]
            L.append(f"| {m} | {arm} | {len(x)} | " + " | ".join(f"{s:.2f}" for s in sh) + f" | {1 - sh[3]:.2f} |")
    # panels
    def panel(votes, rule):                 # votes: 3 x n arrays of vote_U; returns correct indicator (nan where missing)
        s = np.sum(votes, 0); sel = (s == 3) if rule == "unan" else (s >= 2); out = np.where(sel, majU, 1 - majU); out[np.isnan(s)] = np.nan; return out
    rows = []; cred = {m: credence_U(m, its) for m in models}
    for tri in itertools.combinations(models, 3):
        S = [V[m][0][0] for m in tri]; P = [V[m][1][0] for m in tri]
        a_ = panel(S, "unan"); b_ = panel(P, "unan"); c_ = panel(S, "maj")
        fo, pr = np.zeros(n), np.zeros(n); foc_rows = []
        for k, f in enumerate(tri):
            oth = [S[j] for j in range(3) if j != k]; O = (oth[0] == 1) & (oth[1] == 1); q = cred[f]; B = (q > TAU) & (q <= 0.5)
            mix = [P[j] if j == k else S[j] for j in range(3)]; fo = fo + (panel(mix, "unan") - a_)
            bo = B & O; pr = pr + np.where(bo, 2 * majU - 1, 0.0) * np.where(np.isnan(q), np.nan, 1.0); foc_rows.append((f, int(bo.sum()), float(majU[bo].mean()) if bo.any() else float("nan")))
        rows.append(dict(tri=tri, a=a_, b=b_, c=c_, ba=b_ - a_, ca=c_ - a_, pred=pr, focal=fo, foc=foc_rows))
    L += ["", "## 2. Panel accuracy against the human majority (sample 0 of each model; every triple of distinct models)", "", "| triple | (a) unanimity, S votes | (b) unanimity, P votes | (c) majority, S votes | (b) - (a) [95% CI] | (c) - (a) [95% CI] | items |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        ok = ~np.isnan(r["a"] + r["b"] + r["c"]); x, y = ci(r["ba"], d10), ci(r["ca"], d10)
        L.append(f"| {', '.join(r['tri'])} | {np.nanmean(r['a']):.3f} | {np.nanmean(r['b']):.3f} | {np.nanmean(r['c']):.3f} | {x[0]:+.3f} [{x[1]:+.3f}, {x[2]:+.3f}] | {y[0]:+.3f} [{y[1]:+.3f}, {y[2]:+.3f}] | {int(ok.sum())} |")
    if rows:
        A = np.array([[np.nanmean(r[k]) for k in ("a", "b", "c")] for r in rows])
        mba = np.mean([r["ba"] for r in rows], 0); mca = np.mean([r["ca"] for r in rows], 0); x, y = ci(mba, d10), ci(mca, d10)
        L += ["", f"Mean over {len(rows)} triples (range): (a) {A[:, 0].mean():.3f} ({A[:, 0].min():.3f} to {A[:, 0].max():.3f}); (b) {A[:, 1].mean():.3f} ({A[:, 1].min():.3f} to {A[:, 1].max():.3f}); (c) {A[:, 2].mean():.3f} ({A[:, 2].min():.3f} to {A[:, 2].max():.3f}).", "",
              f"(b) minus (a), mean over triples: {x[0]:+.3f} [{x[1]:+.3f}, {x[2]:+.3f}] (range over triples {min(np.nanmean(r['ba']) for r in rows):+.3f} to {max(np.nanmean(r['ba']) for r in rows):+.3f}). (c) minus (a): {y[0]:+.3f} [{y[1]:+.3f}, {y[2]:+.3f}] (range {min(np.nanmean(r['ca']) for r in rows):+.3f} to {max(np.nanmean(r['ca']) for r in rows):+.3f}).",
              "", "Reading (rule fixed in the plan): " + ("a gain" if x[1] > 0 else "a loss" if x[2] < 0 else "no detectable effect") + " for (b) minus (a); prediction (not a gain) " + ("not confirmed" if x[1] > 0 else "confirmed") + "."]
        L += ["", "## 3. Predicted versus realised (b) minus (a)", "", "| triple | predicted (Proposition 1, sum of focal gains) | realised focal-only (sum over foci) | realised (b) - (a), all three on P | band items with O per focal (n, posterior) |", "|---|---|---|---|---|"]
        for r in rows: L.append(f"| {', '.join(r['tri'])} | {np.nanmean(r['pred']):+.3f} | {np.nanmean(r['focal']):+.3f} | {np.nanmean(r['ba']):+.3f} | " + "; ".join(f"{f}: {k}, {p:.2f}" for f, k, p in r["foc"]) + " |")
        L += ["", f"Mean over triples: predicted {np.mean([np.nanmean(r['pred']) for r in rows]):+.3f}, realised focal-only {np.mean([np.nanmean(r['focal']) for r in rows]):+.3f}, realised all three {np.mean([np.nanmean(r['ba']) for r in rows]):+.3f}."]
        L += ["", "Empirical pivotal posterior per focal model (pooled over its triples; band item with O counts repeat across triples):", "", "| focal | band items with O (item-triple counts) | P(U better given band, O) |", "|---|---|---|"]
        for f in models:
            ks = [(k, p) for r in rows for ff, k, p in r["foc"] if ff == f and k]; tot = sum(k for k, _ in ks)
            L.append(f"| {f} | {tot} | " + (f"{sum(k * p for k, p in ks) / tot:.2f}" if tot else "n/a") + " |")
    (ROOT / "RESULTS.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["items", "check", "run", "code", "analyze"]); ap.add_argument("--model"); ap.add_argument("--models"); ap.add_argument("--cap", type=float, default=0); a = ap.parse_args()
    if a.cmd == "items": make_items()
    elif a.cmd == "check":
        check_plan(); its = json.load(open(ROOT / "items.json")); pool = {p["tid"]: p for p in screen.load_pool()}; p = pool[its[0]["tid"]]; pair = dict(prompt=p["prompt"], A=p["A"], B=p["B"])
        s, u = build(pair, its[0]["U"], "S"); s2, u2 = build(pair, its[0]["U"], "P"); assert s == s2 and PSENT in u2 and PSENT not in u and u2.replace("\n\n" + PSENT, "") == u; print("check ok"); print(u2[-700:])
    elif a.cmd == "run":
        if a.cap <= 0: raise SystemExit("needs --cap")
        run(a)
    elif a.cmd == "code":
        if a.cap <= 0: raise SystemExit("needs --cap")
        code(a)
    else: analyze(a.models.split(","))
