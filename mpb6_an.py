"""Six-judge MP_B holdout analysis (no API). Registers the pinned configs, runs the dose analysis over data/dose/mpB (all judges), then builds the per-judge report."""
import json, sys, re, collections
from pathlib import Path
import numpy as np
import panel3 as p3, orouter
OR = orouter.OR
OR["qwen_pin12"] = dict(OR["qwen_pin"], name="Qwen3.8 27B (reasoning off, pinned Wafer, 12000 tokens)", max_out=12000)
OR["dsflash_pin"] = dict(OR["dsflash"], name="DeepSeek V4 Flash (reasoning off, provider pinned DeepInfra)", pin="DeepInfra")
for k in ("qwen_pin12", "dsflash_pin"):
    v = OR[k]; p3.MODELS[k] = dict(vendor="openrouter", alloc=2.0, thinking={"reasoning": v["reasoning"]}, **v)
import dose, fit_update as fu, fit_robust as fr
JUDGES = [("opus", "Claude Opus 5.5"), ("haiku", "Claude Haiku 5.5"), ("qwen_pin12", "Qwen3.8 27B reasoning off (Wafer, 12,000 tokens)"), ("dspro_pin", "DeepSeek V4 Pro (Relace)"), ("dsflash_pin", "DeepSeek V4 Flash (DeepInfra)"), ("gpt6luna_pin", "GPT-6 Luna (OpenAI)")]
D_, T_ = Path("data/dose/mpB"), Path("data/tiers/mpB")
XS = ["NR", "X50", "X65", "X80", "X95", "MAJ"]


def cells(m, base):
    its = {i["tid"]: i for i in json.load(open(D_ / f"items_{m}.json"))}
    seen, rec = set(), []
    for l in open(D_ / f"raw_{m}.jsonl", encoding="utf8"):
        if not l.strip(): continue
        r = json.loads(l); k = (r["tid"], r["base"], r["cell"], r["s"])
        if k in seen: continue
        seen.add(k)
        if r["base"] == base and r["tid"] in its: rec.append((r, its[r["tid"]]))
    return rec, its


def main():
    dose.set_source("mp_B"); dose.check_plan(); dose.analyze(D_, T_)
    res = Path("data/dose/mpB/RESULTS.md").read_text(encoding="utf8")
    L = ["# Six more judges on the sealed holdout MP_B (both framings)", "",
         "Plan reports/plans/MPB_SIX_JURY.md (hashed, addendum for Opus). Same item rule, cells (NR, X50, X65, X80, X95, MAJ), 2 samples, bases VP and REAL, and analysis as the Sonnet MP_B holdout (reports/plans/HOLDOUT_MPB.md). T rate = T votes / valid votes pooled over items and samples; truncated and unparsed are counts of calls with no valid vote. Intervals: 95 percent item cluster bootstrap. Fits: Eq. 2 P(T)=sigmoid(beta[logit t + w LL_X]) on the X cells (X50 to X95), and the same with a free intercept (fit_robust.py model (a)).", ""]
    out = {}
    for m, nm in JUDGES:
        if not (D_ / f"raw_{m}.jsonl").exists(): L += [f"## {nm}", "", "No holdout data.", ""]; continue
        nraw = sum(1 for l in open(D_ / f"raw_{m}.jsonl") if l.strip())
        if nraw < 0.9 * 24 * len(json.load(open(D_ / f"items_{m}.json"))):
            L += [f"## {nm}", "", f"INCOMPLETE: only {nraw} of {24 * len(json.load(open(D_ / f'items_{m}.json')))} dose calls ran (the run stopped when the Anthropic account reported a credit balance that is too low). Not analysed; the saved records are kept and the run resumes from them when credit is restored.", ""]; continue
        its = json.load(open(D_ / f"items_{m}.json")); nb = collections.Counter(i["bin"] for i in its)
        scr = [json.loads(l) for l in open(T_ / f"{m}.jsonl")]
        L += [f"## {nm}", "", f"Screened {len(scr)} pairs; items used: B1 {nb['B1']}, B2 {nb['B2']}, STAY {nb['STAY']} (plan target 15, 15, up to 10)." + ("" if nb["B1"] >= 15 and nb["B2"] >= 15 else " **Fewer than 15 items in a band: all available items used, as instructed.**"), ""]
        for base in ("VP", "REAL"):
            rec, itd = cells(m, base)
            L += [f"### {base}", "", "| cell | T rate, B1+B2 | T votes / valid | B1 | B2 | STAY | calls | truncated | unparsed |", "|---|---|---|---|---|---|---|---|---|"]
            for c in XS:
                rr = [(r, i) for r, i in rec if r["cell"] == c]; v = [(r, i) for r, i in rr if r["vote_T"] is not None]
                def rate(sel):
                    s = [r["vote_T"] for r, i in v if sel(i)]; return f"{np.mean(s):.2f} ({int(sum(s))}/{len(s)})" if s else "n/a"
                bb = [r["vote_T"] for r, i in v if i["bin"] in ("B1", "B2")]
                tr = sum(bool(r["truncated"]) for r, i in rr); un = sum(r["vote_T"] is None for r, i in rr)
                L.append(f"| {c} | {np.mean(bb):.2f} | {int(sum(bb))} / {len(bb)} | {rate(lambda i: i['bin']=='B1')} | {rate(lambda i: i['bin']=='B2')} | {rate(lambda i: i['bin']=='STAY')} | {len(rr)} | {tr} | {un} |" if bb else f"| {c} | n/a | 0 / 0 | n/a | n/a | n/a | {len(rr)} | {tr} | {un} |")
            D = fu.load("MP_B", m, str(D_), base); a = fu.analyse(D)
            a["reading"] = fu.reading(a)
            Dr = fr.load(str(D_), m, base); rb = fr.analyse(Dr, a) if not a.get("not_identified") else dict(not_identified=True)
            def f(x): return "n/a" if x is None else f"{x:.2f}"
            wci = a.get("w_ci"); bci = a.get("beta_ci")
            L += ["", f"Eq. 2 fit: w = {f(a.get('w'))} [{f(wci[0]) if wci else 'n/a'}, {f(wci[1]) if wci else 'n/a'}], beta = {f(a.get('beta'))} [{f(bci[0]) if bci else 'n/a'}, {f(bci[1]) if bci else 'n/a'}]" + (" (not identified)" if a.get("not_identified") else "") + f", {int(D['y'].sum())} T votes of {len(D['y'])} valid votes.",
                  (f"Free intercept fit: w = {f(rb['A']['w'])} [{f(rb['A_w_ci'][0])}, {f(rb['A_w_ci'][1])}], intercept a = {f(rb['A'].get('a'))}, beta = {f(rb['A'].get('beta'))}; reading {rb['reading_a']}." if not rb.get("not_identified") else "Free intercept fit: not identified (all votes equal)."), ""]
            out[f"{m}|{base}"] = dict(eq2=a, free=rb)
    L += ["## Classification, NR noise check and other fits (verbatim from data/dose/mpB/RESULTS.md, dose.analyze)", "", res]
    Path("reports/MPB_SIX_REPORT.md").write_text("\n".join(L), encoding="utf8")
    json.dump(out, open("data/dose/mpB/six_fits.json", "w"), default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o), indent=1)
    print("\n".join(L[:160]))


main()
