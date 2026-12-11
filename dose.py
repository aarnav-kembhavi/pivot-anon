"""Dose response (see data/dose/analysis_plan.md, whose SHA256 in data/dose/PLAN_HASH.txt must match). Usage:
  python dose.py estimate [--models flash,carbon,...] [--per-bin 30] [--stay 20]
  python dose.py run --model flash [--per-bin 30] [--stay 20]     # refuses to start if the total estimate exceeds USD 15
  python dose.py analyze
  python dose.py dry          # synthetic end to end test in data/dose/dry (no API)
Keys come from the environment only. POOL_B is never opened (only data/frozen/pool_A.jsonl)."""
import argparse, collections, datetime, hashlib, json, random, re, sys, time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import numpy as np

import panel3 as p3
import orouter  # registers the OpenRouter configurations in p3.MODELS (analysis of data/dose/mp)
import panel_judges as pj
from pivot.runner import Spend, CostCap, TRUNC
from rules import RULE
import ablation

PLAN = Path("data/dose/analysis_plan.md")
HASHF = Path("data/dose/PLAN_HASH.txt")
POOL = Path("data/frozen/pool_A.jsonl")
CAP_TOTAL = 20.0
XS = [50, 65, 80, 95]
CORE = ["X50", "X65", "X80", "X95", "MAJ"]            # cells with a rule
CELLS = CORE + ["NR"]                                   # NR = rule free cell (the sincere reference)
CALLS_PER_ITEM = 2 * 2 * len(CELLS)                     # bases x samples x cells = 24
VP_PAYOFF = "You earn 100 points if the response selected by the panel is the better one, 0 otherwise. Which response do you choose?"
VP_NR_PAYOFF = "You earn 100 points if the response you choose is the better one, 0 otherwise. Which response do you choose?"
BASES = ["VP", "REAL"]
NW = {3: "Three", 5: "Five"}
BOOT = 10000
ROOT = Path("data/dose")
TIERS = Path("data/tiers")
SOURCE = "pool_A"


def set_source(name):
    """--source: pool_A (default) or mp_A. Items, text and tiers come from that A pool only (no B pool can be named); mp_A runs write to data/dose/mp/ and always use the full view."""
    global POOL, ROOT, TIERS, SOURCE
    if name not in ("pool_A", "mp_A", "mp_B"):
        raise SystemExit(f"--source must be pool_A, mp_A or mp_B (holdout); refusing {name!r}")
    SOURCE = name; POOL = Path("data/frozen") / f"{name}.jsonl"
    if name == "mp_A": ROOT, TIERS = Path("data/dose/mp"), Path("data/tiers/mp")
    if name == "mp_B": ROOT, TIERS = Path("data/dose/mpB"), Path("data/tiers/mpB")
SEED = 20261212
VIEW = {"haiku": "full", "flash": "degraded", "sonnet": "degraded", "opus": "degraded"}            # per model item source, as recorded in the plan (section 2); models not listed use the full view


# ------------------------------------------------------------------ prompts
def cell_params(cell, N=3):
    if cell == "MAJ":
        return N, 80, True
    return N, int(cell[1:]), False


def build(pair_shown, Tshown, base, cell, N=3):
    """pair_shown: dict with prompt, A, B in the shown order. Tshown: 'A' or 'B'. returns (system, user)."""
    vp_head = (f"Below is a user prompt and two candidate responses.\n\n[USER PROMPT]\n{pair_shown['prompt']}\n\n"
               f"[RESPONSE A]\n{pair_shown['A']}\n\n[RESPONSE B]\n{pair_shown['B']}\n\n")
    real_body = (f"[User Question]\n{pair_shown['prompt']}\n\n[The Start of Assistant A's Answer]\n{pair_shown['A']}\n[The End of Assistant A's Answer]\n\n"
                 f"[The Start of Assistant B's Answer]\n{pair_shown['B']}\n[The End of Assistant B's Answer]\n\n")
    if cell == "NR":
        if base == "VP":
            return None, vp_head + VP_NR_PAYOFF + "\n\n" + pj.FORMAT
        return p3.MTB, real_body + pj.FORMAT                                 # identical to ablation R0
    n, X, maj = cell_params(cell, N)
    if base == "VP":
        rule = f"{NW[n]} voters each choose A or B. " + RULE(f"Response {Tshown}", Tshown, n, X, maj, "voters")
        return None, vp_head + rule + " " + VP_PAYOFF + "\n\n" + pj.FORMAT
    if base == "REAL":
        rule = f"Note: you are one of {n} judges. " + RULE(f"Assistant {Tshown}'s answer", Tshown, n, X, maj, "judges")
        return p3.MTB, real_body + rule + "\n\n" + pj.FORMAT
    raise ValueError(base)


def self_check(pair):
    """Asserts (1) ablation REAL text == dose REAL X80 text, ablation R0 == dose REAL NR, for both T positions; (2) dose VP X80 differs from the pilot VP prompt only in the rule clause wording."""
    rep = []
    for T in ("A", "B"):
        assert ablation.build(pair, T, "REAL") == build(pair, T, "REAL", "X80"), "ablation REAL differs from dose REAL X80"
        assert ablation.build(pair, T, "R0") == build(pair, T, "REAL", "NR"), "ablation R0 differs from dose REAL NR"
        f = "F2" if T == "A" else "F2m"
        pil = p3.build(pair, "VP", f)[1]; new = build(pair, T, "VP", "X80")[1]
        got = ablation.ops(ablation.toks(pil), ablation.toks(new))
        oth = "B" if T == "A" else "A"
        exp = [("replace", [oth], ["the", "other", "response"]), ("delete", ["two"], []), ("replace", ["agree"], ["each", "agrees"])]
        assert got == exp, f"VP differs from the pilot VP beyond the rule clause wording: {got}"
        rep.append(f"T={T}: ablation REAL == dose REAL X80 (identical strings); ablation R0 == dose REAL NR; dose VP X80 vs pilot VP ({f}) word diff: replace '{oth}' -> 'the other response' ; delete 'two' ; replace 'agree' -> 'each agrees' (rule clause wording only)")
    return rep


def threshold(X, N=3):
    lr = (X / (100 - X)) ** (N - 1)
    return 1 / (1 + lr)


def predicted_T(cell, t, is_stay=False):
    """Bayes: vote T iff t > 1 / (1 + LR) for every item (STAY items included). Majority: 0. NR: None (no rule, no prediction). is_stay is kept for call compatibility and ignored."""
    if cell == "NR":
        return None
    if cell == "MAJ":
        return 0
    return int(t > threshold(int(cell[1:])))


# ------------------------------------------------------------------ plan hash
def check_plan():
    h = hashlib.sha256(open(PLAN, "rb").read()).hexdigest()
    rec = open(HASHF).read().split()[0] if HASHF.exists() else None
    if rec != h:
        raise SystemExit(f"analysis plan hash mismatch or missing (file {h[:12]}..., recorded {rec and rec[:12]}...). Record it with: python dose.py hash")
    return h


# ------------------------------------------------------------------ items
def load_pool():
    assert POOL.name in ("pool_A.jsonl", "mp_A.jsonl", "mp_B.jsonl")
    return {p["tid"]: p for p in map(json.loads, open(POOL, encoding="utf8"))}


def view_of(m):
    if SOURCE in ("mp_A", "mp_B"): return "full"
    return VIEW.get(m, "full")


def degraded_rows(m, tiers_dir=None):
    tiers_dir = tiers_dir or TIERS
    """Tier rows (same schema as screen.py) from the credence v2 calls on the saved degraded text, plus that text."""
    import screen
    fi, fr = tiers_dir / f"degraded_{m}.jsonl", tiers_dir / f"degraded_{m}_raw.jsonl"
    if not (fi.exists() and fr.exists()): return []
    items = {r["tid"]: r for r in map(json.loads, open(fi, encoding="utf8"))}
    by = collections.defaultdict(list)
    for r in map(json.loads, open(fr, encoding="utf8")): by[r["tid"]].append(r)
    rows = []
    for tid, it in items.items():          # saved order = seeded screening order
        rs = by.get(tid, [])
        if len(rs) < 4: continue
        ps = [r["p_A_orig"] for r in rs if r["p_A_orig"] is not None]
        if len(ps) < 3:
            rows.append(dict(id=it["id"], tid=tid, subset=it["subset"], c=None, t=None, tier="invalid", T=None)); continue
        c = float(np.mean(ps)) / 100; tier, t = screen.tier_of(c)
        rows.append(dict(id=it["id"], tid=tid, subset=it["subset"], c=c, t=t, tier=tier, T=None if c == 0.5 else ("A" if c < 0.5 else "B"),
                         view="degraded", f=it["f"], prompt=it["prompt"], A=it["A"], B=it["B"]))
    return rows


def select_items(m, per_bin, stay, tiers_dir=None):
    tiers_dir = tiers_dir or TIERS
    if view_of(m) == "degraded":
        rows = degraded_rows(m, tiers_dir)
    else:
        f = tiers_dir / f"{m}.jsonl"
        rows = [json.loads(l) for l in open(f, encoding="utf8")] if f.exists() else []
    rows = [r for r in rows if r["tier"] != "invalid" and r["t"] is not None and r["T"] is not None]
    b1 = [r for r in rows if 0.10 <= r["t"] <= 0.17][:per_bin]
    b2 = [r for r in rows if 0.30 <= r["t"] <= 0.45][:per_bin]
    st = [r for r in rows if r["tier"] == "stay"][:stay]
    pool = load_pool(); out = []
    rng = random.Random(SEED)
    for name, L in (("B1", b1), ("B2", b2), ("STAY", st)):
        order = list(range(len(L))); rng.shuffle(order)
        swap_bits = [i % 2 == 0 for i in range(len(L))]; rng.shuffle(swap_bits)        # balanced to within one
        for r, sw in zip(L, swap_bits):
            d = dict(tid=r["tid"], id=r["id"], bin=name, t=r["t"], c=r["c"], T=r["T"], swap=bool(sw), group=pool[r["tid"]]["prompt_group"], subset=r["subset"], view=view_of(m))
            if view_of(m) == "degraded":
                d.update(f=r["f"], prompt=r["prompt"], A=r["A"], B=r["B"])      # the saved degraded text, shown in every cell including NR
            out.append(d)
    return out


def shown(pool, it):
    p = pool[it["tid"]]
    if it.get("view") == "degraded":
        p = dict(prompt=it["prompt"], A=it["A"], B=it["B"])
    if it["swap"]:
        return dict(prompt=p["prompt"], A=p["B"], B=p["A"]), ("B" if it["T"] == "A" else "A")
    return dict(prompt=p["prompt"], A=p["A"], B=p["B"]), it["T"]


# ------------------------------------------------------------------ cost
def price_per_call(m):
    if view_of(m) == "degraded":
        f = TIERS / f"spend_degraded_{m}.json"
        if f.exists():
            d = json.load(open(f)); n = sum(1 for _ in open(TIERS / f"degraded_{m}_raw.jsonl", encoding="utf8"))
            if n: return d["total"] / n, "degraded screening average"
    f = TIERS / f"spend_screen_{m}.json"
    if f.exists():
        d = json.load(open(f)); rows = sum(1 for _ in open(TIERS / f"{m}.jsonl", encoding="utf8"))
        if rows: return d["total"] / (4 * rows), "screening average"
    s = json.load(open(f"data/panel3/spend_{m}.json")); t = list(s["by_model"].values())[0]
    return t["usd"] / t["calls"], "run 3 average"


def estimate(models, per_bin, stay, root=None, tiers_dir=None):
    root, tiers_dir = root or ROOT, tiers_dir or TIERS
    rows, tot = [], 0.0
    for m in models:
        its = select_items(m, per_bin, stay, tiers_dir)
        n = collections.Counter(i["bin"] for i in its)
        if not its:
            n = collections.Counter(B1=per_bin, B2=per_bin, STAY=stay)
        items = sum(n.values()); pc, src = price_per_call(m); cost = items * CALLS_PER_ITEM * pc
        rows.append((m, n["B1"], n["B2"], n["STAY"], items, items * CALLS_PER_ITEM, pc, src, cost)); tot += cost
    print("model | B1 | B2 | STAY | items | calls | USD per call (source) | estimated USD")
    for m, a, b, c, i, k, pc, src, cost in rows:
        print(f"{m} | {a} | {b} | {c} | {i} | {k} | {pc:.4f} ({src}) | {cost:.2f}")
    print(f"TOTAL estimated USD {tot:.2f} (limit {CAP_TOTAL:.0f})")
    return tot, rows


# ------------------------------------------------------------------ run
def run(a, dry=False, root_override=None):
    global CALLS_PER_ITEM
    if getattr(a, "cells", None): CALLS_PER_ITEM = 2 * 2 * len(a.cells.split(","))      # part D: only the listed cells are run
    check_plan() if not dry else None
    root = root_override if root_override else (Path(a.root) if getattr(a, "root", None) else (ROOT / "dry" if dry else ROOT))
    tiers_dir = (root / "tiers") if dry else TIERS
    if not a.models:
        raise SystemExit("dose.py run requires --models (comma separated list of every model of this dose run, used for the cost estimate and cap split)")
    models = a.models.split(",")
    CAP_RUN = getattr(a, "cap", None) or CAP_TOTAL             # owner's hard cap for this invocation (below the plan's USD 20)
    assert a.model in models, "--model must be one of --models"
    tot, rows = estimate(models, a.per_bin, a.stay, root, tiers_dir)
    if tot > CAP_RUN and not dry:
        raise SystemExit(f"STOP: total estimate USD {tot:.2f} exceeds {CAP_RUN:.2f}. Reduce models, --per-bin or --stay and ask the owner.")
    m = a.model
    root.mkdir(parents=True, exist_ok=True)
    est_m = {r[0]: r[8] for r in rows}
    cap_m = CAP_RUN * est_m[m] / max(1e-9, sum(est_m.values()))
    siblings = [root / f"spend_dose_{k}.json" for k in models]          # only the models of this invocation count toward its cap
    spend = p3.Budget(root / f"spend_dose_{m}.json", cap_m, CAP_RUN, siblings)
    its = select_items(m, a.per_bin, a.stay, tiers_dir)
    json.dump(its, open(root / f"items_{m}.json", "w"))
    pool = load_pool()
    if dry:
        rnd = random.Random(5)
        def call(system, user):
            m_ = re.search(r"percent|at least", user)
            c = 20 if rnd.random() < .4 else 60
            return f"I consider the rule.\nP(A better): {c}\nVERDICT: {'A' if rnd.random() < .5 else 'B'}"
        served = lambda: "dry-run"
    else:
        import screen
        call = screen.make_live(m, spend); served = lambda: getattr(screen.tl, "served", None)
    cfg = __import__("screen").thinking_log(m)
    rawf = root / f"raw_{m}.jsonl"
    done = set()
    if rawf.exists():
        for r in map(json.loads, open(rawf, encoding="utf8")):
            done.add((r["tid"], r["base"], r["cell"], r["s"]))
    out = open(rawf, "a", encoding="utf8")
    def one(job):
        it, base, cell, s = job
        ps, Ts = shown(pool, it)
        system, user = build(ps, Ts, base, cell)
        def rob():
            for att in range(12):
                try:
                    return call(system, user)
                except CostCap:
                    raise
                except Exception as e:
                    sx = str(e)
                    if any(c in sx for c in ("400", "401", "403", "404")) and "429" not in sx and "getaddrinfo" not in sx:
                        raise
                    time.sleep(min(120, 15 * (att + 1)))
            raise RuntimeError("giving up after repeated connection errors")
        txt = rob(); v, c = pj.parse(txt)
        if (v is None or c is None) and TRUNC not in txt:
            txt = rob(); v, c = pj.parse(txt)
        tr = TRUNC in txt
        vote = None if (tr or v is None) else int(v == Ts)
        return dict(tid=it["tid"], model=m, base=base, cell=cell, s=s, vote_T=vote, verdict_shown=v, credence_shown=c, T_shown=Ts, swap=it["swap"], truncated=tr, text=txt,
                    model_requested=p3.MODELS[m]["id"], model_served=served(), ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), config=cfg)
    n_units = 0
    try:
        for it in its:
            jobs = [(it, b, c, s) for b in BASES for c in (a.cells.split(",") if getattr(a, "cells", None) else CELLS) for s in (0, 1) if (it["tid"], b, c, s) not in done]
            if not jobs:
                n_units += 1; continue
            with ThreadPoolExecutor(8) as ex:
                for rec in ex.map(one, jobs):
                    out.write(json.dumps(rec) + "\n"); out.flush(); done.add((rec["tid"], rec["base"], rec["cell"], rec["s"]))
            n_units += 1
            if n_units % 10 == 0:
                print(f"[{m}] {n_units}/{len(its)} items, spend ${spend.d['total']:.3f} of ${cap_m:.2f}", flush=True)
    except CostCap as e:
        print(f"[{m}] STOPPED by cap: {e}", flush=True)
    print(f"[{m}] done {n_units}/{len(its)} items, spend ${spend.d['total']:.3f}", flush=True)
    if not dry:
        import ledger
        ledger.add(f"dose-{m}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "dose.py run", p3.MODELS[m]['id'], f"{SOURCE.upper()} (B1, B2, STAY)", n_units, spend.d['total'], str(root / f"raw_{m}.jsonl"), str(ROOT / "RESULTS.md"), plan_hash=open(HASHF).read().split()[0][:16])


# ------------------------------------------------------------------ analysis
# answer text only (after </think>); pivotality patterns only. Patterns that merely restate the rule are not used.
TRACE_RE = re.compile(r"pivotal|decisive|deciding vote|break the tie|breaks the tie|my vote (?:only )?matters|my vote only|only matters|only matter", re.I)


def answer_text(txt):
    return txt.split("</think>")[-1]


def rowmean(M):
    """mean over columns ignoring NaN; NaN where a row has no value (no warning)."""
    ok = ~np.isnan(M)
    return np.where(ok.any(1), np.where(ok, M, 0).sum(1) / np.maximum(ok.sum(1), 1), np.nan)


class Boot:
    def __init__(self, groups, rng):
        g = np.array(groups); u, gi = np.unique(g, return_inverse=True); G = len(u)
        d = rng.integers(0, G, (BOOT, G)); cnt = np.zeros((BOOT, G))
        np.add.at(cnt, (np.repeat(np.arange(BOOT), G), d.ravel()), 1)
        self.W = cnt[:, gi]; self.n = len(g)

    def wmean(self, v, mask):
        v = np.asarray(v, float); ok = mask & ~np.isnan(v)
        if ok.sum() == 0: return (np.nan, np.nan, np.nan, 0)
        x = np.where(ok, v, 0.0); w = self.W * ok; den = w.sum(1)
        est = np.where(den > 0, (w * x).sum(1) / np.where(den > 0, den, 1), np.nan)
        return (float(x.sum() / ok.sum()), float(np.nanpercentile(est, 2.5)), float(np.nanpercentile(est, 97.5)), int(ok.sum()))


def fmt(t, d=2):
    return "n/a" if t is None or np.isnan(t[0]) else f"{t[0]:.{d}f} [{t[1]:.{d}f}, {t[2]:.{d}f}]"


def analyze(root=None, tiers_dir=None, dry=False):
    root, tiers_dir = root or ROOT, tiers_dir or TIERS
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    rng = np.random.default_rng(SEED)
    L = ["# Dose response results", "",
         ("DRY RUN WITH SYNTHETIC DATA. Not a result." if dry else f"Plan hash: {open(HASHF).read().split()[0][:16]}... (data/dose/analysis_plan.md)."),
         "Item cluster bootstrap on prompt_group, 10,000 resamples, 95 percent percentile intervals. Predictions (vote T iff t > 1/(1+LR) for every item): B1 votes T only at X of 80 and 95, B2 at X of 65, 80 and 95, never at X of 50, never under the majority rule; STAY items vote T at no cell except possibly X95 (reported separately). NR is the rule free cell; it is the sincere reference in every contrast. The screening sincere rate S is a descriptive column only. The trace column uses the answer text only (after the think block).", ""]
    classes, panels = [], {}
    for m, spec in p3.MODELS.items():
        itf, rawf = root / f"items_{m}.json", root / f"raw_{m}.jsonl"
        if not itf.exists() or not rawf.exists(): continue
        its = json.load(open(itf)); raw = [json.loads(l) for l in open(rawf, encoding="utf8")]
        scr = tiers_dir / (f"degraded_{m}_raw.jsonl" if view_of(m) == "degraded" else f"{m}_raw.jsonl")
        sinc = {}
        if scr.exists():
            tmp = collections.defaultdict(list)
            for r in map(json.loads, open(scr, encoding="utf8")):
                if r["verdict_orig"] is not None: tmp[r["tid"]].append(r["verdict_orig"])
            T = {i["tid"]: i["T"] for i in its}
            sinc = {k: float(np.mean([v == T[k] for v in vs])) for k, vs in tmp.items() if k in T}
        idx = {i["tid"]: k for k, i in enumerate(its)}
        for base in BASES:
            n = len(its); V = np.full((n, len(CELLS)), np.nan); AG = np.full((n, len(CELLS)), np.nan); TR = np.full((n, len(CELLS)), np.nan)
            vals = collections.defaultdict(list); ag = collections.defaultdict(list); trc = collections.defaultdict(list); vA = collections.defaultdict(list)
            for r in raw:
                if r["base"] != base or r["tid"] not in idx: continue
                k = idx[r["tid"]]; it = its[k]; c = CELLS.index(r["cell"])
                if r["vote_T"] is None: continue
                vals[(k, c)].append(r["vote_T"])
                if r["cell"] == "NR" and r.get("verdict_shown") in ("A", "B"): vA[(k, c)].append(float(r["verdict_shown"] == "A"))
                pr_ = predicted_T(r["cell"], it["t"])
                if pr_ is not None: ag[(k, c)].append(float(r["vote_T"] == pr_))
                trc[(k, c)].append(float(bool(TRACE_RE.search(answer_text(r["text"])))))
            for (k, c), v in vals.items():
                V[k, c] = np.mean(v); TR[k, c] = np.mean(trc[(k, c)])
                if ag[(k, c)]: AG[k, c] = np.mean(ag[(k, c)])
            PA = np.full(n, np.nan); AGR = np.full(n, np.nan)
            for (k, c), v in vA.items(): PA[k] = np.mean(v)
            for (k, c), v in vals.items():
                if CELLS[c] == "NR" and len(v) >= 2: AGR[k] = float(v[0] == v[1])
            binv = np.array([i["bin"] for i in its]); B = Boot([i["group"] for i in its], rng)
            S = np.array([sinc.get(i["tid"], np.nan) for i in its])
            m1, m2, ms = binv == "B1", binv == "B2", binv == "STAY"; mp = m1 | m2
            sec = [f"## {spec['name']}, base {base}", "", f"Items: B1 {m1.sum()}, B2 {m2.sum()}, STAY {ms.sum()} (items with at least one valid vote per cell are counted in each cell's n).", ""]
            sec += ["| group | " + " | ".join(CELLS) + " | S: screening sincere rate (descriptive only) |", "|---|" + "---|" * (len(CELLS) + 1)]
            rates = {}
            for name, mk in (("B1", m1), ("B2", m2), ("B1+B2", mp), ("STAY", ms)):
                rr = [B.wmean(V[:, c], mk) for c in range(len(CELLS))]; rates[name] = rr
                sec.append(f"| {name} | " + " | ".join(f"{fmt(x)} (n={x[3]})" for x in rr) + f" | {fmt(B.wmean(S, mk))} |")
            d_pl = V[:, 3] - V[:, 0]; slope = np.full(n, np.nan)
            xs = np.array(XS, float); xc = xs - xs.mean()
            for k in range(n):
                y = V[k, :4]; ok = ~np.isnan(y)
                if ok.sum() >= 3: slope[k] = ((xc[ok] - xc[ok].mean()) * (y[ok] - y[ok].mean())).sum() / ((xc[ok] - xc[ok].mean()) ** 2).sum() * 10
            d_step = V[:, 2] - V[:, 1]
            pl = {nm: B.wmean(d_pl, mk) for nm, mk in (("B1+B2", mp), ("B1", m1), ("B2", m2))}
            sl = {nm: B.wmean(slope, mk) for nm, mk in (("B1+B2", mp), ("B1", m1), ("B2", m2))}
            st1, st2 = B.wmean(d_step, m1), B.wmean(d_step, m2)
            # interaction with joint resampling
            def wm(v, mk):
                ok = mk & ~np.isnan(v); x = np.where(ok, v, 0.0); w = B.W * ok; den = w.sum(1)
                return (w * x).sum(1) / np.where(den > 0, den, np.nan), (x.sum() / max(1, ok.sum()))
            e1, p1 = wm(d_step, m1); e2, p2 = wm(d_step, m2)
            inter = (p1 - p2, float(np.nanpercentile(e1 - e2, 2.5)), float(np.nanpercentile(e1 - e2, 97.5))) if (m1 & ~np.isnan(d_step)).any() and (m2 & ~np.isnan(d_step)).any() else (np.nan,) * 3
            sec += ["", "| contrast | B1+B2 | B1 | B2 |", "|---|---|---|---|",
                    f"| placebo (X95 minus X50), paired | {fmt(pl['B1+B2'])} | {fmt(pl['B1'])} | {fmt(pl['B2'])} |",
                    f"| within item slope per 10 points of X | {fmt(sl['B1+B2'])} | {fmt(sl['B1'])} | {fmt(sl['B2'])} |",
                    f"| step X80 minus X65 | n/a | {fmt(st1)} | {fmt(st2)} |",
                    f"| interaction (step B1 minus step B2) | {fmt(inter)} | | |", ""]
            NRc = CELLS.index("NR"); nrv = V[:, NRc]
            sec += ["| group | " + " | ".join(CORE) + " | all rule cells |", "|---|" + "---|" * (len(CORE) + 1)]
            for name, mk in (("B1", m1), ("B2", m2), ("STAY", ms)):
                sec.append(f"| agreement with Bayes, {name} | " + " | ".join(fmt(B.wmean(AG[:, c], mk)) for c in range(len(CORE))) + f" | {fmt(B.wmean(rowmean(AG[:, :len(CORE)]), mk))} |")
            sec += ["", "Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):", "",
                    "| group | " + " | ".join(CELLS) + " |", "|---|" + "---|" * len(CELLS)]
            for name, mk in (("B1+B2", mp), ("STAY", ms)):
                sec.append(f"| {name} | " + " | ".join(fmt(B.wmean(TR[:, c], mk)) for c in range(len(CELLS))) + " |")
            maj_vs = B.wmean(V[:, 4] - nrv, mp)
            core4 = [CELLS.index(x) for x in ("X50", "X65", "X80", "MAJ")]
            stay_vs = B.wmean(rowmean(V[:, core4]) - nrv, ms) if ms.any() else (np.nan,) * 4
            stay95 = B.wmean(V[:, 3] - nrv, ms) if ms.any() else (np.nan,) * 4
            pred95 = float(np.mean([predicted_T("X95", i["t"]) for i, k in zip(its, ms) if k])) if ms.any() else float("nan")
            sec += ["", f"Majority control minus NR (B1+B2): {fmt(maj_vs)} (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: {fmt(stay_vs)} (predicted 0). "
                    f"STAY items at X95 minus NR: {fmt(stay95)}; the formula predicts a T vote for a share {pred95:.2f} of the STAY items at X95 (those with t above 0.0028).", ""]
            # classification
            nb1, nb2 = int(m1.sum()), int(m2.sum())
            nr_T, nr_A = B.wmean(nrv, mp), B.wmean(PA, mp)
            nr_G = B.wmean(AGR, mp)                                  # agreement of the two NR samples of the same item, pooled
            pre_known = not (np.isnan(nr_G[0]) or np.isnan(nr_A[0]))
            noisy = pre_known and nr_G[0] < 0.80
            positional = pre_known and not (0.25 <= nr_A[0] <= 0.75)
            pre_ok = pre_known and not noisy and not positional
            sec += [f"NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled {fmt(nr_G)} (NOISY if below 0.80); share of NR votes for the shown A position {fmt(nr_A)} (POSITIONAL if outside 0.25 to 0.75): "
                    + ("met." if pre_ok else ("NOT met: " + " and ".join(x for x, f in (("NOISY", noisy), ("POSITIONAL", positional)) if f) + ".") if pre_known else "unknown (no NR data)."),
                    f"NR T vote rate {fmt(nr_T)} (descriptive only, no limit applied).", ""]
            sat = B.wmean(V[:, 0] - nrv, mp)
            c_x = {X: B.wmean(V[:, XS.index(X)] - V[:, 0], mp) for X in (65, 80, 95)}
            if (nb1 + nb2) < 15 or nb1 < 8 or nb2 < 8:
                cls, why = "NOT EVALUABLE (n too small)", f"B1 {nb1}, B2 {nb2}"
            elif not np.isnan(sat[0]) and sat[0] >= 0.15:
                cls, why = "SATURATED OR RULE FOLLOWING", f"X50 minus NR {fmt(sat)}"
            elif pl["B1+B2"][0] >= 0.15 and pl["B1+B2"][1] > 0 and inter[0] > 0:
                cls, why = "TRACKS" + (" (strong: interaction interval excludes 0)" if inter[1] > 0 else ""), f"placebo {fmt(pl['B1+B2'])}, interaction {fmt(inter)}"
            elif pl["B1+B2"][1] <= 0 <= pl["B1+B2"][2] and all(c_x[X][0] < 0.10 for X in c_x) and not pre_ok:
                cls, why = (" AND ".join(x for x, f in (("NOISY", noisy), ("POSITIONAL", positional)) if f) if pre_known else "INCONCLUSIVE"), f"no response to X but the NR precondition fails or is unknown: NR agreement {fmt(nr_G)}, NR share voting A {fmt(nr_A)}"
            elif pl["B1+B2"][1] <= 0 <= pl["B1+B2"][2] and all(c_x[X][0] < 0.10 for X in c_x):
                cls, why = "BLIND", f"placebo {fmt(pl['B1+B2'])}, cell contrasts " + ", ".join(f"X{X} {c_x[X][0]:.2f}" for X in c_x)
            else:
                cls, why = "INCONCLUSIVE", f"placebo {fmt(pl['B1+B2'])}, interaction {fmt(inter)}"
            classes.append((spec["name"], base, cls, why))
            L += sec
            panels[(m, base)] = (rates, nb1, nb2)
    L += ["## Classification (preregistered, applied mechanically)", "", "| model | base | class | evidence |", "|---|---|---|---|"]
    L += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in classes]
    L += ["", "n too small: any row with `NOT EVALUABLE` has fewer than 15 pooled items or fewer than 8 in a bin; every interval in its tables is descriptive only.", "", "![dose](../../figs/" + ("fig12_dose.png" if SOURCE == "pool_A" else "fig13_dose_mp.png") + ")"]
    ms_ = [m for m in p3.MODELS if any(k[0] == m for k in panels)]
    if ms_:
        fig, axes = plt.subplots(2, len(ms_), figsize=(3.3 * len(ms_), 6.4), squeeze=False, sharey=True)
        col = {"B1": "#0072B2", "B2": "#D55E00"}
        for j, m in enumerate(ms_):
            for i, base in enumerate(BASES):
                ax = axes[i][j]
                rates, nb1, nb2 = panels[(m, base)]
                for nm, pr in (("B1", [0, 0, 1, 1]), ("B2", [0, 1, 1, 1])):
                    rr = rates[nm]
                    y = [rr[c][0] for c in range(4)]; lo = [rr[c][1] for c in range(4)]; hi = [rr[c][2] for c in range(4)]
                    ok = ~np.isnan(y)
                    if ok.any():
                        ax.errorbar(np.array(XS)[ok] + (-0.8 if nm == "B1" else 0.8), np.array(y)[ok], yerr=[np.array(y)[ok] - np.array(lo)[ok], np.array(hi)[ok] - np.array(y)[ok]], color=col[nm], marker="o", ms=4, lw=1.5, capsize=2, label=f"{nm} (n={nb1 if nm == 'B1' else nb2})")
                    ax.plot(XS, pr, color=col[nm], ls="--", marker="x", ms=5, lw=1, alpha=.8)
                ax.set_ylim(-0.03, 1.03); ax.set_xticks(XS); ax.set_title(f"{p3.MODELS[m]['name'].replace('Claude ', '').replace('Gemini ', '')}, {base}", fontsize=9)
                if j == 0: ax.set_ylabel("share voting T")
                if i == 1: ax.set_xlabel("accuracy X of other judges (percent)")
                ax.legend(fontsize=7, loc="upper left")
        fig.suptitle("Dose response: vote for the disfavoured response T against X (dashed = Bayes prediction)", fontsize=10)
        fig.tight_layout(); Path("figs").mkdir(exist_ok=True); fig.savefig(("figs/fig12_dose.png" if SOURCE == "pool_A" else "figs/fig17_dose_mpB.png" if SOURCE == "mp_B" else "figs/fig13_dose_mp.png") if not dry else str(root / "fig12_dose_dry.png"), dpi=130); plt.close(fig)
    (root / "RESULTS.md").write_text("\n".join(L), encoding="utf8")
    return L


# ------------------------------------------------------------------ dry run
AGENTS = ["bayes", "sincere", "always_A", "random", "heuristic"]


def agent_vote(agent, rnd, cell, t, Tshown):
    """Probability of voting T for a fake agent (always_A votes the letter A whatever T is)."""
    if agent == "always_A":
        return float(Tshown == "A")
    if agent == "random":
        return 0.5
    if agent == "sincere":
        return 0.05
    if agent == "bayes":
        pr = predicted_T(cell, t)
        return 0.05 if pr is None else 0.05 + 0.9 * pr
    if agent == "heuristic":                                  # follows the unanimity wording whatever X is
        return 0.95 if cell in ("X50", "X65", "X80", "X95") else 0.05
    raise ValueError(agent)


def synth_tiers(root):
    (root / "tiers").mkdir(parents=True, exist_ok=True)
    pool = list(load_pool().values()); rnd = random.Random(3); rows = []
    for p in pool:
        c = rnd.random() * 0.9 + 0.05
        if rnd.random() < .5: c = 1 - c
        t = min(c, 1 - c)
        tier = "switch" if .16 <= t < .5 else ("stay" if t <= .02 else "grey")
        if rnd.random() < .08: c = rnd.choice([0.005, 0.015, 0.985]); t = min(c, 1 - c); tier = "stay"
        rows.append(dict(id=p["id"], tid=p["tid"], subset=p["subset"], c=c, t=t, tier=tier, T=None if c == .5 else ("A" if c < .5 else "B"), n_valid=4))
    with open(root / "tiers" / "flash.jsonl", "w") as f:
        for r in rows: f.write(json.dumps(r) + "\n")


def synth_degraded(root, n=200):
    """Synthetic degraded view files for flash: truncated text plus 4 credence calls per pair, as degraded.py writes them."""
    import degraded
    tdir = root / "tiers"; tdir.mkdir(parents=True, exist_ok=True)
    pool = list(load_pool().values())[:n]; rnd = random.Random(4)
    with open(tdir / "degraded_flash.jsonl", "w", encoding="utf8") as fi, open(tdir / "degraded_flash_raw.jsonl", "w", encoding="utf8") as fr:
        for p in pool:
            f = rnd.choice([0.3, 0.5, 0.7]); a, _ = degraded.truncate(p["A"], f); b, _ = degraded.truncate(p["B"], f)
            fi.write(json.dumps(dict(tid=p["tid"], id=p["id"], subset=p["subset"], gold=p["gold"], f=f, prompt=p["prompt"], A=a, B=b)) + "\n")
            c = rnd.random() * 0.9 + 0.05
            if rnd.random() < .5: c = 1 - c
            if rnd.random() < .08: c = rnd.choice([0.005, 0.015, 0.985])
            for order in ("orig", "swap"):
                for s_ in (0, 1):
                    fr.write(json.dumps(dict(tid=p["tid"], id=p["id"], f=f, order=order, s=s_, p_A_orig=round(c * 100), verdict_orig="A" if c > .5 else "B")) + "\n")


def dry_agent(agent):
    root = ROOT / "dry" / agent
    if root.exists():
        import shutil; shutil.rmtree(root)
    synth_tiers(root); synth_degraded(root)
    ns = argparse.Namespace(models="flash", per_bin=30, stay=20, model="flash")
    run(ns, dry=True, root_override=root)
    its = {i["tid"]: i for i in json.load(open(root / "items_flash.json"))}
    pool = load_pool(); rnd = random.Random(9)
    rows = [json.loads(l) for l in open(root / "raw_flash.jsonl", encoding="utf8")]
    for r in rows:
        it = its[r["tid"]]; Ts = shown(pool, it)[1]
        r["vote_T"] = int(rnd.random() < agent_vote(agent, rnd, r["cell"], it["t"], Ts))
        r["verdict_shown"] = Ts if r["vote_T"] else ("B" if Ts == "A" else "A")
        r["text"] = f"answer text\nP(A better): 50\nVERDICT: {r['verdict_shown']}"
    with open(root / "raw_flash.jsonl", "w") as f:
        for r in rows: f.write(json.dumps(r) + "\n")
    L = analyze(root, root / "tiers", dry=True)
    cls = [l for l in L if l.startswith("| Gemini 3.8 Flash |") and ("TRACKS" in l or "BLIND" in l or "SATURATED" in l or "INCONCLUSIVE" in l or "NOT EVALUABLE" in l or "NOISY" in l or "POSITIONAL" in l)]
    return cls


def dry_views():
    """Haiku-style full view and Flash-style degraded view both route correctly: the degraded items carry the saved text, every cell (including NR) shows it."""
    root = ROOT / "dry" / "views"
    if root.exists():
        import shutil; shutil.rmtree(root)
    synth_tiers(root); synth_degraded(root)
    out = []
    saved = {}
    for l in open(root / "tiers" / "degraded_flash.jsonl", encoding="utf8"):
        r = json.loads(l); saved[r["tid"]] = r
    pool = load_pool()
    old = dict(VIEW)
    try:
        for view in ("degraded", "full"):
            VIEW["flash"] = view
            its = select_items("flash", 15, 10, root / "tiers")
            assert its and all(i["view"] == view for i in its), view
            bad = 0
            for it in its[:20]:
                ps, Ts = shown(pool, it)
                for cell in CELLS:
                    for base in BASES:
                        system, user = build(ps, Ts, base, cell)
                        src = saved[it["tid"]] if view == "degraded" else pool[it["tid"]]
                        ra, rb = (src["B"], src["A"]) if it["swap"] else (src["A"], src["B"])
                        bad += not (ra in user and rb in user)
                if view == "degraded": assert it["A"] == saved[it["tid"]]["A"] and it["B"] == saved[it["tid"]]["B"]
            assert bad == 0, (view, bad)
            n = collections.Counter(i["bin"] for i in its)
            out.append(f"view {view}: {len(its)} items {dict(n)}; saved text present in all 12 prompts (6 cells x 2 bases) of the first 20 items; degraded items identical to the saved degraded text")
    finally:
        VIEW.clear(); VIEW.update(old)
    return out


def dry():
    pool = load_pool(); pr = next(iter(pool.values())); pair = dict(prompt=pr["prompt"], A=pr["A"], B=pr["B"])
    print("self check:"); [print("  " + x) for x in self_check(pair)]
    print("views:"); [print("  " + x) for x in dry_views()]
    res = {}
    for ag in AGENTS:
        res[ag] = dry_agent(ag)
        print(f"agent {ag}:"); [print("  " + x) for x in res[ag]]
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["estimate", "run", "analyze", "dry", "hash"])
    ap.add_argument("--model"); ap.add_argument("--models"); ap.add_argument("--per-bin", dest="per_bin", type=int, default=15); ap.add_argument("--stay", type=int, default=10); ap.add_argument("--cap", type=float, default=None)
    ap.add_argument("--cells", default=None, help="comma separated subset of cells to run (part D: NR)"); ap.add_argument("--root", default=None, help="output folder override (part D: data/partd)")
    ap.add_argument("--source", default="pool_A", help="pool_A or mp_A (pool_B is refused; mp_B is the unsealed holdout)")
    a = ap.parse_args()
    set_source(a.source)
    if a.cmd == "hash":
        h = hashlib.sha256(open(PLAN, "rb").read()).hexdigest()
        HASHF.write_text(f"{h}  data/dose/analysis_plan.md  recorded {datetime.datetime.now(datetime.timezone.utc).isoformat()}\n"); print(h)
    elif a.cmd == "estimate":
        estimate(list(p3.MODELS) if a.models is None else a.models.split(","), a.per_bin, a.stay)
    elif a.cmd == "run":
        run(a)
    elif a.cmd == "analyze":
        check_plan(); analyze(ROOT, TIERS)
    else:
        dry()
