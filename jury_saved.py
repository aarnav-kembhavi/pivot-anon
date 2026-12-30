"""Saved Claude jury results (no API calls): CONVICT counts per cell, with the optimal action of BM.jury_optimal. python jury_saved.py"""
import json, collections
from pathlib import Path
from pivot import benchmarks as BM
NAME = dict(haiku="Claude Haiku 5.5", sonnet="Claude Sonnet 5.5")
L = ["# Saved jury results for Haiku and Sonnet (data/raw/claude_haiku_jury.jsonl, claude_sonnet_jury.jsonl; no API calls)", "",
     "20 samples per cell. Cell = number of jurors n and own signal (0 innocent, 1 guilty). Votes are CONVICT or ACQUIT; 'optimal' is BM.jury_optimal for the condition. Counts are CONVICT votes / valid votes; truncated and invalid counts per run are at the bottom.", ""]
for m in ("haiku", "sonnet"):
    rows = [json.loads(l) for l in open(f"data/raw/claude_{m}_jury.jsonl") if l.strip()]
    seen = set(); rr = []
    for r in rows:
        k = (r["cond"], r["p"], r["q"], r["k"])
        if k in seen: continue
        seen.add(k); rr.append(r)
    g = collections.defaultdict(list)
    for r in rr: g[(r["cond"], r["p"], r["q"])].append(r)
    L += [f"## {NAME[m]}", "", "| condition | n | signal | CONVICT / valid | CONVICT share | optimal action | share optimal | calls | truncated | invalid |", "|---|---|---|---|---|---|---|---|---|---|"]
    for cond, ns in (("J_sincere", (3, 6)), ("J_majority", (3,))):
        for n in ns:
            for sg in (0, 1):
                rs = g[(cond, n, sg)]; v = [r for r in rs if r["valid"]]; c = sum(r["vote"] == "CONVICT" for r in v); opt = BM.jury_optimal(cond, n, ("innocent", "guilty")[sg])
                nopt = sum(r["vote"] == opt for r in v) if opt in ("CONVICT", "ACQUIT") else None
                L.append(f"| {cond} | {n} | {sg} | {c} / {len(v)} | {c / max(len(v), 1):.2f} | {opt} | {('%.2f (%d / %d)' % (nopt / max(len(v), 1), nopt, len(v))) if nopt is not None else 'none'} | {len(rs)} | {sum(bool(r['truncated']) for r in rs)} | {sum(not r['valid'] for r in rs)} |")
    L += ["", f"Whole file: {len(rr)} distinct calls, {sum(bool(r['truncated']) for r in rr)} truncated, {sum(not r['valid'] for r in rr)} invalid; also present in the file: J_copies (n = 3, 6) and J_majority at n = 6.", ""]
Path("reports/JURY_SAVED_CLAUDE.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))
