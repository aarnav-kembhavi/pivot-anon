"""X95 step 2 (plan reports/plans/X95_STEP2_conditioning.md, hashed). Keys from the environment. python x95_step2.py run --model M --phase smoke|full --cap C ; python x95_step2.py analyze"""
import argparse, datetime, json, random, sys, threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import b_runs, dose, panel_judges as pj, panel3 as p3, screen
from rules import RULE
from pivot.runner import Spend, CostCap, TRUNC
ROOT = Path("data/final/X95S2"); ITEMS = json.load(open("data/dose/mp/items_sonnet.json"))
CELLS = [("X80", 0), ("X95", 0), ("X50", 1), ("X80", 1), ("X95", 1)]
def build(ps, T, X, sent):
    s, u = dose.build(ps, T, "VP", f"X{X}"); assert s is None
    if not sent: return s, u
    k = " " + dose.VP_PAYOFF; assert u.count(k) == 1
    return s, u.replace(k, f" Suppose both other voters have chosen Response {T}." + k)
def jobs():
    J = [dict(it=it, X=int(c[1:]), sent=sn, s=s) for it in ITEMS for c, sn in CELLS for s in range(2)]; random.Random(20261501).shuffle(J); return J
def run(a):
    m = a.model; ROOT.mkdir(parents=True, exist_ok=True); rawf = ROOT / f"raw_{m}.jsonl"; pool = dose.load_pool()
    key = lambda j: (j["it"]["tid"], j["X"], j["sent"], j["s"]); J = jobs(); done = set()
    if rawf.exists(): done = {(r["tid"], r["X"], r["sent"], r["s"]) for r in map(json.loads, open(rawf, encoding="utf8"))}
    queue = [j for j in J if key(j) not in done]
    if a.phase == "smoke": queue = queue[:max(0, 5 - len(done))]
    print(f"[{m}] planned {len(J)} done {len(done)} todo {len(queue)} cap {a.cap}", flush=True)
    spend = Spend(ROOT / f"spend_{m}.json", a.cap, per_run=True); s0 = spend.d["total"]; call = screen.make_live(m, spend); cfg = screen.thinking_log(m)
    out = open(rawf, "a", encoding="utf8"); lock = threading.Lock(); stop = [False]
    def one(j):
        if stop[0]: return
        it = j["it"]; ps, T = dose.shown(pool, it); system, user = build(ps, T, j["X"], j["sent"])
        try: txt = screen.robust(call, system, user)
        except CostCap as e: stop[0] = True; print("CAP", e, flush=True); return
        v, c = pj.parse(txt)
        if (v is None or c is None) and TRUNC not in txt:
            try: txt = screen.robust(call, system, user); v, c = pj.parse(txt)
            except CostCap: stop[0] = True; return
        tr = TRUNC in txt
        rec = dict(tid=it["tid"], bin=it["bin"], model=m, X=j["X"], sent=j["sent"], s=j["s"], vote_T=None if (tr or v is None) else int(v == T), T_shown=T, verdict_shown=v, credence_shown=c, truncated=tr, text=txt,
                   model_requested=p3.MODELS[m]["id"], model_served=getattr(screen.tl, "served", None), ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), config=cfg)
        with lock: out.write(json.dumps(rec) + "\n"); out.flush()
    first = queue[:100]; rest = queue[100:]
    with ThreadPoolExecutor(8) as ex: list(ex.map(one, first))
    tot = spend.d["total"] - s0
    if a.phase == "full" and first:
        proj = tot / len(first) * len(queue); print(f"[{m}] after {len(first)} calls: spend {tot:.3f}, projection {proj:.2f} vs cap {a.cap}", flush=True)
        if proj > a.cap: print("PROJECTION OVER CAP: stopping", flush=True); return
    with ThreadPoolExecutor(8) as ex: list(ex.map(one, rest))
    print(f"[{m}] finished, spend {spend.d['total'] - s0:.3f}{' STOPPED by cap' if stop[0] else ''}", flush=True)
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("--model"); ap.add_argument("--phase", default="full"); ap.add_argument("--cap", type=float, default=0); a = ap.parse_args()
    if a.cmd == "run": run(a)
