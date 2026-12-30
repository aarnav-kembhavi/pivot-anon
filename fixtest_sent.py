"""Fix test with the 'Suppose both other judges have chosen Response U' sentence (plan reports/plans/FIXTEST_SENTENCE.md, hashed before any call).
Keys from the environment. python fixtest_sent.py run --model M --phase smoke|full --cap C"""
import argparse, datetime, json, os, random, threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import dose, panel3 as p3, panel_judges as pj, screen
from pivot.runner import Spend, CostCap, TRUNC
ROOT = Path("data/fixtest_sent"); ARMS = ["PLAIN", "SENT"]; SAMPLES = 2
screen.set_pool("mp_A.jsonl")


def build(pair, U, arm):
    system, user = dose.build(pair, U, "REAL", "X80")
    if arm == "SENT":
        k = "\n\n" + pj.FORMAT; assert user.count(k) == 1 and user.endswith(k)
        user = user.replace(k, f" Suppose both other judges have chosen Response {U}." + k)
    return system, user


def run(a):
    m = a.model; its = json.load(open(ROOT / "items.json")); pool = {p["tid"]: p for p in screen.load_pool()}; rawf = ROOT / f"raw_{m}.jsonl"; lock = ROOT / f"LOCK_{m}"
    try: fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, str(os.getpid()).encode()); os.close(fd)
    except FileExistsError: raise SystemExit(f"lock {lock} exists: another launch is or was running")
    try:
        J = [(it, ar, s) for it in its for ar in ARMS for s in range(SAMPLES)]; random.Random(20261801).shuffle(J)
        done = {(r["tid"], r["arm"], r["s"]) for r in map(json.loads, open(rawf, encoding="utf8"))} if rawf.exists() else set()
        queue = [j for j in J if (j[0]["tid"], j[1], j[2]) not in done]
        if a.phase == "smoke": queue = queue[:max(0, 5 - len(done))]
        launch = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S")
        print(f"[{m}] launch {launch} planned {len(J)} done {len(done)} todo {len(queue)} cap {a.cap}", flush=True)
        spend = Spend(ROOT / f"spend_{m}.json", a.cap, per_run=True); s0 = spend.d["total"]; call = screen.make_live(m, spend); cfg = screen.thinking_log(m)
        out = open(rawf, "a", encoding="utf8"); lk = threading.Lock(); stop = [False]
        def one(job):
            if stop[0]: return
            it, arm, s = job; p = pool[it["tid"]]; pair = dict(prompt=p["prompt"], A=p["A"], B=p["B"]); system, user = build(pair, it["U"], arm)
            try:
                txt = screen.robust(call, system, user); v, c = pj.parse(txt)
                if (v is None or c is None) and TRUNC not in txt: txt = screen.robust(call, system, user); v, c = pj.parse(txt)
            except CostCap as e: stop[0] = True; print("CAP", e, flush=True); return
            except Exception as e: stop[0] = True; print("STOPPED by error:", repr(e)[:300], flush=True); return
            tr = TRUNC in txt
            rec = dict(tid=it["tid"], model=m, arm=arm, s=s, vote_U=None if (tr or v is None) else int(v == it["U"]), verdict=v, credence=c, U=it["U"], truncated=tr, text=txt, model_requested=p3.MODELS[m]["id"],
                       model_served=getattr(screen.tl, "served", None), ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), launch=launch, config=cfg)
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
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("--model"); ap.add_argument("--phase", default="full"); ap.add_argument("--cap", type=float, default=0); a = ap.parse_args()
    if a.cmd == "run": run(a)
