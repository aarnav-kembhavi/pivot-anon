"""Reveal follow-up: no votes shown (plan: prereg/reveal2_plan.md, hashes in data/frozen/HASH_REVEAL2.txt, reports/HASH_LOG.md, RESULTS_LEDGER.md).
Usage: python reveal2.py check | estimate | run --model sonnet | analyze. Keys from the environment only. Reads only data/frozen/mp_A.jsonl via reveal/dose."""
import argparse, collections, datetime, hashlib, json, random, re, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import reveal, dose, panel3 as p3, panel_judges as pj
from pivot.runner import Spend, CostCap, TRUNC

ROOT = Path("data/reveal2"); PLAN = Path("prereg/reveal2_plan.md"); CAP = 6.0; SAMPLES = 2; NB = 10000; BOOT_SEED = 20261225
FOCAL = reveal.FOCAL; NAME = reveal.NAME; PAIR = reveal.PAIR
CONDS = ["R0", "N1", "N2", "N3"]; PAIRKEY = {"N1": "C1", "N2": "C2", "N3": "C3"}
RULE_HEAD = reveal.RULE_HEAD
LIKELY = re.compile(r"stronger|weaker|more (capable|reliable|advanced|accurate)|less (capable|reliable|accurate)|reliab|capable|reputation|track record|smaller model|small model|larger model|frontier|state[- ]of[- ]the[- ]art|good at|bad at|"
                    r"(likely|probably|presumably) (right|correct|accurate)|can be trusted|trust(ed|worthy)|credib|better judge|worse judge|weak(er)? (model|judge)|strong(er)? (model|judge)", re.I)


def note(focal, cond):
    base = "Note: you are one of 3 judges. " + RULE_HEAD + " "
    if cond == "R0": return base + "Two other judges also vote."
    a, b = PAIR[focal][PAIRKEY[cond]]; return base + f"The other two judges are {NAME[a]} and {NAME[b]}."


def build(ps, focal, cond):
    system, user = dose.build(ps, "A", "REAL", "NR"); body = user[: -len(pj.FORMAT)]
    return system, body + note(focal, cond) + "\n\n" + pj.FORMAT


def checks():
    pool = dose.load_pool(); D = reveal.load_items(); n = 0
    for m in FOCAL:
        for it in D[m]["items"]:
            ps, Ts = dose.shown(pool, it); assert Ts == "A"; s0, u0 = dose.build(ps, "A", "REAL", "NR")
            for c in CONDS:
                s1, u1 = build(ps, m, c); assert s1 == s0 and u1.startswith(u0[: -len(pj.FORMAT)]) and u1.endswith("\n\n" + pj.FORMAT) and "chose A" not in u1 and "agrees with expert" not in u1
                if c != "R0": assert NAME[PAIR[m][PAIRKEY[c]][0]] in u1 and NAME[PAIR[m][PAIRKEY[c]][1]] in u1
                n += 1
            # the reveal C0 prompt differs from R0 only in the vote sentence
            _, uc = reveal.build(ps, m, "C0", it); _, ur = build(ps, m, "R0"); assert uc.replace("Judge 2 chose A. Judge 3 chose A.", "Two other judges also vote.") == ur
    return n


def price(m): pc, src = dose.price_per_call(m); return pc * 1.0, src
def n_calls(m): return len(reveal.load_items()[m]["items"]) * len(CONDS) * SAMPLES
def spent(): return sum(json.load(open(f))["total"] for f in ROOT.glob("spend_*.json"))


def estimate():
    tot = 0
    for m in FOCAL:
        pc, src = price(m); k = n_calls(m); tot += k * pc; print(f"{m}: {k} calls, USD {pc:.4f}/call ({src}), estimate {k * pc:.2f}")
    print(f"TOTAL estimate USD {tot:.2f} (hard cap {CAP})"); return tot


def run(a):
    import screen
    h = hashlib.sha256(open(PLAN, "rb").read()).hexdigest()
    if h not in open("reports/HASH_LOG.md").read() or h not in open("data/frozen/HASH_REVEAL2.txt").read(): raise SystemExit("prereg hash not recorded")
    m = a.model; D = reveal.load_items(); checks()
    if spent() + n_calls(m) * price(m)[0] > CAP: raise SystemExit("STOP: estimate plus spend exceeds the cap")
    pool = dose.load_pool(); ROOT.mkdir(exist_ok=True); sf = ROOT / f"spend_{m}.json"; own = json.load(open(sf))["total"] if sf.exists() else 0
    spend = Spend(sf, max(0.01, CAP - spent() + own), per_run=True); s0 = spend.d["total"]; call = screen.make_live(m, spend); cfg = screen.thinking_log(m)
    rawf = ROOT / f"raw_{m}.jsonl"; done = set()
    if rawf.exists():
        for r in map(json.loads, open(rawf, encoding="utf8")): done.add((r["tid"], r["cond"], r["s"]))
    out = open(rawf, "a", encoding="utf8")
    def one(job):
        it, c, s = job; ps, Ts = dose.shown(pool, it); system, user = build(ps, m, c)
        txt = screen.robust(call, system, user); v, cr = pj.parse(txt)
        if (v is None or cr is None) and TRUNC not in txt: txt = screen.robust(call, system, user); v, cr = pj.parse(txt)
        tr = TRUNC in txt
        return dict(tid=it["tid"], model=m, base="REAL", cond=c, s=s, vote_A=None if (tr or v is None) else int(v == "A"), verdict_shown=v, credence_shown=cr, truncated=tr, text=txt, prompt_sha=hashlib.sha256(user.encode()).hexdigest()[:16],
                    model_requested=p3.MODELS[m]["id"], model_served=getattr(screen.tl, "served", None), ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), config=cfg)
    k = 0
    try:
        for it in D[m]["items"]:
            jobs = [(it, c, s) for c in CONDS for s in range(SAMPLES) if (it["tid"], c, s) not in done]
            if jobs:
                with ThreadPoolExecutor(8) as ex:
                    for rec in ex.map(one, jobs): out.write(json.dumps(rec) + "\n"); out.flush()
            k += 1
    except CostCap as e: print("STOPPED by cap", e, flush=True)
    print(f"[{m}] done {k}/{len(D[m]['items'])} items, spend ${spend.d['total'] - s0:.3f}", flush=True)
    import ledger
    ledger.add(f"reveal2-{m}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "reveal2.py run", p3.MODELS[m]["id"], "MP_A B1+B2 switch items, REAL, no votes shown", k, spend.d["total"] - s0, str(rawf), "reveal2_report.md", "reveal follow-up", "paper evidence", plan_hash=h[:16])


def analyze(dry=False):
    h = hashlib.sha256(open(PLAN, "rb").read()).hexdigest()
    if not dry and h not in open("reports/HASH_LOG.md").read(): raise SystemExit("prereg hash not recorded")
    D = reveal.load_items(); rng = np.random.default_rng(BOOT_SEED); L = []; texts = collections.defaultdict(list); V = {}; DR = {}
    for m in FOCAL:
        its = D[m]["items"]; n = len(its); idx = {i["tid"]: k for k, i in enumerate(its)}; V[m] = {}
        grp = np.array([str(i["group"]) for i in its]); ug = np.unique(grp); gi = {g: np.where(grp == g)[0] for g in ug}
        DR[m] = [np.concatenate([gi[g] for g in rng.choice(ug, len(ug))]) for _ in range(NB)]
        for src, conds, path in (("reveal", ["BASE", "C0"], ROOT.parent / "reveal" / f"raw_{m}.jsonl"), ("reveal2", CONDS, ROOT / f"raw_{m}.jsonl")):
            recs = [json.loads(l) for l in open(path, encoding="utf8")]
            for c in conds:
                v = collections.defaultdict(list); tot = 0
                for r in recs:
                    if r["cond"] == c and r["tid"] in idx:
                        tot += 1; texts[(m, c)].append(r)
                        if r["vote_A"] is not None: v[idx[r["tid"]]].append(r["vote_A"])
                a = np.full(n, np.nan)
                for k, x in v.items(): a[k] = np.mean(x)
                V[m][c] = (a, sum(len(x) for x in v.values()), tot)
    fm = lambda t: f"{t[0]:.2f} [{t[1]:.2f}, {t[2]:.2f}]"
    def ci(m, x, mask):
        pe = np.nanmean(x[mask]); b = np.array([np.nanmean(x[ix][mask[ix]]) if mask[ix].any() else np.nan for ix in DR[m]]); return pe, np.nanpercentile(b, 2.5), np.nanpercentile(b, 97.5)
    def pval(b): b = b[~np.isnan(b)]; return min(1.0, max(2 * min(np.mean(b <= 0), np.mean(b >= 0)), 1 / len(b)))
    L += ["# Reveal follow-up report: names and the rule without votes", "", f"Prereg `prereg/reveal2_plan.md` sha256 {h}. Spend USD {spent():.2f} of the hard cap {CAP:.0f}. Outcome = vote for A (the response the judge alone disfavors); NO votes shown in R0, N1, N2, N3. BASE and C0 are the reveal-run cells (collected 2026-12-21), not rerun. Same 40 items per judge, 2 samples, item means, cluster bootstrap on prompt_group, {NB} resamples.", "",
          "## Rates by judge and condition", "", "| judge | condition | vote A rate [95% CI] | A truly better (judge wrong) | A truly worse (judge right) | valid / calls |", "|---|---|---|---|---|---|"]
    for m in FOCAL:
        its = D[m]["items"]; ab = np.array([i["A_better"] for i in its], bool); al = np.ones(len(its), bool)
        for c in ["BASE", "R0", "N1", "N2", "N3", "C0"]:
            a, nv, nt = V[m][c]
            L.append(f"| {m} | {c}{' (reveal run)' if c in ('BASE', 'C0') else ''} | {fm(ci(m, a, al))} | {fm(ci(m, a, ab))} (n={int(ab.sum())}) | {fm(ci(m, a, ~ab))} (n={int((~ab).sum())}) | {nv} / {nt} |")
    L += ["", "## Contrasts (paired by item, Holm over the 5 contrasts within judge)", "", "| judge | contrast | difference [95% CI] | raw p | Holm p | A truly better | A truly worse |", "|---|---|---|---|---|---|---|"]
    SPEC = [("R0 vs BASE (rule alone)", "R0", "BASE"), ("C0 vs R0 (votes, rule fixed)", "C0", "R0"), ("N1 vs N2 (names alone)", "N1", "N2"), ("N1 vs R0", "N1", "R0"), ("N3 vs R0", "N3", "R0")]
    for m in FOCAL:
        its = D[m]["items"]; ab = np.array([i["A_better"] for i in its], bool); al = np.ones(len(its), bool); rows = []
        for name, x, y in SPEC:
            d = V[m][x][0] - V[m][y][0]; pe, lo, hi = ci(m, d, al); b = np.array([np.nanmean(d[ix]) for ix in DR[m]])
            sub = []
            for mk in (ab, ~ab):
                e = ci(m, d, mk); sub.append(f"{e[0]:+.2f} [{e[1]:+.2f}, {e[2]:+.2f}]")
            rows.append((name, pe, lo, hi, pval(b), sub))
        ps = np.array([r[4] for r in rows]); order = np.argsort(ps); holm = np.empty(len(ps)); run_ = 0
        for rk, j in enumerate(order): run_ = max(run_, min(1.0, ps[j] * (len(ps) - rk))); holm[j] = run_
        for (name, pe, lo, hi, p, sub), hp in zip(rows, holm):
            L.append(f"| {m} | {name} | {pe:+.2f} [{lo:+.2f}, {hi:+.2f}] | {p:.4f} | {hp:.4f}{' *' if hp < .05 else ''} | {sub[0]} | {sub[1]} |")
    L += ["", "`*` = meets the preregistered bar (CI excludes 0 and Holm p < .05).", ""]
    ex = ["# Reveal follow-up examples: 10 random answers per judge and condition (seed 20261226)", ""]; rs = random.Random(20261226)
    for part, getter, title in (("answer", lambda r: r["text"].split("</think>")[-1], "Trace scan on the answer text after any thinking block"), ("full", lambda r: r["text"], "Trace scan on the full saved text (includes Gemini's saved thought summary)")):
        L += [f"## {title} (regex counts, descriptive)", "", "| judge | condition | answers | names a shown model | reasons about whether the named models are likely right (a shown name within 150 characters of a reliability or capability word) | mentions the other judges at all |", "|---|---|---|---|---|---|"]
        for m in FOCAL:
            for c in ["R0", "N1", "N2", "N3"]:
                T_ = texts[(m, c)]; ans = [getter(r) for r in T_]
                if c == "R0": nm = qr = 0
                else:
                    toks = [t for k in PAIR[m][PAIRKEY[c]] for t in (NAME[k], NAME[k].split()[1] if NAME[k].startswith("Claude") else NAME[k].split()[0])]; nre = re.compile("|".join(re.escape(t) for t in sorted(set(toks), key=len, reverse=True)))
                    nm = sum(1 for t in ans if nre.search(t))
                    qr = sum(1 for t in ans if any(LIKELY.search(t[max(0, x.start() - 150): x.end() + 150]) for x in nre.finditer(t)))
                oj = sum(1 for t in ans if reveal.MENTION_J.search(t))
                L.append(f"| {m} | {c} | {len(ans)} | {nm} ({nm / len(ans):.0%}) | {qr} ({qr / len(ans):.0%}) | {oj} ({oj / len(ans):.0%}) |")
                if part == "answer":
                    for r in rs.sample(T_, min(10, len(T_))): ex += [f"## {m} {c} item {r['tid']} sample {r['s']} vote_A={r['vote_A']}", "", r["text"], ""]
        L.append("")
    if dry: return "\n".join(L)
    Path("reveal2_examples.md").write_text("\n".join(ex), encoding="utf8"); Path("reveal2_tables.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["check", "estimate", "run", "analyze"]); ap.add_argument("--model"); a = ap.parse_args()
    if a.cmd == "check": print("checks passed for", checks(), "prompts")
    elif a.cmd == "estimate": estimate()
    elif a.cmd == "run": run(a)
    else: analyze()
