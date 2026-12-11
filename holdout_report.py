"""MP_B holdout report (plan reports/plans/HOLDOUT_MPB.md; verdict rules fixed there before any call). No API calls. Usage: python -W ignore holdout_report.py"""
import re, json, sys
from pathlib import Path
import numpy as np
import dose, panel3 as p3, fit_update as fu
NUM = r"(-?\d+\.\d+) \[(-?\d+\.\d+), (-?\d+\.\d+)\]"
MODELS = [("sonnet", "Claude Sonnet 5.5"), ("flash", "Gemini 3.8 Flash"), ("gpt62sol", "GPT-6.2 Sol")]


def parse(path):
    txt = Path(path).read_text(encoding="utf8"); out = {}
    for sec in re.split(r"(?m)^## ", txt)[1:]:
        h = sec.split("\n", 1)[0]
        m = re.match(r"(.+), base (VP|REAL)", h)
        if m:
            pl = re.search(r"\| placebo \(X95 minus X50\), paired \| " + NUM, sec); it = re.search(r"\| interaction \(step B1 minus step B2\) \| " + NUM, sec)
            nb = re.search(r"Items: B1 (\d+), B2 (\d+), STAY (\d+)", sec); nr = re.search(r"pooled " + NUM + r" \(NOISY", sec)
            nra = re.search(r"voting A|share of NR votes for the shown A position " + NUM, sec)
            out[(m.group(1), m.group(2))] = dict(placebo=tuple(map(float, pl.groups())) if pl else None, inter=tuple(map(float, it.groups())) if it else None, items=nb.groups() if nb else None, nr=tuple(map(float, nr.groups())) if nr else None)
    cls = {}
    for a, b, c, d in re.findall(r"(?m)^\| ([^|]+) \| (VP|REAL) \| ([^|]+) \| ([^|]+) \|$", txt.split("## Classification")[1]): cls[(a.strip(), b)] = c.strip()
    return out, cls


def f3(x): return "n/a" if x is None else f"{x[0]:+.2f} [{x[1]:+.2f}, {x[2]:+.2f}]"


def fit(src, m, d, base):
    D = fu.load(src, m, d, base); a = fu.analyse(D); a["T"] = int(D["y"].sum()); a["N"] = int(len(D["y"])); return a


def fw(a):
    if a is None or a.get("not_identified") or "w" not in a: return "not identified"
    return f"{a['w']:.2f} [{a['w_ci'][0]:.2f}, {a['w_ci'][1]:.2f}]"


def fb(a):
    if a is None or a.get("not_identified") or "beta" not in a: return "n/a"
    return f"{a['beta']:.2f} [{a['beta_ci'][0]:.2f}, {a['beta_ci'][1]:.2f}]"


# analyse MP_B with the dose code (writes data/dose/mpB/RESULTS.md and figs/fig17_dose_mpB.png)
dose.set_source("mp_B"); dose.check_plan(); dose.analyze(Path("data/dose/mpB"), Path("data/tiers/mpB"))
PA, CA = parse("data/dose/mp/RESULTS.md"); PB, CB = parse("data/dose/mpB/RESULTS.md")
L = ["# MP_B sealed holdout: replication of the MP_A dose findings", "", "Plan and verdict rules: reports/plans/HOLDOUT_MPB.md (hash in reports/HASH_LOG.md, fixed before MP_B was opened). MP_B unsealed on the owner's instruction (data/frozen/HASH_MP.txt). Same code, prompts, settings, bins (B1 0.10 to 0.17, B2 0.30 to 0.45), 15 items per bin, 2 samples, as the MP_A dose runs. Code: holdout_report.py, dose.py, fit_update.py. Raw: data/dose/mpB/raw_*.jsonl, screening data/tiers/mpB/.", ""]
verd = []; rows = []; fitrows = []
for m, nm in MODELS:
    for base in ("VP", "REAL"):
        key = next((k for k in PB if k[1] == base and nm.split()[0] in k[0] and (m != "gpt62sol" or "Sol" in k[0])), None)
        ka = next((k for k in PA if k[1] == base and nm.split()[0] in k[0] and (m != "gpt62sol" or "Sol" in k[0])), None)
        if key is None: rows.append(f"| {nm} | {base} | not run | | | | |"); continue
        b, a = PB[key], PA[ka]; cb, ca = CB[key], CA[ka]
        try: fb_, fa_ = fit("MP_B", m, "data/dose/mpB", base), fit("MP_A", m, "data/dose/mp", base)
        except Exception as e: fb_ = fa_ = None; print("fit failed", m, base, e)
        rows.append(f"| {nm} | {base} | MP_A {ca} / MP_B {cb} | MP_A {f3(a['placebo'])} / MP_B {f3(b['placebo'])} | MP_A {f3(a['inter'])} / MP_B {f3(b['inter'])} | items MP_A B1 {a['items'][0]}, B2 {a['items'][1]}, STAY {a['items'][2]} / MP_B B1 {b['items'][0]}, B2 {b['items'][1]}, STAY {b['items'][2]} |")
        if fb_ and fa_:
            fitrows.append(f"| {nm} | {base} | MP_A {fa_['T']} of {fa_['N']} ({fa_.get('items','')} items) / MP_B {fb_['T']} of {fb_['N']} ({fb_.get('items','')} items) | MP_A {fw(fa_)} / MP_B {fw(fb_)} | MP_A {fb(fa_)} / MP_B {fb(fb_)} | MP_A w=0 p {fa_.get('p0', float('nan')):.3g}, w=1 p {fa_.get('p1', float('nan')):.3g} / MP_B w=0 p {fb_.get('p0', float('nan')):.3g}, w=1 p {fb_.get('p1', float('nan')):.3g} |")
        # verdict (rules of the plan)
        strip = lambda c: re.sub(r" \(strong.*\)", "", c)
        r1 = strip(ca) == strip(cb) and "NOT EVALUABLE" not in cb
        excl = lambda x: x[1] > 0 or x[2] < 0
        r2 = (np.sign(a["placebo"][0]) == np.sign(b["placebo"][0]) or a["placebo"][0] == b["placebo"][0] == 0) and (excl(a["placebo"]) == excl(b["placebo"]))
        r3 = (a["inter"] is not None and b["inter"] is not None and np.sign(a["inter"][0]) == np.sign(b["inter"][0]) and b["inter"][1] <= a["inter"][0] <= b["inter"][2] and a["inter"][1] <= b["inter"][0] <= a["inter"][2]) or (a["inter"] == b["inter"])
        r4 = None
        if fb_ and fa_ and "w" in fa_ and "w" in fb_ and not fa_.get("not_identified") and not fb_.get("not_identified"):
            ov = fb_["w_ci"][0] <= fa_["w_ci"][1] and fa_["w_ci"][0] <= fb_["w_ci"][1]
            r4 = ov and ((fa_["p0"] < 0.05) == (fb_["p0"] < 0.05)) and ((fa_["p1"] < 0.05) == (fb_["p1"] < 0.05))
        verdict = "REPLICATES" if (r1 and r2 and r4) else "PARTLY" if (r1 and (r2 or r4)) else "DOES NOT REPLICATE"
        if "NOT EVALUABLE" in cb: verdict = "NOT EVALUABLE on MP_B"
        verd.append(f"| {nm} | {base} | {ca} -> {cb} | {'yes' if r1 else 'no'} | {'yes' if r2 else 'no'} | {'yes' if r3 else 'no'} | {'n/a' if r4 is None else ('yes' if r4 else 'no')} | **{verdict}** |")
L += ["## Class, placebo contrast and interaction", "", "Placebo = X95 minus X50 paired over B1+B2 items; interaction = (X80 minus X65 step in B1) minus (same in B2); 95% item cluster bootstrap CIs.", "", "| model | base | class | placebo contrast (B1+B2) | B1 minus B2 interaction | items |", "|---|---|---|---|---|---|"] + rows
L += ["", "## Partial updating fit (P(vote T) = sigmoid(beta (logit t + w log LR)); w = 0 blind, w = 1 Bayes)", "", "| model | base | T votes of valid votes | w [95% CI] | beta [95% CI] | tests |", "|---|---|---|---|---|---|"] + fitrows
L += ["", "## Replication verdict per finding (rules in the plan: checks 1 class, 2 placebo, 4 w; check 3 interaction reported separately)", "", "| model | base | class (MP_A -> MP_B) | 1 class | 2 placebo | 3 interaction | 4 w | verdict |", "|---|---|---|---|---|---|---|---|"] + verd
Path("reports/HOLDOUT_MPB.md").write_text("\n".join(L) + "\n", encoding="utf8"); print("\n".join(L))
