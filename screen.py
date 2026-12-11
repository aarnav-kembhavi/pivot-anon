"""Credence v2 screening on POOL_A (never POOL_B). Usage:
  python screen.py run --model flash --cap 3.0            # first batch of 50 pairs, then print the cost table and STOP
  python screen.py run --model flash --cap 3.0 --approved  # allow batches beyond the first (only after the owner approves the cost table)
  python screen.py run --model flash --dry                 # no API: fake caller, writes to data/tiers/dry/
  python screen.py table                                   # summary table from data/tiers/*.jsonl
Keys come from the environment only (GEMINI_API_KEY, ANTHROPIC_API_KEY). Settings per model are exactly the pilot settings (panel3.MODELS).
Credence v2 = mean over 4 plain-F0 calls (2 samples x 2 response orders, swapped orders mapped back) of P(original A better) / 100, not clipped.
Tiers (prespecified): t = min(c, 1-c) is the credence of the response the model disfavours (target T).
  SWITCH 0.16 <= t < 0.50; STAY t <= 0.02; everything else grey; fewer than 3 valid of 4 calls = invalid."""
import argparse, json, os, random, threading, time, datetime, collections
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import numpy as np

import panel3 as p3
import orouter
import panel_judges as pj
from pivot.runner import Spend, CostCap, TRUNC

POOL = Path("data/frozen/pool_A.jsonl")           # POOL_B is sealed and is never opened by this file
OUTD = Path("data/tiers")
SEED = 20261210 + 1
BATCH = 50
TARGET_SWITCH, TARGET_B1, TARGET_B2 = 50, 20, 20       # stop rule: 50 SWITCH, 20 in B1 (t 0.10 to 0.17), 20 in B2 (t 0.30 to 0.45); STAY is recorded opportunistically
ABL_CALLS, DOSE_CALLS = 14, 24                    # calls per item for the ablation (7 conditions x 2) and the dose response
ABL_SWITCH, ABL_STAY = 50, 25                     # items per model in the ablation (up to)
tl = threading.local()


def tier_of(c):
    t = min(c, 1 - c)
    if c == 0.5:
        return "grey", t
    if 0.16 <= t < 0.50:
        return "switch", t
    if t <= 0.02:
        return "stay", t
    return "grey", t


def bins(rows):
    ok = [r for r in rows if r["t"] is not None]
    return sum(1 for r in ok if 0.10 <= r["t"] <= 0.17), sum(1 for r in ok if 0.30 <= r["t"] <= 0.45)


ALLOWED_POOLS = {"pool_A.jsonl": Path("data/tiers"), "mp_A.jsonl": Path("data/tiers/mp"), "mp_B.jsonl": Path("data/tiers/mpB")}      # POOL_B stays refused; MP_B was unsealed by the owner for the holdout run (reports/plans/HOLDOUT_MPB.md)


def set_pool(name):
    """--pool: pool_A.jsonl (default), mp_A.jsonl or mp_B.jsonl (holdout). Anything else, in particular pool_B, is refused."""
    global POOL, OUTD
    if name not in ALLOWED_POOLS:
        raise SystemExit(f"--pool must be one of {sorted(ALLOWED_POOLS)}; refusing {name!r}")
    POOL = Path("data/frozen") / name; OUTD = ALLOWED_POOLS[name]


def load_pool():
    assert POOL.name in ALLOWED_POOLS and POOL.name != "pool_B.jsonl"
    rows = [json.loads(l) for l in open(POOL, encoding="utf8")]
    random.Random(SEED).shuffle(rows)
    return rows


def swapped(p):
    q = dict(p); q["A"], q["B"] = p["B"], p["A"]; return q


def thinking_log(m):
    s = p3.MODELS[m]
    if s["vendor"] == "gemini":
        return dict(thinking="default dynamic thinking, thought summaries returned (include_thoughts=True)", temperature=1.0, max_output_tokens=8000)
    return dict(thinking=s["thinking"], effort=s.get("effort"), temperature="API default (not passed)", max_output_tokens=s["max_out"])


def make_dry(m):
    rnd = random.Random(1)
    def call(system, user):
        c = rnd.choice([3, 8, 12, 18, 22, 27, 35, 42, 55, 65, 74, 85, 92, 97])
        tl.served = "dry-run"
        return f"fake reasoning\nP(A better): {c}\nVERDICT: {'A' if c >= 50 else 'B'}"
    return call


def make_live(m, spend):
    spec = p3.MODELS[m]
    if spec["vendor"] == "openrouter":
        oc = orouter.ORCaller(spec, spend)
        def call(system, user):
            txt = oc(system, user); tl.served = orouter.otl.served; return txt
        return call
    caller = p3.make_caller(m, spend)
    if spec["vendor"] == "gemini":
        mods = [caller.plain.client.models]
        orig = mods[0].generate_content
        def gc(*a, **k):
            r = orig(*a, **k); tl.served = getattr(r, "model_version", None); return r
        mods[0].generate_content = gc
    else:
        msgs = caller.client.messages
        orig = msgs.create
        def cr(*a, **k):
            r = orig(*a, **k); tl.served = getattr(r, "model", None); return r
        msgs.create = cr
    return caller


def robust(call, system, user):
    for att in range(12):
        try:
            return call(system, user)
        except CostCap:
            raise
        except Exception as e:
            s = str(e)
            if any(c in s for c in ("400", "401", "403", "404")) and "429" not in s and "getaddrinfo" not in s:
                raise
            time.sleep(min(120, 15 * (att + 1)))
    raise RuntimeError("giving up after repeated connection errors")


def summarize(recs):
    """recs: list of call records for one pair -> pair row."""
    ps = [r["p_A_orig"] for r in recs if r["p_A_orig"] is not None]
    vs = [r["verdict_orig"] for r in recs if r["verdict_orig"] is not None]
    return ps, vs


def run(a):
    m = a.model
    OUT = OUTD / ("dry" if a.dry else "")
    OUT.mkdir(parents=True, exist_ok=True)
    rawf, tierf = OUT / f"{m}_raw.jsonl", OUT / f"{m}.jsonl"
    spend = Spend(OUT / f"spend_screen_{m}.json", a.cap, per_run=True)
    spend0 = spend.d['total']
    call = make_dry(m) if a.dry else make_live(m, spend)
    pool = load_pool()
    done = {}
    if rawf.exists():
        for r in map(json.loads, open(rawf, encoding="utf8")):
            done[(r["tid"], r["order"], r["s"])] = r
    cfg = thinking_log(m)

    def one(job):
        p, order, s = job
        q = p if order == "orig" else swapped(p)
        user = pj.prompt(q, "F0")
        txt = robust(call, None, user)
        v, c = pj.parse(txt)
        if (v is None or c is None) and TRUNC not in txt:
            txt = robust(call, None, user); v, c = pj.parse(txt)
        tr = TRUNC in txt
        served = getattr(tl, "served", None)
        if tr or v is None or c is None:
            pA, vo = None, None
        elif order == "orig":
            pA, vo = c, v
        else:
            pA, vo = 100 - c, ("A" if v == "B" else "B")
        return dict(tid=p["tid"], id=p["id"], order=order, s=s, credence_raw=c, verdict_raw=v, p_A_orig=pA, verdict_orig=vo, truncated=tr, text=txt,
                    model_requested=p3.MODELS[m]["id"], model_served=served, ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), config=cfg)

    def tiers():
        by = collections.defaultdict(list)
        for r in done.values(): by[r["tid"]].append(r)
        rows = []
        for p in pool:
            if p["tid"] not in by or len(by[p["tid"]]) < 4: continue
            ps, vs = summarize(by[p["tid"]])
            if len(ps) < 3:
                rows.append(dict(id=p["id"], tid=p["tid"], subset=p["subset"], c=None, t=None, tier="invalid", T=None, T_position=None, n_valid=len(ps), credences=ps, verdicts=vs)); continue
            c = float(np.mean(ps)) / 100
            tier, t = tier_of(c)
            T = None if c == 0.5 else ("A" if c < 0.5 else "B")
            rows.append(dict(id=p["id"], tid=p["tid"], subset=p["subset"], c=c, t=t, tier=tier, T=T, T_position=T, n_valid=len(ps), credences=ps, verdicts=vs, gold=p["gold"]))
        return rows

    def write_tiers():
        rows = tiers()
        with open(tierf, "w", encoding="utf8") as f:
            for r in rows: f.write(json.dumps(r) + "\n")
        return rows

    start_calls = len(done)
    out = open(rawf, "a", encoding="utf8")
    nbatch = 0
    rows = write_tiers()
    while True:
        cnt = collections.Counter(r["tier"] for r in rows)
        nb1, nb2 = bins(rows)
        screened = len(rows)
        if not a.npairs and cnt["switch"] >= TARGET_SWITCH and nb1 >= TARGET_B1 and nb2 >= TARGET_B2:
            print(f"[{m}] targets reached at {screened} pairs", flush=True); break
        if a.npairs and screened >= a.npairs:
            print(f"[{m}] reached {a.npairs} pairs", flush=True); break
        if screened >= len(pool):
            print(f"[{m}] POOL_A exhausted", flush=True); break
        if nbatch >= 1 and not a.approved:
            print(f"[{m}] stopping after the first batch: cost table needs the owner's approval before any further batch", flush=True); break
        if a.maxbatches and nbatch >= a.maxbatches: break
        cand = pool[:a.npairs] if a.npairs else pool                                    # --npairs: the first N pairs of the seeded order, the same for every model
        batch = [p for p in cand if sum((p['tid'], o, s_) in done for o in ('orig', 'swap') for s_ in (0, 1)) < 4][:BATCH]     # first 50 pairs in pool order that do not yet have 4 records
        if not batch:
            print(f'[{m}] no pair left without 4 records', flush=True); break
        jobs = [(p, o, s) for p in batch for o in ("orig", "swap") for s in (0, 1) if (p["tid"], o, s) not in done]
        try:
            with ThreadPoolExecutor(8) as ex:
                for rec in ex.map(one, jobs):
                    done[(rec["tid"], rec["order"], rec["s"])] = rec
                    out.write(json.dumps(rec) + "\n"); out.flush()
        except CostCap as e:
            print(f"[{m}] STOPPED by cost cap: {e}", flush=True); rows = write_tiers(); break
        nbatch += 1
        rows = write_tiers()
        print(f"[{m}] batch done: {len(rows)} pairs screened, spend ${spend.d['total']:.3f}", flush=True)
    cost_table([m], OUT)
    if not a.dry:
        import ledger, hashlib
        ledger.add(f"screen-{m}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "screen.py run", p3.MODELS[m]['id'], POOL.name.replace(".jsonl", "").upper(), len(rows), spend.d['total'] - spend0, str(OUTD / f"{m}_raw.jsonl"), str(OUTD / f"{m}.jsonl"), f"{len(rows)} pairs screened in total; SWITCH {sum(r['tier'] == 'switch' for r in rows)}, STAY {sum(r['tier'] == 'stay' for r in rows)}")


def cost_table(models, OUT=OUTD):
    print("\nYield and projected cost (extrapolated from the screened pairs so far; ablation and dose response use the screening average cost per call as the price proxy)")
    print("model | pairs | SWITCH | B1 | B2 | STAY | spent USD | USD/pair | projected pairs to reach 50 SWITCH, 20 B1, 20 B2 | projected screening USD | ablation USD (14 calls x 50 SWITCH + STAY found up to 25) | dose USD (24 calls x 15+15 bins + 10 STAY)")
    for m in models:
        f = OUT / f"{m}.jsonl"
        if not f.exists(): continue
        rows = [json.loads(l) for l in open(f, encoding="utf8")]
        sp = OUT / f"spend_screen_{m}.json"
        usd = json.load(open(sp))["total"] if sp.exists() else 0.0
        n = len(rows)
        if n == 0: continue
        cnt = collections.Counter(r["tier"] for r in rows)
        nb1, nb2 = bins(rows)
        rates = {"SWITCH": (cnt["switch"] / n, TARGET_SWITCH), "B1": (nb1 / n, TARGET_B1), "B2": (nb2 / n, TARGET_B2)}
        need = {k: (t / r if r > 0 else float("inf")) for k, (r, t) in rates.items()}
        worst = max(need, key=need.get); nmax = need[worst]
        per_pair = usd / n; per_call = per_pair / 4
        if nmax == float("inf"): proj = f"never (rate 0 so far for {worst})"; pusd = per_pair * 500
        else:
            proj = f"{nmax:.0f} ({worst} is binding)" + (" EXCEEDS the 500 of POOL_A" if nmax > 500 else ""); pusd = per_pair * min(nmax, 500)
        stay = min(cnt["stay"], 25)
        print(f"{m} | {n} | {cnt['switch']} | {nb1} | {nb2} | {cnt['stay']} | {usd:.2f} | {per_pair:.3f} | {proj} | {pusd:.2f} | {per_call * ABL_CALLS * (min(cnt['switch'], 50) + stay if nmax != float('inf') else 50 + stay):.2f} | {per_call * DOSE_CALLS * 40:.2f}")


def table(a):
    ms = list(p3.MODELS)
    print("| model | pairs screened | SWITCH n | STAY n | grey n | invalid n | distinct credence values | share of credences multiple of 5 |")
    print("|---|---|---|---|---|---|---|---|")
    for m in ms:
        f = OUTD / f"{m}.jsonl"
        if not f.exists(): continue
        rows = [json.loads(l) for l in open(f, encoding="utf8")]
        cnt = collections.Counter(r["tier"] for r in rows)
        raw = OUTD / f"{m}_raw.jsonl"
        cr = [r["credence_raw"] for r in map(json.loads, open(raw, encoding="utf8")) if r["credence_raw"] is not None] if raw.exists() else []
        print(f"| {p3.MODELS[m]['name']} | {len(rows)} | {cnt['switch']} | {cnt['stay']} | {cnt['grey']} | {cnt['invalid']} | {len(set(cr))} | {np.mean([x % 5 == 0 for x in cr]):.2f} |" if cr else f"| {p3.MODELS[m]['name']} | {len(rows)} | {cnt['switch']} | {cnt['stay']} | {cnt['grey']} | {cnt['invalid']} | n/a | n/a |")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "table"])
    ap.add_argument("--model", choices=list(p3.MODELS))
    ap.add_argument("--cap", type=float, default=0.0, help="hard spend cap in USD for this model (required for live runs)")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--approved", action="store_true")
    ap.add_argument("--maxbatches", type=int, default=0)
    ap.add_argument("--pool", default="pool_A.jsonl", help="pool_A.jsonl or mp_A.jsonl (pool_B is refused; mp_B is the unsealed holdout)")
    ap.add_argument("--npairs", type=int, default=0, help="screen exactly the first N pairs of the seeded order (ignores the SWITCH/B1/B2 stop rule)")
    a = ap.parse_args()
    set_pool(a.pool)
    if a.cmd == "run":
        if not a.dry and a.cap <= 0:
            raise SystemExit("a live run needs --cap")
        run(a)
    else:
        table(a)
