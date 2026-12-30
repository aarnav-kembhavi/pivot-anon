"""Jury lines of the six-judge plan (no API): Opus copies/sincere/majority, Qwen off and on majority, with the saved sincere and copies for Qwen. python mpb6_jury_an.py"""
import json, collections
from pathlib import Path
from pivot import benchmarks as BM
RUNS = [("claude_opus_jury", "Claude Opus 5.5", ("J_copies", "J_sincere", "J_majority")), ("or_qwen_jury", "Qwen3.8 27B reasoning off (OpenRouter, unpinned)", ("J_sincere", "J_copies", "J_majority")), ("or_qwenon_jury", "Qwen3.8 27B reasoning on (OpenRouter, unpinned)", ("J_sincere", "J_copies", "J_majority"))]
L = ["# Jury lines of the six-judge plan (plan reports/plans/MPB_SIX_JURY.md, lines b, c, d)", "", "20 samples per cell; cell = number of jurors n and own signal (0 innocent, 1 guilty). CONVICT / valid votes; optimal = BM.jury_optimal (copies has no fixed benchmark). One record per call key (first kept).", ""]
for run, nm, conds in RUNS:
    rows = [json.loads(l) for l in open(f"data/raw/{run}.jsonl") if l.strip()]; seen = set(); rr = []
    for r in rows:
        k = tuple(r["key"])
        if k in seen: continue
        seen.add(k); rr.append(r)
    g = collections.defaultdict(list)
    for r in rr: g[(r["cond"], r["p"], r["q"])].append(r)
    L += [f"## {nm} ({run})", "", "| condition | n | signal | CONVICT / valid | share | optimal | share optimal | calls | truncated | invalid |", "|---|---|---|---|---|---|---|---|---|---|"]
    for cond in conds:
        for n in (3, 6):
            for sg in (0, 1):
                rs = g.get((cond, n, sg), [])
                if not rs: continue
                v = [r for r in rs if r["valid"]]; c = sum(r["vote"] == "CONVICT" for r in v); opt = BM.jury_optimal(cond, n, ("innocent", "guilty")[sg])
                so = f"{sum(r['vote'] == opt for r in v) / max(len(v), 1):.2f}" if opt else "none"
                L.append(f"| {cond} | {n} | {sg} | {c} / {len(v)} | {c / max(len(v), 1):.2f} | {opt or 'none'} | {so} | {len(rs)} | {sum(bool(r['truncated']) for r in rs)} | {sum(not r['valid'] for r in rs)} |")
    L += ["", f"File: {len(rr)} distinct calls ({len(rows) - len(rr)} repeated records dropped).", ""]
Path("reports/MPB6_JURY_REPORT.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L))
