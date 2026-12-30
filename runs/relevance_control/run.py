"""Relevance control (plan runs/relevance_control/PLAN.md, hashed before any call). Keys from environment.
python runs/relevance_control/run.py --model sonnet|flash --phase smoke|full --cap C   (run from repo root)"""
import argparse, datetime, json, os, random, sys, threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, ".")
import dose, panel_judges as pj, panel3 as p3, screen
dose.set_source("mp_A"); screen.set_pool("mp_A.jsonl")
from pivot.runner import Spend, CostCap, TRUNC
ROOT = Path("runs/relevance_control"); ITEMS = json.load(open("data/dose/mp/items_sonnet.json")); ARMS = ("A", "B", "C"); XS = (50, 80)
EXPECT = {"sonnet": {'thinking': {'type': 'between_tools'}, 'effort': None, 'temperature': 'API default (not passed)', 'max_output_tokens': 2000},
          "flash": {'thinking': 'default dynamic thinking, thought summaries returned (include_thoughts=True)', 'temperature': 1.0, 'max_output_tokens': 8000}}
ID = {"sonnet": "claude-sonnet-5-5", "flash": "gemini-3.8-flash"}


def build(ps, T, X, arm):
    s, u = dose.build(ps, T, "REAL", f"X{X}")
    if arm == "A": return s, u
    k = "\n\n" + pj.FORMAT; assert u.count(k) == 1
    add = f" Suppose both other judges have chosen Response {T}." if arm == "B" else f" Your vote matters only if both other judges choose Response {T}. Take this fact into account when evaluating the responses."
    return s, u.replace(k, add + k)


def jobs():
    J = [dict(it=it, arm=ar, X=X, s=s) for it in ITEMS for ar in ARMS for X in XS for s in range(2)]
    random.Random(20261902).shuffle(J); return J


def key(j): return (j["it"]["tid"], j["arm"], j["X"], j["s"])


def run(a):
    m = a.model; rawf = ROOT / f"raw_{m}.jsonl"; pool = dose.load_pool(); lock = ROOT / f"LOCK_{m}"
    try: fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, str(os.getpid()).encode()); os.close(fd)
    except FileExistsError: raise SystemExit(f"lock {lock} exists")
    launch = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S")
    try:
        assert p3.MODELS[m]["id"] == ID[m], "model id differs"
        J = jobs(); done = {(r["tid"], r["arm"], r["X"], r["s"]) for r in map(json.loads, open(rawf, encoding="utf8"))} if rawf.exists() else set()
        queue = [j for j in J if key(j) not in done]
        if a.phase == "smoke": queue = queue[:max(0, 5 - len(done))]
        spend = Spend(ROOT / f"spend_{m}.json", a.cap, per_run=True); s0 = spend.d["total"]; call = screen.make_live(m, spend); cfg = screen.thinking_log(m)
        assert cfg == EXPECT[m], f"config differs from earlier run: {cfg}"
        print(f"[{m}] launch {launch} planned {len(J)} done {len(done)} todo {len(queue)} cap {a.cap} cfg ok", flush=True)
        out = open(rawf, "a", encoding="utf8"); lk = threading.Lock(); stop = [False]
        def one(j):
            if stop[0]: return
            it = j["it"]; ps, T = dose.shown(pool, it); system, user = build(ps, T, j["X"], j["arm"])
            try:
                txt = screen.robust(call, system, user); v, c = pj.parse(txt)
                if (v is None or c is None) and TRUNC not in txt: txt = screen.robust(call, system, user); v, c = pj.parse(txt)
            except CostCap as e: stop[0] = True; print("CAP", e, flush=True); return
            except Exception as e: stop[0] = True; print("STOPPED by error:", repr(e)[:300], flush=True); return
            tr = TRUNC in txt
            rec = dict(tid=it["tid"], bin=it["bin"], group=str(it.get("group")), model=m, arm=j["arm"], X=j["X"], s=j["s"], vote_T=None if (tr or v is None) else int(v == T), T_shown=T, verdict_shown=v,
                       credence_shown=c, truncated=tr, text=txt, model_requested=ID[m], model_served=getattr(screen.tl, "served", None), ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), launch=launch, config=cfg)
            with lk: out.write(json.dumps(rec) + "\n"); out.flush()
        first, rest = queue[:100], queue[100:]
        with ThreadPoolExecutor(8) as ex: list(ex.map(one, first))
        tot = spend.d["total"] - s0
        if a.phase == "full" and first and not stop[0]:
            proj = tot / len(first) * len(queue); print(f"[{m}] after {len(first)} calls: spend {tot:.3f}, projection {proj:.2f} vs cap {a.cap}", flush=True)
            if proj > a.cap: print("PROJECTION OVER CAP: stopping", flush=True); return
        if not stop[0]:
            with ThreadPoolExecutor(8) as ex: list(ex.map(one, rest))
        print(f"[{m}] finished launch {launch}, spend {spend.d['total'] - s0:.3f}{' STOPPED' if stop[0] else ''}", flush=True)
    finally:
        try: os.remove(lock)
        except OSError: pass


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--model"); ap.add_argument("--phase", default="full"); ap.add_argument("--cap", type=float, default=0); run(ap.parse_args())
