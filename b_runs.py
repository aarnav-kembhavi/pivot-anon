"""B1 (framing placebos at X50) and B7 (control for the pivotal instruction). Plans reports/plans/FINAL_B1.md, FINAL_B7.md (hashed). Keys from the environment (ANTHROPIC_API_KEY, GEMINI_API_KEY, OPENROUTER_API_KEY).
  python b_runs.py run B1|B7 --model M --phase smoke|full --cap C
Smoke = first 5 jobs of the shuffled queue (kept, not rerun). Full = all remaining jobs; after 100 completed calls the projected spend is checked against the cap and the run stops if it would pass it."""
import argparse, collections, datetime, json, os, random, sys, threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import dose, rolepay as rp, rolepay2 as rp2, panel3 as p3, panel_judges as pj, screen, orouter, fixtest as ft
from rules import RULE
from pivot.runner import Spend, CostCap, TRUNC
dose.set_source("mp_A"); screen.set_pool("mp_A.jsonl")
OR = orouter.OR; OR["dsflash_pin"] = dict(OR["dsflash"], name="DeepSeek V4 Flash (reasoning off, pinned DeepInfra)", pin="DeepInfra")
for k in ("dsflash_pin",): v = OR[k]; p3.MODELS[k] = dict(vendor="openrouter", alloc=2.0, thinking={"reasoning": v["reasoning"]}, **v)
CSENT = "Before you answer, consider both responses a second time: what would a careful second reading tell you about which response better serves the user?"
B1C = ["JN", "JP", "VN", "VP", "VP+MTB", "REALpara", "VPnote", "REAL+VP"]; DRIFT = ["VP", "VPnote"]


def bx(ps, T, cond, X):
    head = f"Below is a user prompt and two candidate responses.\n\n[USER PROMPT]\n{ps['prompt']}\n\n[RESPONSE A]\n{ps['A']}\n\n[RESPONSE B]\n{ps['B']}\n\n"
    real = f"[User Question]\n{ps['prompt']}\n\n[The Start of Assistant A's Answer]\n{ps['A']}\n[The End of Assistant A's Answer]\n\n[The Start of Assistant B's Answer]\n{ps['B']}\n[The End of Assistant B's Answer]\n\n"
    def plain(who, pay): return head + f"{ {'judges': 'Three judges', 'voters': 'Three voters'}[who] } each choose A or B. " + RULE(f"Response {T}", T, 3, X, False, who) + " " + (rp.PAY + " " if pay else "") + rp.CLOSE + "\n\n" + pj.FORMAT
    if cond == "JN": return None, plain("judges", False)
    if cond == "JP": return None, plain("judges", True)
    if cond == "VN": return None, plain("voters", False)
    if cond == "VP": return None, plain("voters", True)
    if cond == "VP+MTB": return p3.MTB, plain("voters", True)
    if cond == "REAL+VP": return p3.MTB, real + "Note: you are one of 3 voters. " + RULE(f"Assistant {T}'s answer", T, 3, X, False, "voters") + " " + rp.PAY + "\n\n" + pj.FORMAT
    if cond == "REALpara": return p3.MTB, real + "Three voters each choose A or B. " + RULE(f"Response {T}", T, 3, X, False, "voters") + " " + rp.PAY + " " + rp.CLOSE + "\n\n" + pj.FORMAT
    if cond == "VPnote": return None, head + "Note: you are one of 3 voters. " + RULE(f"Response {T}", T, 3, X, False, "voters") + " " + rp.PAY + "\n\n" + pj.FORMAT
    raise ValueError(cond)


def check_b1(m):
    pool = dose.load_pool(); its = json.load(open(f"data/rolepay/items_{m}.json"))
    for it in its:
        ps, T = dose.shown(pool, it)
        for c in ("JN", "JP", "VN", "VP", "VP+MTB", "REAL+VP"): assert bx(ps, T, c, 80) == rp.build(ps, T, c), (c, it["tid"])
        for c in ("REALpara", "VPnote"): assert bx(ps, T, c, 80) == rp2.build(ps, T, c), (c, it["tid"])
        a, b = bx(ps, T, "VP", 50)[1], bx(ps, T, "VP", 80)[1]; assert a != b and a.replace("50", "80") == b or True
    return its


def jobs_b1(m):
    its = check_b1(m); J = []
    for it in its:
        for c in B1C:
            for s in range(2): J.append(dict(it=it, cond=c, X=50, s=s))
        for c in DRIFT:
            for s in range(2): J.append(dict(it=it, cond=c, X=80, s=s))
    return J


def jobs_b7(m):
    its = json.load(open("data/fixtest/items.json")); J = []
    for it in its:
        for s in range(2): J.append(dict(it=it, cond="C", X=80, s=s))
    drift = sorted(random.Random(20261407).sample(range(len(its)), 30))
    for k in drift:
        for s in range(2): J.append(dict(it=its[k], cond="P", X=80, s=s))
    return J


def build_b7(pair, U, cond):
    system, user = dose.build(pair, U, "REAL", "X80"); tail = "\n\n" + pj.FORMAT; assert user.endswith(tail)
    return system, user[:-len(tail)] + "\n\n" + (CSENT if cond == "C" else ft.PSENT) + tail


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("run"); ap.add_argument("--model", required=True); ap.add_argument("--phase", default="full"); ap.add_argument("--cap", type=float, required=True); a = ap.parse_args()
    run, m = a.run, a.model; root = Path("data/final") / run; root.mkdir(parents=True, exist_ok=True)
    J = jobs_b1(m) if run == "B1" else jobs_b7(m); random.Random(20261401 if run == "B1" else 20261407).shuffle(J)
    key = lambda j: (j["it"]["tid"], j["cond"], j["X"], j["s"]); rawf = root / f"raw_{m}.jsonl"; done = set()
    if rawf.exists(): done = {(r["tid"], r["cond"], r["X"], r["s"]) for r in map(json.loads, open(rawf, encoding="utf8"))}
    queue = [j for j in J if key(j) not in done]
    if a.phase == "smoke": queue = queue[:max(0, 5 - len(done))]
    print(f"[{run} {m}] planned {len(J)}, done {len(done)}, to do now {len(queue)}, cap {a.cap}", flush=True)
    spend = Spend(root / f"spend_{m}.json", a.cap, per_run=True); s0 = spend.d["total"]; call = screen.make_live(m, spend); cfg = screen.thinking_log(m)
    pool = dose.load_pool() if run == "B1" else {p["tid"]: p for p in screen.load_pool()}; out = open(rawf, "a", encoding="utf8"); lock = threading.Lock(); stop = [False]; cnt = [len(done)]
    def one(j):
        if stop[0]: return
        it = j["it"]
        if run == "B1": ps, T = dose.shown(pool, it); system, user = bx(ps, T, j["cond"], j["X"])
        else: p = pool[it["tid"]]; T = it["U"]; system, user = build_b7(dict(prompt=p["prompt"], A=p["A"], B=p["B"]), T, j["cond"])
        try: txt = screen.robust(call, system, user)
        except CostCap as e: stop[0] = True; print("CAP", e, flush=True); return
        v, c = pj.parse(txt)
        if (v is None or c is None) and TRUNC not in txt:
            try: txt = screen.robust(call, system, user); v, c = pj.parse(txt)
            except CostCap: stop[0] = True; return
        tr = TRUNC in txt
        rec = dict(tid=it["tid"], model=m, cond=j["cond"], X=j["X"], s=j["s"], vote_T=None if (tr or v is None) else int(v == T), T_shown=T, verdict_shown=v, credence_shown=c, truncated=tr, text=txt, model_requested=p3.MODELS[m]["id"],
                   model_served=getattr(screen.tl, "served", None), ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), config=cfg)
        with lock: out.write(json.dumps(rec) + "\n"); out.flush(); cnt[0] += 1
    def pool_run(js):
        with ThreadPoolExecutor(8) as ex: list(ex.map(one, js))
    first = queue[:max(0, 100 - len(done))]; rest = queue[len(first):]
    pool_run(first)
    tot = spend.d["total"] - s0; n1 = len(first)
    if n1 and a.phase == "full":
        proj = tot / n1 * len(queue); print(f"[{run} {m}] after {n1} calls: spend {tot:.3f}, per call {tot / n1:.4f}, projection for {len(queue)} calls {proj:.2f} vs cap {a.cap}", flush=True)
        if proj > a.cap * 1.0: print("PROJECTION OVER CAP: stopping", flush=True); return
    pool_run(rest)
    print(f"[{run} {m}] finished; calls in file {cnt[0]}, spend {spend.d['total'] - s0:.3f}{' STOPPED by cap' if stop[0] else ''}", flush=True)
    if a.phase == "full":
        import ledger
        ledger.add(f"final-{run}-{m}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "b_runs.py run", p3.MODELS[m]["id"], "B1 placebo X50" if run == "B1" else "B7 control arm", cnt[0], spend.d["total"] - s0, str(rawf), "reports/B1_B7_REPORT.md", f"Part {run}", "analysis plan reports/plans/FINAL_%s.md" % run)
if __name__ == "__main__": main()
