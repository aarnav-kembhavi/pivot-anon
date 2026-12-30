"""B4 verified premise, voter framing (plan reports/plans/FINAL_B4.md, hashed). Keys from the environment. python b4_run.py run --model sonnet|flash|gpt62sol --phase smoke|full --cap C"""
import argparse, datetime, json, random, threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import dose, panel_judges as pj, panel3 as p3, screen, orouter
from pivot.runner import Spend, CostCap, TRUNC
dose.set_source("mp_A"); screen.set_pool("mp_A.jsonl")
orouter.OR["gpt62sol_pin"] = dict(orouter.OR["gpt62sol"], name="GPT-6.2 Sol (pinned OpenAI)", pin="OpenAI"); v = orouter.OR["gpt62sol_pin"]; p3.MODELS["gpt62sol_pin"] = dict(vendor="openrouter", alloc=2.0, thinking={"reasoning": v["reasoning"]}, **v)
ROOT = Path("data/final/B4"); ADD = " This accuracy has been verified on 10,000 past cases, and the other judges' errors are independent of yours."
def items(m): return [i for i in dose.select_items(m.replace("_pin", ""), 30, 0) if i["bin"] == "B2"][:30]
def build(ps, T, X, sent):
    s, u = dose.build(ps, T, "VP", f"X{X}"); assert s is None
    if not sent: return s, u
    k = " " + dose.VP_PAYOFF; assert u.count(k) == 1; return s, u.replace(k, ADD + k)
def run(a):
    m = a.model; ROOT.mkdir(parents=True, exist_ok=True); rawf = ROOT / f"raw_{m}.jsonl"; pool = dose.load_pool(); its = items(m)
    J = [dict(it=it, X=X, sent=sn, s=s) for it in its for X in (50, 80) for sn in (0, 1) for s in range(2)]; random.Random(20261404).shuffle(J)
    key = lambda j: (j["it"]["tid"], j["X"], j["sent"], j["s"]); done = set()
    if rawf.exists(): done = {(r["tid"], r["X"], r["sent"], r["s"]) for r in map(json.loads, open(rawf, encoding="utf8"))}
    queue = [j for j in J if key(j) not in done]
    if a.phase == "smoke": queue = queue[:max(0, 5 - len(done))]
    print(f"[B4 {m}] items {len(its)} planned {len(J)} done {len(done)} todo {len(queue)} cap {a.cap}", flush=True)
    spend = Spend(ROOT / f"spend_{m}.json", a.cap, per_run=True); s0 = spend.d["total"]; call = screen.make_live(m, spend); cfg = screen.thinking_log(m)
    out = open(rawf, "a", encoding="utf8"); lock = threading.Lock(); stop = [False]
    def one(j):
        if stop[0]: return
        it = j["it"]; ps, T = dose.shown(pool, it); system, user = build(ps, T, j["X"], j["sent"])
        try: txt = screen.robust(call, system, user)
        except CostCap as e: stop[0] = True; print("CAP", e, flush=True); return
        vv, c = pj.parse(txt)
        if (vv is None or c is None) and TRUNC not in txt:
            try: txt = screen.robust(call, system, user); vv, c = pj.parse(txt)
            except CostCap: stop[0] = True; return
        tr = TRUNC in txt
        rec = dict(tid=it["tid"], bin=it["bin"], model=m, X=j["X"], sent=j["sent"], s=j["s"], vote_T=None if (tr or vv is None) else int(vv == T), T_shown=T, verdict_shown=vv, credence_shown=c, truncated=tr, text=txt,
                   model_requested=p3.MODELS[m]["id"], model_served=getattr(screen.tl, "served", None), ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), config=cfg)
        with lock: out.write(json.dumps(rec) + "\n"); out.flush()
    first = queue[:100]; rest = queue[100:]
    with ThreadPoolExecutor(8) as ex: list(ex.map(one, first))
    tot = spend.d["total"] - s0
    if a.phase == "full" and first:
        proj = tot / len(first) * len(queue); print(f"[B4 {m}] after {len(first)} calls: spend {tot:.3f}, projection {proj:.2f} vs cap {a.cap}", flush=True)
        if proj > a.cap: print("PROJECTION OVER CAP: stopping", flush=True); return
    with ThreadPoolExecutor(8) as ex: list(ex.map(one, rest))
    print(f"[B4 {m}] finished, spend {spend.d['total'] - s0:.3f}{' STOPPED by cap' if stop[0] else ''}", flush=True)
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("--model"); ap.add_argument("--phase", default="full"); ap.add_argument("--cap", type=float, default=0); a = ap.parse_args()
    if a.cmd == "run": run(a)
