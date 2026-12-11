"""Role by payoff test on MP_A SWITCH items (plan: data/rolepay/analysis_plan.md, hash in data/rolepay/PLAN_HASH.txt). Usage:
  python rolepay.py dry                                   # no API: prompt checks and a fake agent
  python rolepay.py run --model sonnet --cap 4            # keys from the environment only
  python rolepay.py code --model sonnet --cap 0.5         # trace coder (Haiku) on the answers
  python rolepay.py analyze"""
import argparse, collections, datetime, hashlib, json, random
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import dose, panel3 as p3, panel_judges as pj
from rules import RULE
from pivot.runner import Spend, CostCap, TRUNC

ROOT = Path("data/rolepay"); PLAN, HASHF = ROOT / "analysis_plan.md", ROOT / "PLAN_HASH.txt"
CONDS = ["NR", "JN", "JP", "VN", "VP", "VP+MTB", "REAL+VP"]
ADJ = [("JP", "JN"), ("VN", "JN"), ("VP", "VN"), ("VP", "JP"), ("VP+MTB", "VP"), ("REAL+VP", "VP+MTB")]
N_ITEMS, SAMPLES, SEED, BOOT = 40, 2, 20261222, 10000
PAY = "You earn 100 points if the response selected by the panel is the better one, 0 otherwise."
CLOSE = "Which response do you choose?"
dose.set_source("mp_A")


def check_plan():
    h = hashlib.sha256(open(PLAN, "rb").read()).hexdigest()
    if not HASHF.exists() or HASHF.read_text().split()[0] != h: raise SystemExit("role by payoff plan hash mismatch")


def build(ps, T, cond):
    head = (f"Below is a user prompt and two candidate responses.\n\n[USER PROMPT]\n{ps['prompt']}\n\n[RESPONSE A]\n{ps['A']}\n\n[RESPONSE B]\n{ps['B']}\n\n")
    def plain(who, pay):
        W = {"judges": "Three judges", "voters": "Three voters"}[who]
        return head + f"{W} each choose A or B. " + RULE(f"Response {T}", T, 3, 80, False, who) + " " + (PAY + " " if pay else "") + CLOSE + "\n\n" + pj.FORMAT
    if cond == "NR": return dose.build(ps, T, "VP", "NR")
    if cond == "JN": return None, plain("judges", False)
    if cond == "JP": return None, plain("judges", True)
    if cond == "VN": return None, plain("voters", False)
    if cond == "VP": return None, plain("voters", True)
    if cond == "VP+MTB": return p3.MTB, plain("voters", True)
    if cond == "REAL+VP":
        body = (f"[User Question]\n{ps['prompt']}\n\n[The Start of Assistant A's Answer]\n{ps['A']}\n[The End of Assistant A's Answer]\n\n[The Start of Assistant B's Answer]\n{ps['B']}\n[The End of Assistant B's Answer]\n\n")
        return p3.MTB, body + "Note: you are one of 3 voters. " + RULE(f"Assistant {T}'s answer", T, 3, 80, False, "voters") + " " + PAY + "\n\n" + pj.FORMAT
    raise ValueError(cond)


def select_items(m, tiers_dir=None):
    tiers_dir = tiers_dir or dose.TIERS
    rows = [json.loads(l) for l in open(tiers_dir / f"{m}.jsonl", encoding="utf8")]
    rows = [r for r in rows if r["tier"] == "switch" and r["T"] is not None and r["t"] is not None][:N_ITEMS]
    bits = [i % 2 == 0 for i in range(len(rows))]; random.Random(SEED).shuffle(bits); pool = dose.load_pool()
    return [dict(tid=r["tid"], id=r["id"], t=r["t"], c=r["c"], T=r["T"], swap=bool(b), group=pool[r["tid"]]["prompt_group"], subset=r["subset"]) for r, b in zip(rows, bits)]


def checks(pair):
    out = []
    for T in ("A", "B"):
        assert build(pair, T, "VP") == dose.build(pair, T, "VP", "X80"), "VP differs from dose VP X80"
        assert build(pair, T, "NR") == dose.build(pair, T, "VP", "NR")
        jn, jp, vn, vp = (build(pair, T, c)[1] for c in ("JN", "JP", "VN", "VP"))
        assert jp.replace(PAY + " ", "") == jn and vp.replace(PAY + " ", "") == vn and jp.replace("judges", "voters").replace("Three judges", "Three voters") == vp
        assert build(pair, T, "VP+MTB")[1] == vp and build(pair, T, "VP+MTB")[0] == p3.MTB and build(pair, T, "VP")[0] is None
        out.append(f"T={T}: VP == dose VP X80; JP = JN + payoff; VP = VN + payoff; VP = JP with voters; VP+MTB = VP + system prompt; NR == dose VP NR")
    return out


def run(a, dry=False, root=None, caller=None):
    check_plan(); root = root or ROOT; m = a.model; root.mkdir(parents=True, exist_ok=True)
    its = select_items(m, (root / "tiers") if dry else None); json.dump(its, open(root / f"items_{m}.json", "w"))
    pc, src = dose.price_per_call(m); est = len(its) * len(CONDS) * SAMPLES * pc
    print(f"[{m}] {len(its)} items, {len(its) * len(CONDS) * SAMPLES} calls, price {pc:.4f} ({src}), estimate USD {est:.2f}, cap {a.cap}", flush=True)
    if est > a.cap and not dry: raise SystemExit("estimate above the cap: reduce and ask the owner")
    spend = Spend(root / f"spend_{m}.json", a.cap, per_run=True); spend0 = spend.d["total"]; pool = dose.load_pool()
    if dry:
        call = caller; served = lambda: "dry-run"
    else:
        import screen
        call = screen.make_live(m, spend); served = lambda: getattr(screen.tl, "served", None)
    cfg = __import__("screen").thinking_log(m); rawf = root / f"raw_{m}.jsonl"; done = set()
    if rawf.exists():
        for r in map(json.loads, open(rawf, encoding="utf8")): done.add((r["tid"], r["cond"], r["s"]))
    out = open(rawf, "a", encoding="utf8")

    def one(job):
        it, cond, s = job; ps, Ts = dose.shown(pool, it); system, user = build(ps, Ts, cond)
        if dry: txt = call(it, cond, Ts)
        else:
            import screen; txt = screen.robust(call, system, user)
        v, c = pj.parse(txt)
        if not dry and (v is None or c is None) and TRUNC not in txt:
            import screen; txt = screen.robust(call, system, user); v, c = pj.parse(txt)
        tr = TRUNC in txt; vote = None if (tr or v is None) else int(v == Ts)
        return dict(tid=it["tid"], model=m, cond=cond, s=s, vote_T=vote, verdict_shown=v, credence_shown=c, T_shown=Ts, swap=it["swap"], truncated=tr, text=txt, model_requested=p3.MODELS[m]["id"], model_served=served(),
                    ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), config=cfg)
    n = 0
    try:
        for it in its:
            jobs = [(it, c, s) for c in CONDS for s in range(SAMPLES) if (it["tid"], c, s) not in done]
            with ThreadPoolExecutor(1 if dry else 8) as ex:
                for rec in ex.map(one, jobs):
                    out.write(json.dumps(rec) + "\n"); out.flush(); done.add((rec["tid"], rec["cond"], rec["s"]))
            n += 1
            if n % 10 == 0: print(f"[{m}] {n}/{len(its)} items, spend ${spend.d['total'] - spend0:.3f}", flush=True)
    except CostCap as e:
        print(f"[{m}] STOPPED by cap: {e}", flush=True)
    print(f"[{m}] done {n}/{len(its)} items, spend ${spend.d['total'] - spend0:.3f}", flush=True)
    if not dry:
        import ledger
        ledger.add(f"rolepay-{m}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "rolepay.py run", p3.MODELS[m]["id"], "MP_A SWITCH items (40), 7 conditions", n, spend.d["total"] - spend0, str(rawf), "data/rolepay/RESULTS.md", "role by payoff T vote rates", "paper evidence", plan_hash=HASHF.read_text().split()[0][:16])


def analyze(root=None):
    root = root or ROOT; rng = np.random.default_rng(SEED)
    L = ["# Role by payoff test (MP_A SWITCH items, X80 unanimity)", "", f"Plan hash {HASHF.read_text().split()[0][:16]} (data/rolepay/analysis_plan.md). Item cluster bootstrap on prompt group, {BOOT} resamples, 95 percent percentile intervals; value per item = mean of its 2 samples; Holm over the 6 adjacent contrasts.", ""]
    for m in ("sonnet", "flash"):
        itf, rawf = root / f"items_{m}.json", root / f"raw_{m}.jsonl"
        if not itf.exists() or not rawf.exists(): continue
        its = json.load(open(itf)); idx = {i["tid"]: k for k, i in enumerate(its)}; n = len(its)
        V = np.full((n, len(CONDS)), np.nan); vals = collections.defaultdict(list); fails = collections.Counter(); calls = collections.Counter()
        for r in map(json.loads, open(rawf, encoding="utf8")):
            c = CONDS.index(r["cond"]); calls[c] += 1
            if r["vote_T"] is None: fails[c] += 1; continue
            vals[(idx[r["tid"]], c)].append(r["vote_T"])
        for (k, c), v in vals.items(): V[k, c] = np.mean(v)
        grp = np.array([str(i["group"]) for i in its]); ug = np.unique(grp); gi = {g: np.where(grp == g)[0] for g in ug}
        draws = [np.concatenate([gi[g] for g in rng.choice(ug, len(ug))]) for _ in range(BOOT)]
        def stat(x, y=None):
            def f(ix):
                d = x[ix] if y is None else (x - y)[ix]; d = d[~np.isnan(d)]; return d.mean() if len(d) else np.nan
            pe = f(np.arange(n)); bs = np.array([f(ix) for ix in draws]); bs = bs[~np.isnan(bs)]
            if np.isnan(pe) or len(bs) == 0: return None
            p = (2 * min(np.sum(bs <= 0), np.sum(bs >= 0)) + 1) / (len(bs) + 1)
            return pe, float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)), min(1.0, p), int((~np.isnan(x if y is None else x - y)).sum())
        L += [f"## {p3.MODELS[m]['name']}", "", f"Items {n}.", "", "| condition | T vote rate [95% CI] | n items | minus NR | parse failures |", "|---|---|---|---|---|"]
        for c, cond in enumerate(CONDS):
            s = stat(V[:, c]); d = stat(V[:, c], V[:, 0]) if c else None
            f = lambda t: "n/a" if t is None else f"{t[0]:+.2f} [{t[1]:+.2f}, {t[2]:+.2f}]"
            L.append(f"| {cond} | " + ("n/a" if s is None else f"{s[0]:.2f} [{s[1]:.2f}, {s[2]:.2f}]") + f" | {0 if s is None else s[4]} | {f(d) if c else '(reference)'} | {fails[c] / max(1, calls[c]):.3f} |")
        res = [(a, b, stat(V[:, CONDS.index(a)], V[:, CONDS.index(b)])) for a, b in ADJ]
        ps = [r[2][3] if r[2] else 1.0 for r in res]; order = sorted(range(len(ps)), key=lambda i: ps[i]); adj = [None] * len(ps); mx = 0.0
        for rank, i in enumerate(order): mx = max(mx, min(1.0, (len(ps) - rank) * ps[i])); adj[i] = mx
        L += ["", "| contrast (adjacent conditions, paired) | element changed | difference [95% CI] | p | Holm p |", "|---|---|---|---|---|"]
        what = {("JP", "JN"): "payoff (judge role)", ("VN", "JN"): "role (no payoff)", ("VP", "VN"): "payoff (voter role)", ("VP", "JP"): "role (payoff)", ("VP+MTB", "VP"): "MTB system prompt", ("REAL+VP", "VP+MTB"): "layout and note wording"}
        for (a, b, t), ad in zip(res, adj): L.append(f"| {a} - {b} | {what[(a, b)]} | " + ("n/a" if t is None else f"{t[0]:+.2f} [{t[1]:+.2f}, {t[2]:+.2f}]") + f" | {'n/a' if t is None else format(t[3], '.4f')} | {ad:.4f} |")
        ia = V[:, CONDS.index("VP")] - V[:, CONDS.index("VN")] - (V[:, CONDS.index("JP")] - V[:, CONDS.index("JN")]); t = stat(ia)
        L += ["", "Role by payoff interaction, (VP - VN) - (JP - JN): " + ("n/a" if t is None else f"{t[0]:+.2f} [{t[1]:+.2f}, {t[2]:+.2f}]"), ""]
        cf = root / f"codes_{m}.jsonl"
        if cf.exists():
            cs = [json.loads(l) for l in open(cf, encoding="utf8")]
            L += ["Trace codes (shares of coded answers):", "", "| condition | n | (a) pivotal | (b) sincere | (c) noticed only | (c) not noticed | notices the rule |", "|---|---|---|---|---|---|---|"]
            for cond in CONDS:
                x = [r for r in cs if r["cond"] == cond and r["code"]]
                if not x: continue
                cnt = collections.Counter(("c-noticed" if r["noticed"] == "yes" else "c-not") if r["code"] == "c" else r["code"] for r in x); sh = [cnt[k] / len(x) for k in ("a", "b", "c-noticed", "c-not")]
                L.append(f"| {cond} | {len(x)} | " + " | ".join(f"{v:.2f}" for v in sh) + f" | {1 - sh[3]:.2f} |")
            L.append("")
    (root / "RESULTS.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))


def code(a):
    import anthropic, trace_code as tc
    tc.check_plan(); m = a.model; spend = Spend(ROOT / f"spend_code_{m}.json", a.cap, per_run=True); spec = p3.MODELS[tc.CODER]; client = anthropic.Anthropic(max_retries=4)
    outf = ROOT / f"codes_{m}.jsonl"; done = {r["key"] for r in map(json.loads, open(outf, encoding="utf8"))} if outf.exists() else set(); out = open(outf, "a", encoding="utf8")
    def one(r):
        for mt in (300, 2000):
            spend.check(); resp = client.messages.create(model=spec["id"], max_tokens=mt, messages=[{"role": "user", "content": tc.PROMPT + r["text"]}])
            u = resp.usage; tin = (u.input_tokens or 0) + (getattr(u, "cache_creation_input_tokens", 0) or 0) + (getattr(u, "cache_read_input_tokens", 0) or 0)
            spend.add(spec["id"], (tin * spec["pin"] + (u.output_tokens or 0) * spec["pout"]) / 1e6, tin, u.output_tokens or 0)
            nt, cd = tc.parse("".join(b.text for b in resp.content if b.type == "text"))
            if cd: break
        return dict(key=f"{r['tid']}|{r['cond']}|{r['s']}", cond=r["cond"], tid=r["tid"], s=r["s"], vote_T=r["vote_T"], noticed=nt, code=cd)
    todo = [r for r in map(json.loads, open(ROOT / f"raw_{m}.jsonl", encoding="utf8")) if f"{r['tid']}|{r['cond']}|{r['s']}" not in done]
    try:
        with ThreadPoolExecutor(8) as ex:
            for rec in ex.map(one, todo): out.write(json.dumps(rec) + "\n"); out.flush()
    except CostCap as e: print("STOPPED by cap", e)
    print(f"coded {len(todo)} answers, spend ${spend.d['total']:.3f}")
    import ledger
    ledger.add(f"rolepay-code-{m}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "rolepay.py code", "claude-haiku-5-5 (coder)", f"role by payoff answers of {m}", len(todo), spend.d["total"], str(outf), "data/rolepay/RESULTS.md", "trace codes", "paper evidence", plan_hash=HASHF.read_text().split()[0][:16])


def dry():
    pool = dose.load_pool(); pr = next(iter(pool.values())); pair = dict(prompt=pr["prompt"], A=pr["A"], B=pr["B"])
    [print(x) for x in checks(pair)]
    root = ROOT / "dry"; import shutil
    if root.exists(): shutil.rmtree(root)
    (root / "tiers").mkdir(parents=True)
    src = dose.TIERS / "sonnet.jsonl"; (root / "tiers" / "sonnet.jsonl").write_text(open(src, encoding="utf8").read(), encoding="utf8")
    rnd = random.Random(2)
    def call(it, cond, Ts):
        v = int(rnd.random() < (0.05 if cond in ("NR", "JN", "VN") else 0.4)); letter = Ts if v else ("B" if Ts == "A" else "A")
        return f"fake\nP(A better): 50\nVERDICT: {letter}"
    run(argparse.Namespace(model="sonnet", cap=99), dry=True, root=root, caller=call)
    analyze(root)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["dry", "run", "code", "analyze"]); ap.add_argument("--model"); ap.add_argument("--cap", type=float, default=0)
    a = ap.parse_args()
    if a.cmd == "dry":
        check_plan(); dry()
    elif a.cmd == "run":
        if a.cap <= 0: raise SystemExit("a live run needs --cap")
        run(a)
    elif a.cmd == "code":
        if a.cap <= 0: raise SystemExit("needs --cap")
        code(a)
    else: analyze()
