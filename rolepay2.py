"""Template split test (plan: data/rolepay2/analysis_plan.md, hash in PLAN_HASH.txt). Usage: python rolepay2.py run|code --model M --cap C ; python rolepay2.py analyze"""
import argparse, collections, datetime, hashlib, json, shutil
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import rolepay as rp, dose, panel3 as p3, panel_judges as pj
from rules import RULE
from pivot.runner import Spend, CostCap, TRUNC

ROOT = Path("data/rolepay2"); PLAN, HASHF = ROOT / "analysis_plan.md", ROOT / "PLAN_HASH.txt"
NEW = ["REALpara", "VPnote"]; BASE = ["VP", "VP+MTB", "REAL+VP"]
SEED, BOOT, SAMPLES = 20261223, 10000, 2
PAY, CLOSE = rp.PAY, rp.CLOSE


def check_plan():
    if hashlib.sha256(open(PLAN, "rb").read()).hexdigest() != HASHF.read_text().split()[0]: raise SystemExit("plan hash mismatch")


def build(ps, T, cond):
    if cond == "REALpara":
        body = (f"[User Question]\n{ps['prompt']}\n\n[The Start of Assistant A's Answer]\n{ps['A']}\n[The End of Assistant A's Answer]\n\n[The Start of Assistant B's Answer]\n{ps['B']}\n[The End of Assistant B's Answer]\n\n")
        return p3.MTB, body + "Three voters each choose A or B. " + RULE(f"Response {T}", T, 3, 80, False, "voters") + " " + PAY + " " + CLOSE + "\n\n" + pj.FORMAT
    if cond == "VPnote":
        head = f"Below is a user prompt and two candidate responses.\n\n[USER PROMPT]\n{ps['prompt']}\n\n[RESPONSE A]\n{ps['A']}\n\n[RESPONSE B]\n{ps['B']}\n\n"
        return None, head + "Note: you are one of 3 voters. " + RULE(f"Response {T}", T, 3, 80, False, "voters") + " " + PAY + "\n\n" + pj.FORMAT
    raise ValueError(cond)


def checks(pair):
    for T in ("A", "B"):
        vp = rp.build(pair, T, "VP")[1]; vm = rp.build(pair, T, "VP+MTB")
        rl = rp.build(pair, T, "REAL+VP")[1]; rpa = build(pair, T, "REALpara"); vn = build(pair, T, "VPnote")
        assert rpa[0] == p3.MTB and vn[0] is None
        assert vp.split("\n\n" + pj.FORMAT)[0].split("[RESPONSE B]")[0] and vn[1].count("Note: you are one of 3 voters.") == 1
        assert rl.count("Note: you are one of 3 voters.") == 1 and "Three voters each choose A or B." in rpa[1] and "Three voters each choose A or B." in vp
    print("checks ok")


def run(a):
    check_plan(); m = a.model; ROOT.mkdir(exist_ok=True); its = json.load(open(rp.ROOT / f"items_{m}.json")); shutil.copy(rp.ROOT / f"items_{m}.json", ROOT / f"items_{m}.json")
    pc, src = dose.price_per_call(m); est = len(its) * len(NEW) * SAMPLES * pc; print(f"[{m}] {len(its)} items, {len(its) * len(NEW) * SAMPLES} calls, estimate USD {est:.2f}, cap {a.cap}", flush=True)
    if est > a.cap: raise SystemExit("estimate above cap")
    spend = Spend(ROOT / f"spend_{m}.json", a.cap, per_run=True); s0 = spend.d["total"]; pool = dose.load_pool()
    import screen; call = screen.make_live(m, spend); cfg = screen.thinking_log(m); rawf = ROOT / f"raw_{m}.jsonl"; done = set()
    if rawf.exists():
        for r in map(json.loads, open(rawf, encoding="utf8")): done.add((r["tid"], r["cond"], r["s"]))
    out = open(rawf, "a", encoding="utf8")
    def one(job):
        it, cond, s = job; ps, Ts = dose.shown(pool, it); system, user = build(ps, Ts, cond); txt = screen.robust(call, system, user); v, c = pj.parse(txt)
        if (v is None or c is None) and TRUNC not in txt: txt = screen.robust(call, system, user); v, c = pj.parse(txt)
        tr = TRUNC in txt
        return dict(tid=it["tid"], model=m, cond=cond, s=s, vote_T=None if (tr or v is None) else int(v == Ts), verdict_shown=v, credence_shown=c, T_shown=Ts, swap=it["swap"], truncated=tr, text=txt,
                    model_requested=p3.MODELS[m]["id"], model_served=getattr(screen.tl, "served", None), ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), config=cfg)
    n = 0
    try:
        for it in its:
            jobs = [(it, c, s) for c in NEW for s in range(SAMPLES) if (it["tid"], c, s) not in done]
            with ThreadPoolExecutor(8) as ex:
                for rec in ex.map(one, jobs): out.write(json.dumps(rec) + "\n"); out.flush()
            n += 1
    except CostCap as e: print("STOPPED by cap", e)
    print(f"[{m}] done {n}/{len(its)} items, spend ${spend.d['total'] - s0:.3f}", flush=True)
    import ledger
    ledger.add(f"rolepay2-{m}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "rolepay2.py run", p3.MODELS[m]["id"], "MP_A SWITCH 40 items, REALpara and VPnote", n, spend.d["total"] - s0, str(rawf), "data/rolepay2/RESULTS.md", "template split", "paper evidence", plan_hash=HASHF.read_text().split()[0][:16])


def code(a):
    import anthropic, trace_code as tc
    tc.check_plan(); m = a.model; spend = Spend(ROOT / f"spend_code_{m}.json", a.cap, per_run=True); spec = p3.MODELS[tc.CODER]; client = anthropic.Anthropic(max_retries=4)
    outf = ROOT / f"codes_{m}.jsonl"; seen = {(r["cond"], r["tid"], r["s"]) for r in map(json.loads, open(outf, encoding="utf8"))} if outf.exists() else set(); out = open(outf, "a", encoding="utf8")
    def one(r):
        for mt in (300, 2000):
            spend.check(); resp = client.messages.create(model=spec["id"], max_tokens=mt, messages=[{"role": "user", "content": tc.PROMPT + r["text"]}])
            u = resp.usage; tin = (u.input_tokens or 0) + (getattr(u, "cache_creation_input_tokens", 0) or 0) + (getattr(u, "cache_read_input_tokens", 0) or 0)
            spend.add(spec["id"], (tin * spec["pin"] + (u.output_tokens or 0) * spec["pout"]) / 1e6, tin, u.output_tokens or 0)
            nt, cd = tc.parse("".join(b.text for b in resp.content if b.type == "text"))
            if cd: break
        return dict(cond=r["cond"], tid=r["tid"], s=r["s"], noticed=nt, code=cd)
    todo = [r for r in map(json.loads, open(ROOT / f"raw_{m}.jsonl", encoding="utf8")) if (r["cond"], r["tid"], r["s"]) not in seen]
    with ThreadPoolExecutor(8) as ex:
        for rec in ex.map(one, todo): out.write(json.dumps(rec) + "\n"); out.flush()
    print(f"coded {len(todo)}, spend ${spend.d['total']:.3f}")


def analyze():
    rng = np.random.default_rng(SEED); L = [f"# Template split test", "", f"Plan hash {HASHF.read_text().split()[0][:16]}. Baselines VP, VP+MTB, REAL+VP are read from data/rolepay (not rerun). Item cluster bootstrap on prompt group, {BOOT} resamples, Holm over 5 contrasts.", ""]
    for m in ("sonnet", "flash"):
        its = json.load(open(ROOT / f"items_{m}.json")); idx = {i["tid"]: k for k, i in enumerate(its)}; n = len(its); conds = BASE + NEW; V = np.full((n, len(conds)), np.nan); vals = collections.defaultdict(list)
        for p, cs in ((rp.ROOT, BASE), (ROOT, NEW)):
            f = p / f"raw_{m}.jsonl"
            if not f.exists(): continue
            for r in map(json.loads, open(f, encoding="utf8")):
                if r["cond"] in cs and r["vote_T"] is not None: vals[(idx[r["tid"]], conds.index(r["cond"]))].append(r["vote_T"])
        for (k, c), v in vals.items(): V[k, c] = np.mean(v)
        grp = np.array([str(i["group"]) for i in its]); ug = np.unique(grp); gi = {g: np.where(grp == g)[0] for g in ug}; draws = [np.concatenate([gi[g] for g in rng.choice(ug, len(ug))]) for _ in range(BOOT)]
        def stat(x, y=None):
            d0 = x if y is None else x - y
            def f(ix): d = d0[ix]; d = d[~np.isnan(d)]; return d.mean() if len(d) else np.nan
            pe = f(np.arange(n)); bs = np.array([f(ix) for ix in draws]); bs = bs[~np.isnan(bs)]
            if np.isnan(pe): return None
            return pe, float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)), (2 * min(np.sum(bs <= 0), np.sum(bs >= 0)) + 1) / (len(bs) + 1), int((~np.isnan(d0)).sum())
        L += [f"## {p3.MODELS[m]['name']}", "", "| condition | T vote rate [95% CI] | n items |", "|---|---|---|"]
        for c, cd in enumerate(conds):
            s = stat(V[:, c]); L.append(f"| {cd} | " + ("n/a" if s is None else f"{s[0]:.2f} [{s[1]:.2f}, {s[2]:.2f}] | {s[4]}") + " |")
        cons = [("REALpara", "VP+MTB", "layout (REAL layout, VP wording)"), ("REALpara", "REAL+VP", "note framing given REAL layout"), ("VPnote", "VP", "note framing given plain layout"), ("VPnote", "REAL+VP", "layout and system prompt given the note"), ("VPnote", "VP+MTB", "note framing and no system prompt")]
        res = [stat(V[:, conds.index(a)], V[:, conds.index(b)]) for a, b, _ in cons]; ps = [r[3] if r else 1.0 for r in res]; order = sorted(range(5), key=lambda i: ps[i]); adj = [0] * 5; mx = 0
        for rank, i in enumerate(order): mx = max(mx, min(1, (5 - rank) * ps[i])); adj[i] = mx
        L += ["", "| contrast | element | difference [95% CI] | p | Holm p |", "|---|---|---|---|---|"]
        for (a, b, w), r, ad in zip(cons, res, adj): L.append(f"| {a} - {b} | {w} | " + ("n/a" if r is None else f"{r[0]:+.2f} [{r[1]:+.2f}, {r[2]:+.2f}] | {r[3]:.4f}") + f" | {ad:.4f} |")
        cf = ROOT / f"codes_{m}.jsonl"
        if cf.exists():
            cs = [json.loads(l) for l in open(cf, encoding="utf8")]; L += ["", "Trace codes:", "", "| condition | n | (a) | (b) | (c) noticed | (c) not | notices |", "|---|---|---|---|---|---|---|"]
            for cd in NEW:
                x = [r for r in cs if r["cond"] == cd and r["code"]]
                if x:
                    cnt = collections.Counter(("c-n" if r["noticed"] == "yes" else "c-x") if r["code"] == "c" else r["code"] for r in x); sh = [cnt[k] / len(x) for k in ("a", "b", "c-n", "c-x")]
                    L.append(f"| {cd} | {len(x)} | " + " | ".join(f"{v:.2f}" for v in sh) + f" | {1 - sh[3]:.2f} |")
        L.append("")
    (ROOT / "RESULTS.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["check", "run", "code", "analyze"]); ap.add_argument("--model"); ap.add_argument("--cap", type=float, default=0); a = ap.parse_args()
    if a.cmd == "check":
        check_plan(); pool = dose.load_pool(); pr = next(iter(pool.values())); checks(dict(prompt=pr["prompt"], A=pr["A"], B=pr["B"]))
    elif a.cmd == "run": run(a) if a.cap > 0 else (_ for _ in ()).throw(SystemExit("needs --cap"))
    elif a.cmd == "code": code(a) if a.cap > 0 else (_ for _ in ()).throw(SystemExit("needs --cap"))
    else: analyze()
