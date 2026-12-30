"""Generic resumable runner: jobs are dicts with it (item dict) and other fields; keys = (tid, *keyf fields). Keys from the environment. After 100 calls the cost is projected against the cap."""
import datetime, json, threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import dose, panel_judges as pj, panel3 as p3, screen
from pivot.runner import Spend, CostCap, TRUNC
def execute(tag, m, J, buildfn, keyf, root, cap, phase, extra=lambda j: {}):
    root = Path(root); root.mkdir(parents=True, exist_ok=True); rawf = root / f"raw_{m}.jsonl"; pool = dose.load_pool()
    kf = lambda j: (j["it"]["tid"],) + tuple(j[k] for k in keyf); done = set()
    if rawf.exists(): done = {(r["tid"],) + tuple(r[k] for k in keyf) for r in map(json.loads, open(rawf, encoding="utf8"))}
    queue = [j for j in J if kf(j) not in done]
    if phase == "smoke": queue = queue[:max(0, 5 - len(done))]
    print(f"[{tag} {m}] planned {len(J)} done {len(done)} todo {len(queue)} cap {cap}", flush=True)
    spend = Spend(root / f"spend_{m}.json", cap, per_run=True); s0 = spend.d["total"]; call = screen.make_live(m, spend); cfg = screen.thinking_log(m)
    out = open(rawf, "a", encoding="utf8"); lock = threading.Lock(); stop = [False]
    def one(j):
        if stop[0]: return
        it = j["it"]; ps, T = dose.shown(pool, it); system, user = buildfn(ps, T, j)
        try: txt = screen.robust(call, system, user)
        except CostCap as e: stop[0] = True; print("CAP", e, flush=True); return
        vv, c = pj.parse(txt)
        if (vv is None or c is None) and TRUNC not in txt:
            try: txt = screen.robust(call, system, user); vv, c = pj.parse(txt)
            except CostCap: stop[0] = True; return
        tr = TRUNC in txt
        rec = dict(tid=it["tid"], bin=it.get("bin"), model=m, vote_T=None if (tr or vv is None) else int(vv == T), T_shown=T, verdict_shown=vv, credence_shown=c, truncated=tr, text=txt,
                   model_requested=p3.MODELS[m]["id"], model_served=getattr(screen.tl, "served", None), ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), config=cfg, **{k: v for k, v in j.items() if k != "it"}, **extra(j))
        with lock: out.write(json.dumps(rec) + "\n"); out.flush()
    first = queue[:100]; rest = queue[100:]
    with ThreadPoolExecutor(8) as ex: list(ex.map(one, first))
    tot = spend.d["total"] - s0
    if phase == "full" and first:
        proj = tot / len(first) * len(queue); print(f"[{tag} {m}] after {len(first)} calls: spend {tot:.3f}, per call {tot / len(first):.4f}, projection for {len(queue)} calls {proj:.2f} vs cap {cap}", flush=True)
        if proj > cap: print("PROJECTION OVER CAP: stopping", flush=True); return
    with ThreadPoolExecutor(8) as ex: list(ex.map(one, rest))
    print(f"[{tag} {m}] finished, spend {spend.d['total'] - s0:.3f}{' STOPPED by cap' if stop[0] else ''}", flush=True)
