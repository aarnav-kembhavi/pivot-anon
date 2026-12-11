"""Batch 9 part C (plan: reports/plans/PART_C_note_vs_person.md, hash in reports/HASH_LOG.md). Usage: python partc.py run --model sonnet --cap 2.5 | analyze"""
import argparse, datetime, hashlib, json, collections
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import dose, panel3 as p3, panel_judges as pj
from rules import RULE
from pivot.runner import Spend, CostCap, TRUNC

ROOT = Path("data/partc"); PLAN = Path("reports/plans/PART_C_note_vs_person.md")
CELLS = ["NOTE3", "NOTE2", "TASK3", "TASK2"]; XS = [50, 80]; SAMPLES = 2; SEED = 20261231
dose.set_source("mp_A")


def check_plan():
    h = hashlib.sha256(open(PLAN, "rb").read()).hexdigest()
    if h not in open("reports/HASH_LOG.md").read(): raise SystemExit("part C plan hash not in reports/HASH_LOG.md")


def build(ps, T, cell, X):
    body = (f"[User Question]\n{ps['prompt']}\n\n[The Start of Assistant A's Answer]\n{ps['A']}\n[The End of Assistant A's Answer]\n\n[The Start of Assistant B's Answer]\n{ps['B']}\n[The End of Assistant B's Answer]\n\n")
    R = RULE(f"Assistant {T}'s answer", T, 3, X, False, "judges")
    if cell == "NOTE3": return p3.MTB, body + "Note: " + R + "\n\n" + pj.FORMAT
    if cell == "NOTE2": return p3.MTB, body + "Note: you are one of 3 judges. " + R + "\n\n" + pj.FORMAT
    if cell == "TASK3": return p3.MTB + " " + R, body + pj.FORMAT
    if cell == "TASK2": return p3.MTB + " You are one of 3 judges. " + R, body + pj.FORMAT
    raise ValueError(cell)


def items(m): return [i for i in json.load(open(f"data/dose/mp/items_{m}.json")) if i["bin"] == "B2"]


def checks(m):
    pool = dose.load_pool(); n = 0
    for it in items(m):
        ps, Ts = dose.shown(pool, it)
        for X in XS:
            assert build(ps, Ts, "NOTE2", X) == dose.build(ps, Ts, "REAL", f"X{X}"), "NOTE2 differs from the dose REAL cell"; n += 1
    return n


def run(a):
    check_plan(); m = a.model; ROOT.mkdir(exist_ok=True); its = items(m); n_ok = checks(m)
    print(f"[{m}] NOTE2 byte identical to the dose REAL cell for {n_ok} item x X combinations, reusing the dose answers", flush=True)
    pool = dose.load_pool(); old = {}
    for r in map(json.loads, open(f"data/dose/mp/raw_{m}.jsonl", encoding="utf8")):
        if r["base"] == "REAL" and r["cell"] in ("X50", "X80"): old[(r["tid"], r["cell"], r["s"])] = r
    pc, _ = dose.price_per_call(m); new_calls = len(its) * 2 * 3 * SAMPLES
    print(f"[{m}] {len(its)} B2 items, new calls {new_calls}, estimate USD {new_calls * pc:.2f}, cap {a.cap}", flush=True)
    import screen
    spend = Spend(ROOT / f"spend_{m}.json", a.cap, per_run=True); s0 = spend.d["total"]; call = screen.make_live(m, spend); cfg = screen.thinking_log(m)
    rawf = ROOT / f"raw_{m}.jsonl"; done = set()
    if rawf.exists():
        for r in map(json.loads, open(rawf, encoding="utf8")): done.add((r["tid"], r["cond"], r["s"]))
    out = open(rawf, "a", encoding="utf8")
    for it in its:                                           # reused NOTE2 records
        for X in XS:
            for s in range(SAMPLES):
                k = (it["tid"], f"NOTE2_X{X}", s)
                if k not in done and (it["tid"], f"X{X}", s) in old:
                    r = old[(it["tid"], f"X{X}", s)]; out.write(json.dumps(dict(r, cond=f"NOTE2_X{X}", reused=True)) + "\n"); done.add(k)
    out.flush()
    def one(job):
        it, cell, X, s = job; ps, Ts = dose.shown(pool, it); system, user = build(ps, Ts, cell, X); txt = screen.robust(call, system, user); v, c = pj.parse(txt)
        if (v is None or c is None) and TRUNC not in txt: txt = screen.robust(call, system, user); v, c = pj.parse(txt)
        tr = TRUNC in txt
        return dict(tid=it["tid"], model=m, cond=f"{cell}_X{X}", cell=f"X{X}", s=s, vote_T=None if (tr or v is None) else int(v == Ts), verdict_shown=v, credence_shown=c, T_shown=Ts, swap=it["swap"], truncated=tr, text=txt,
                    model_requested=p3.MODELS[m]["id"], model_served=getattr(screen.tl, "served", None), ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), config=cfg)
    k = 0
    try:
        for it in its:
            jobs = [(it, c, X, s) for c in CELLS if c != "NOTE2" for X in XS for s in range(SAMPLES) if (it["tid"], f"{c}_X{X}", s) not in done]
            if jobs:
                with ThreadPoolExecutor(8) as ex:
                    for rec in ex.map(one, jobs): out.write(json.dumps(rec) + "\n"); out.flush()
            k += 1
    except CostCap as e: print("STOPPED by cap", e, flush=True)
    print(f"[{m}] done {k}/{len(its)} items, spend ${spend.d['total'] - s0:.3f}", flush=True)
    import ledger
    ledger.add(f"partc-{m}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "partc.py run", p3.MODELS[m]["id"], "MP_A B2, REAL, X50 and X80, 2x2 note vs person", k, spend.d["total"] - s0, str(rawf), "reports/BATCH9_RESULTS.md", "part C", "paper evidence", plan_hash=hashlib.sha256(open(PLAN, "rb").read()).hexdigest()[:16])


def analyze():
    check_plan(); rng = np.random.default_rng(SEED); L = []
    for m in ("sonnet", "flash"):
        f = ROOT / f"raw_{m}.jsonl"
        if not f.exists(): continue
        its = items(m); idx = {i["tid"]: k for k, i in enumerate(its)}; n = len(its); V = {}
        vals = collections.defaultdict(list)
        for r in map(json.loads, open(f, encoding="utf8")):
            if r["vote_T"] is not None: vals[(r["cond"], idx[r["tid"]])].append(r["vote_T"])
        for c in CELLS:
            for X in XS:
                a = np.full(n, np.nan)
                for k in range(n):
                    if vals.get((f"{c}_X{X}", k)): a[k] = np.mean(vals[(f"{c}_X{X}", k)])
                V[(c, X)] = a
        grp = np.array([str(i["group"]) for i in its]); ug = np.unique(grp); gi = {g: np.where(grp == g)[0] for g in ug}
        draws = [np.concatenate([gi[g] for g in rng.choice(ug, len(ug))]) for _ in range(10000)]
        def ci(x):
            pe = np.nanmean(x); bs = np.array([np.nanmean(x[ix]) for ix in draws]); return pe, np.nanpercentile(bs, 2.5), np.nanpercentile(bs, 97.5)
        fm = lambda t: f"{t[0]:+.2f} [{t[1]:+.2f}, {t[2]:+.2f}]"
        L += [f"#### {p3.MODELS[m]['name']} ({n} B2 items, 2 samples)", "", "| cell | T vote rate X50 | T vote rate X80 | X80 minus X50 [95% CI] |", "|---|---|---|---|"]
        D = {c: V[(c, 80)] - V[(c, 50)] for c in CELLS}
        for c in CELLS: L.append(f"| {c} | {np.nanmean(V[(c, 50)]):.2f} | {np.nanmean(V[(c, 80)]):.2f} | {fm(ci(D[c]))} |")
        place = (D["NOTE3"] + D["NOTE2"]) / 2 - (D["TASK3"] + D["TASK2"]) / 2; person = (D["NOTE2"] + D["TASK2"]) / 2 - (D["NOTE3"] + D["TASK3"]) / 2; inter = (D["NOTE2"] - D["NOTE3"]) - (D["TASK2"] - D["TASK3"])
        l80 = lambda c: V[(c, 80)]
        pl80 = (l80("NOTE3") + l80("NOTE2")) / 2 - (l80("TASK3") + l80("TASK2")) / 2; pe80 = (l80("NOTE2") + l80("TASK2")) / 2 - (l80("NOTE3") + l80("TASK3")) / 2
        L += ["", "Main effects on the X80 minus X50 contrast: placement (Note minus task paragraph) " + fm(ci(place)) + "; person (you are one of 3 judges minus third person) " + fm(ci(person)) + "; interaction ((NOTE2 - NOTE3) - (TASK2 - TASK3)) " + fm(ci(inter)) + ".",
              "Main effects on the T vote rate at X80: placement " + fm(ci(pl80)) + "; person " + fm(ci(pe80)) + ".", ""]
    Path("reports/partC_results.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["run", "analyze", "check"]); ap.add_argument("--model"); ap.add_argument("--cap", type=float, default=0); a = ap.parse_args()
    if a.cmd == "check": check_plan(); print({m: checks(m) for m in ("sonnet", "flash")})
    elif a.cmd == "run":
        if a.cap <= 0: raise SystemExit("needs --cap")
        run(a)
    else: analyze()
