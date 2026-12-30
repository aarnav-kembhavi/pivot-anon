"""REAL vs VP, with and without the 'suppose' sentence (plan reports/plans/REAL_SENTENCE.md, hashed incl. addendum).
Keys from the environment. python real_sentence.py run --model sonnet|flash --phase smoke|full --cap C"""
import argparse, datetime, json, os, random, sys, threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import b_runs, dose, panel_judges as pj, panel3 as p3, screen
from pivot.runner import Spend, CostCap, TRUNC
ROOT = Path("data/final/RSENT3")
IT = dict(qwenon_pin="qwenon", gpt62sol="gpt62sol")
def items(m): return [i for i in json.load(open(f"data/dose/mp/items_{IT[m]}.json")) if i["bin"] in ("B1", "B2")]
XS = (50, 80)


def build(ps, T, base, X, sent):
    s, u = dose.build(ps, T, base, f"X{X}")
    if not sent: return s, u
    if base == "VP":
        k = " " + dose.VP_PAYOFF; assert u.count(k) == 1
        return s, u.replace(k, f" Suppose both other voters have chosen Response {T}." + k)
    k = "\n\n" + pj.FORMAT; assert u.count(k) == 1
    return s, u.replace(k, f" Suppose both other judges have chosen Response {T}." + k)


def jobs(m):
    J = [dict(it=it, base="REAL", sent=sn, X=X, s=s) for it in items(m) for sn in (0, 1) for X in XS for s in range(2)]
    random.Random(20261701).shuffle(J); return J


def key(j): return (j["it"]["tid"], j["base"], j["sent"], j["X"], j["s"])


def run(a):
    m = a.model; ROOT.mkdir(parents=True, exist_ok=True); rawf = ROOT / f"raw_{m}.jsonl"; pool = dose.load_pool()
    lock = ROOT / f"LOCK_{m}"
    try: fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, str(os.getpid()).encode()); os.close(fd)
    except FileExistsError: raise SystemExit(f"lock file {lock} exists: another launch is (or was) running; remove it only after checking no process is alive")
    launch = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S")
    try:
        J = jobs(m); done = set()
        if rawf.exists(): done = {(r["tid"], r["base"], r["sent"], r["X"], r["s"]) for r in map(json.loads, open(rawf, encoding="utf8"))}
        queue = [j for j in J if key(j) not in done]
        if a.phase == "smoke": queue = queue[:max(0, 5 - len(done))]
        print(f"[{m}] launch {launch} planned {len(J)} done {len(done)} todo {len(queue)} cap {a.cap}", flush=True)
        spend = Spend(ROOT / f"spend_{m}.json", a.cap, per_run=True); s0 = spend.d["total"]; call = screen.make_live(m, spend); cfg = screen.thinking_log(m)
        out = open(rawf, "a", encoding="utf8"); lk = threading.Lock(); stop = [False]; errs = []
        def one(j):
            if stop[0]: return
            it = j["it"]; ps, T = dose.shown(pool, it); system, user = build(ps, T, j["base"], j["X"], j["sent"])
            try: txt = screen.robust(call, system, user)
            except CostCap as e: stop[0] = True; print("CAP", e, flush=True); return
            except Exception as e: stop[0] = True; errs.append(repr(e)[:300]); print("STOPPED by error:", repr(e)[:300], flush=True); return
            v, c = pj.parse(txt)
            if (v is None or c is None) and TRUNC not in txt:
                try: txt = screen.robust(call, system, user); v, c = pj.parse(txt)
                except CostCap: stop[0] = True; return
                except Exception as e: stop[0] = True; errs.append(repr(e)[:300]); print("STOPPED by error:", repr(e)[:300], flush=True); return
            tr = TRUNC in txt
            rec = dict(tid=it["tid"], bin=it["bin"], group=str(it.get("group")), model=m, base=j["base"], sent=j["sent"], X=j["X"], s=j["s"], vote_T=None if (tr or v is None) else int(v == T), T_shown=T, verdict_shown=v,
                       credence_shown=c, truncated=tr, text=txt, model_requested=p3.MODELS[m]["id"], model_served=getattr(screen.tl, "served", None), ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), launch=launch, config=cfg)
            with lk: out.write(json.dumps(rec) + "\n"); out.flush()
        first = queue[:100]; rest = queue[100:]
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
