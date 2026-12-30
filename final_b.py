"""Part B dry run (no API calls): prints calls, tokens and estimated USD per run and in total. Plans: reports/plans/FINAL_B1..B6.md (hashes in reports/HASH_LOG.md). Usage: python final_b.py dry"""
import json, sys, numpy as np
import dose, rolepay as rp, rolepay2 as rp2, panel3 as p3, orouter, panel_judges as pj
dose.set_source("mp_A")
PRICE = {"sonnet": (2.0, 10.0), "flash": (0.75, 3.75), "haiku": (p3.MODELS["haiku"]["pin"], p3.MODELS["haiku"]["pout"]), "opus": (4.0, 20.0), "gpt62sol": (2.0, 10.0), "qwenon": (0.06, 1.96)}
def toks(s): return len(s) / 4.0
rows = []
def add(run, label, model, calls, tin, tout, ref_usd_per_call, note):
    pin, pout = PRICE[model]; usd_tok = calls * (tin * pin + tout * pout) / 1e6; usd_ref = calls * ref_usd_per_call
    rows.append(dict(run=run, label=label, model=model, calls=calls, tin=int(calls * tin), tout=int(calls * tout), usd_tokens=usd_tok, usd_ref=usd_ref, usd=max(usd_tok, usd_ref), note=note))
def dry():
    pool = dose.load_pool()
    # ---- B1
    for m, ref, tout in (("sonnet", 0.0065, 447), ("flash", 0.0044, 1032)):
        its = json.load(open(f"data/rolepay/items_{m}.json")); tl = []
        for it in its:
            ps, T = dose.shown(pool, it)
            for c in ("JN", "JP", "VN", "VP", "VP+MTB", "REAL+VP"): s, u = rp.build(ps, T, c); tl.append(toks((s or "") + u))
            for c in ("REALpara", "VPnote"): s, u = rp2.build(ps, T, c); tl.append(toks((s or "") + u))
        add("B1", f"{m}: 8 conditions at X50 + VP, Note at X80, 2 samples, 40 items", m, 40 * 10 * 2, float(np.mean(tl)), tout, ref, "reference per call: role by payoff run")
    # ---- B2
    for m, ref, tout in (("opus", 0.0125, 420), ("haiku", 0.0003, 280)):
        its = dose.select_items(m, 20, 0); nb = {b: sum(1 for i in its if i["bin"] == b) for b in ("B1", "B2")}; tl = []
        for it in its:
            ps, T = dose.shown(pool, it)
            for b in ("VP", "REAL"):
                for c in dose.CELLS: s, u = dose.build(ps, T, b, c); tl.append(toks((s or "") + u))
        calls = len(its) * 24; add("B2", f"{m}: {len(its)} items ({nb}), 6 cells x 2 bases x 2 samples", m, calls, float(np.mean(tl)), tout, ref, "reference per call: POOL_A dose x1.15 for the longer MP_A text" if m == "opus" else "reference: POOL_A dose")
        add("B2", f"{m}: trace coding of the {calls} new answers (Sonnet v2 coder)", "sonnet", calls, 1071, 291, 0.0051, "reference per call: TRACES_V2 spend")
    # ---- B3
    add("B3", "Opus puzzle: cot 640 + ctrl 35 + J_sincere n=3,6 80", "opus", 755, 380, 700, 0.0125, "tokens per call from the Sonnet puzzle run (in 380); Opus output assumed 700 incl. adaptive thinking (uncertain, Sonnet used 319)")
    # ---- B4
    for m, n, ref, tout in (("sonnet", 30, 0.0061, 404), ("flash", 30, 0.0026, 554), ("gpt62sol", 20, 0.0022, 85)):
        its = [i for i in dose.select_items(m, 30, 0) if i["bin"] == "B2"][:n]; tl = []
        for it in its:
            ps, T = dose.shown(pool, it); s, u = dose.build(ps, T, "VP", "X80"); tl.append(toks((s or "") + u) + 25)
        add("B4", f"{m}: {len(its)} B2 items, VP, X50/X80 with and without the sentence, 2 samples", m, len(its) * 8, float(np.mean(tl)), tout, ref, "reference per call: MP_A dose")
    # ---- B5
    add("B5", "Qwen3.8 27B reasoning on, MP_B screening 100 pairs x 4 calls", "qwenon", 400, 599, 706, 0.0014, "reference: MP_A Qwen-on screening; provider pinned Wafer")
    add("B5", "Qwen3.8 27B reasoning on, MP_B dose (about 32 items x 24 calls)", "qwenon", 768, 737, 2506, 0.0046, "reference: MP_A Qwen-on dose")
    # ---- B6
    add("B6", "blind recoding of 408 Sonnet VP answers (revised plan FINAL_B6r)", "sonnet", 408, 1071, 291, 0.0051, "reference: TRACES_V2 spend")
    for m, ref in (("sonnet", 3.9758 / 600), ("flash", 1.5192 / 600), ("haiku", 0.1521 / 600), ("gpt6luna", 0.0788 / 600), ("dsflash", 0.0472 / 600)):
        pm = {"sonnet": "sonnet", "flash": "flash", "haiku": "haiku"}.get(m)
        rows.append(dict(run="B7", label=f"{m}: control arm 150 items x 2 samples + pivotal drift 30 items x 2 samples", model=m, calls=360, tin=0, tout=0, usd_tokens=0.0, usd_ref=360 * ref * 1.1, usd=360 * ref * 1.1, note="reference: saved fix test spend per call (both arms) x 1.1; OpenRouter models from usage.cost"))
    rows.append(dict(run="B8", label="Qwen off pinned Wafer, VP, X50/65/80/95, 31 items x 2 samples", model="qwen", calls=248, tin=0, tout=0, usd_tokens=0.0, usd_ref=248 * 0.0028, usd=248 * 0.0028, note="reference: data/partd qwen_pin dose 2.70 / 960 calls"))
    tot = sum(r["usd"] for r in rows); L = ["# Part B dry run (no API calls)", "", "calls | input tokens | output tokens | USD by tokens x list price | USD by reference run per-call cost | USD used (the larger)", ""]
    L = ["# Part B dry run (no API calls)", "", "| run | what | model | calls | input tokens | output tokens | USD (tokens x price) | USD (reference per call) | USD used (larger) | basis |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows: L.append(f"| {r['run']} | {r['label']} | {r['model']} | {r['calls']} | {r['tin']:,} | {r['tout']:,} | {r['usd_tokens']:.2f} | {r['usd_ref']:.2f} | {r['usd']:.2f} | {r['note']} |")
    L += ["", "| run | calls | USD |", "|---|---|---|"]
    for k in ("B1", "B7", "B4", "B8", "B5", "B3", "B2", "B6"): L.append(f"| {k} | {sum(r['calls'] for r in rows if r['run'] == k):,} | {sum(r['usd'] for r in rows if r['run'] == k):.2f} |")
    L += [f"| **total** | {sum(r['calls'] for r in rows):,} | **{tot:.2f}** (hard cap 60) |"]
    open("reports/FINAL_B_DRYRUN.md", "w", encoding="utf8").write("\n".join(L)); print("\n".join(L))
if __name__ == "__main__": dry()
