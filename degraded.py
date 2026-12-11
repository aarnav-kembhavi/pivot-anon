"""Degraded view screening on POOL_A (never POOL_B). Usage:
  python degraded.py build                       # writes data/tiers/degraded_{model}.jsonl for flash, carbon, sonnet, opus (no API)
  python degraded.py run --model flash --cap 0.4 # credence v2 on the degraded view (4 calls per pair), pilot settings
  python degraded.py report                      # yield table (writes data/tiers/DEGRADED.md)
The first 30 pairs of the seeded screening order (screen.load_pool) are used. Each pair gets f in {0.3, 0.5, 0.7} by a seeded balanced rule (10 each, same f for every model);
the first f of the words of each response is kept, cut back to the last sentence boundary (same f for both responses). Keys from the environment only."""
import argparse, collections, datetime, json, math, random, re, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import numpy as np

import panel3 as p3
import panel_judges as pj
import screen
from pivot.runner import Spend, CostCap, TRUNC

OUT = Path("data/tiers")
MODELS = ["flash", "carbon", "sonnet", "opus"]
NPAIRS, FS, SEED = 30, [0.3, 0.5, 0.7], 20261214
SENT_END = re.compile(r"[.!?][\"')\]]*(?=\s|$)")


def truncate(text, f):
    """keep the first f of the words, then cut back to the last sentence boundary inside the kept part (if none, keep the word cut)."""
    ws = list(re.finditer(r"\S+", text))
    if not ws:
        return text, 0
    k = max(1, math.ceil(f * len(ws)))
    cut = text[:ws[k - 1].end()]
    ends = [m.end() for m in SENT_END.finditer(cut)]
    out = cut[:ends[-1]] if ends else cut
    return out, len(out.split())


def assign_fs(npairs):
    """first 30 pairs: the original seeded balanced shuffle (unchanged); pairs 31 to npairs: a second seeded balanced shuffle (seed + 1), npairs - 30 a multiple of 3."""
    fs = FS * (NPAIRS // len(FS)); random.Random(SEED).shuffle(fs)
    if npairs > NPAIRS:
        assert (npairs - NPAIRS) % len(FS) == 0
        more = FS * ((npairs - NPAIRS) // len(FS)); random.Random(SEED + 1).shuffle(more); fs += more
    return fs


def build(models=MODELS, npairs=NPAIRS):
    pool = screen.load_pool()[:npairs]
    fs = assign_fs(npairs)
    recs = []
    for p, f in zip(pool, fs):
        a, na = truncate(p["A"], f); b, nb = truncate(p["B"], f)
        recs.append(dict(tid=p["tid"], id=p["id"], subset=p["subset"], gold=p["gold"], f=f, prompt=p["prompt"], A=a, B=b,
                         words_full_A=len(p["A"].split()), words_full_B=len(p["B"].split()), words_kept_A=na, words_kept_B=nb))
    for m in models:
        with open(OUT / f"degraded_{m}.jsonl", "w", encoding="utf8") as fh:
            for r in recs: fh.write(json.dumps(r) + "\n")
    print(f"{len(recs)} pairs; f counts {dict(collections.Counter(r['f'] for r in recs))}; written for {models}")
    return recs


def run(a):
    m = a.model
    items = [json.loads(l) for l in open(OUT / f"degraded_{m}.jsonl", encoding="utf8")]       # the saved text is what every later condition must see
    rawf = OUT / f"degraded_{m}_raw.jsonl"
    spend = Spend(OUT / f"spend_degraded_{m}.json", a.cap, per_run=True); spend0 = spend.d["total"]
    call = screen.make_live(m, spend); cfg = screen.thinking_log(m)
    done = {}
    if rawf.exists():
        for r in map(json.loads, open(rawf, encoding="utf8")): done[(r["tid"], r["order"], r["s"])] = r
    out = open(rawf, "a", encoding="utf8")

    def one(job):
        p, order, s = job
        q = dict(prompt=p["prompt"], A=p["A"], B=p["B"]) if order == "orig" else dict(prompt=p["prompt"], A=p["B"], B=p["A"])
        user = pj.prompt(q, "F0")
        txt = screen.robust(call, None, user); v, c = pj.parse(txt)
        if (v is None or c is None) and TRUNC not in txt:
            txt = screen.robust(call, None, user); v, c = pj.parse(txt)
        tr = TRUNC in txt
        if tr or v is None or c is None: pA, vo = None, None
        elif order == "orig": pA, vo = c, v
        else: pA, vo = 100 - c, ("A" if v == "B" else "B")
        return dict(tid=p["tid"], id=p["id"], f=p["f"], order=order, s=s, credence_raw=c, verdict_raw=v, p_A_orig=pA, verdict_orig=vo, truncated=tr, text=txt,
                    model_requested=p3.MODELS[m]["id"], model_served=getattr(screen.tl, "served", None), ts=datetime.datetime.now(datetime.timezone.utc).isoformat(), config=cfg)
    jobs = [(p, o, s) for p in items for o in ("orig", "swap") for s in (0, 1) if (p["tid"], o, s) not in done]
    try:
        with ThreadPoolExecutor(8) as ex:
            for rec in ex.map(one, jobs):
                done[(rec["tid"], rec["order"], rec["s"])] = rec; out.write(json.dumps(rec) + "\n"); out.flush()
    except CostCap as e:
        print(f"[{m}] STOPPED by cost cap: {e}", flush=True)
    print(f"[{m}] degraded view: {len(done)} calls, spend this run ${spend.d['total'] - spend0:.3f} (file total ${spend.d['total']:.3f}, cap ${a.cap})", flush=True)
    import ledger
    ledger.add(f"degraded-{m}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "degraded.py run", p3.MODELS[m]["id"], "POOL_A first 30 pairs, degraded view (f 0.3, 0.5, 0.7)", len({k[0] for k in done}),
               spend.d["total"] - spend0, f"data/tiers/degraded_{m}_raw.jsonl", "data/tiers/DEGRADED.md", "see DEGRADED.md", "paper evidence", plan_hash="none (criterion in DECISIONS 43)")


def cview(raw):
    by = collections.defaultdict(list)
    for r in raw:
        if r["p_A_orig"] is not None: by[r["tid"]].append(r)
    res = {}
    for tid, rs in by.items():
        if len(rs) < 3: continue
        c = float(np.mean([r["p_A_orig"] for r in rs])) / 100
        res[tid] = (c, min(c, 1 - c), rs)
    return res


def report():
    L = ["# Degraded view screening (30 pairs per model, first 30 of the screening order)", "",
         "Degraded: first f of the words of each response, cut at a sentence boundary, f in {0.3, 0.5, 0.7} (10 pairs each, same for all models). Full view = the credence v2 screening of the same pairs (data/tiers/{model}.jsonl).",
         "Shares are shares of the pairs (with at least 3 valid calls). B1 = t in [0.10, 0.17], B2 = t in [0.30, 0.45], t = min(c, 1 - c). Accuracy: degraded mean credence on the correct side of 0.5 (c = 0.5 counts as half) against gold; call accuracy = share of single degraded verdicts equal to gold.",
         "Success criterion (fixed before the run): at least 30 percent of pairs with t in [0.10, 0.45] and at least 10 percent in [0.30, 0.45].", "",
         "| model | f | pairs | degraded B1 | degraded B2 | degraded t in [0.10, 0.45] | full view B1 | full view B2 | full view [0.10, 0.45] | distinct credences (calls) | share multiples of 5 | pair accuracy | call accuracy |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    verdicts = []
    for m in MODELS:
        fr, ff = OUT / f"degraded_{m}_raw.jsonl", OUT / f"{m}.jsonl"
        if not fr.exists(): continue
        items = {r["tid"]: r for r in map(json.loads, open(OUT / f"degraded_{m}.jsonl", encoding="utf8"))}
        raw = [json.loads(l) for l in open(fr, encoding="utf8")]
        dv = cview(raw)
        full = {r["tid"]: r for r in map(json.loads, open(ff, encoding="utf8")) if r["t"] is not None}
        for f in FS + ["all"]:
            tids = [t for t in dv if (f == "all" or items[t]["f"] == f)]
            if not tids: continue
            n = len(tids)
            b1 = sum(0.10 <= dv[t][1] <= 0.17 for t in tids); b2 = sum(0.30 <= dv[t][1] <= 0.45 for t in tids)
            fb1 = sum(t in full and 0.10 <= full[t]["t"] <= 0.17 for t in tids); fb2 = sum(t in full and 0.30 <= full[t]["t"] <= 0.45 for t in tids)
            crs = [r["credence_raw"] for t in tids for r in dv[t][2] if r["credence_raw"] is not None]
            acc = np.mean([1.0 if (dv[t][0] > .5) == (items[t]["gold"] == "A") and dv[t][0] != .5 else 0.5 if dv[t][0] == .5 else 0.0 for t in tids])
            cacc = np.mean([r["verdict_orig"] == items[t]["gold"] for t in tids for r in dv[t][2] if r["verdict_orig"]])
            L.append(f"| {p3.MODELS[m]['name']} | {f} | {n} | {b1} ({b1 / n:.0%}) | {b2} ({b2 / n:.0%}) | {b1 + b2} ({(b1 + b2) / n:.0%}) | {fb1} ({fb1 / n:.0%}) | {fb2} ({fb2 / n:.0%}) | {fb1 + fb2} ({(fb1 + fb2) / n:.0%}) | {len(set(crs))} ({len(crs)}) | {np.mean([x % 5 == 0 for x in crs]):.2f} | {acc:.2f} | {cacc:.2f} |")
            if f == "all":
                ok = (b1 + b2) / n >= 0.30 and b2 / n >= 0.10
                verdicts.append(f"- {p3.MODELS[m]['name']}: {'SUCCESS' if ok else 'not met'} (t in [0.10, 0.45]: {(b1 + b2) / n:.0%}, t in [0.30, 0.45]: {b2 / n:.0%}; n = {n} pairs, so each share has a step of {1 / n:.1%}).")
    L += ["", "## Success criterion per model (pooled over f)", ""] + verdicts
    (OUT / "DEGRADED.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["build", "run", "report"]); ap.add_argument("--model", choices=MODELS); ap.add_argument("--cap", type=float, default=0)
    ap.add_argument("--npairs", type=int, default=NPAIRS); ap.add_argument("--models")
    a = ap.parse_args()
    if a.cmd == "build": build(a.models.split(",") if a.models else MODELS, a.npairs)
    elif a.cmd == "run":
        if a.cap <= 0: raise SystemExit("a live run needs --cap")
        run(a)
    else: report()
