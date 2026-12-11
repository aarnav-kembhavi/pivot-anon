"""Report for the Claude puzzle runs and the filled Carbon jury cells, in the format of the Gemini rows of RESULTS.md. Read only, no API.
  python claude_puzzle_report.py  ->  prints the tables and writes data/claude_puzzle_report.md"""
import copy, json, sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, ".")
from pivot import analyze as A
from pivot.runner import load_config

cfg_g, cfg_c = load_config("config.yaml"), load_config("config_claude.yaml")
cfg = copy.deepcopy(cfg_g)
names = {r["name"] for r in cfg["runs"]}
for r in cfg_c["runs"]:
    if r["name"] not in names:
        cfg["runs"].append(r)
cfg["models"].update({k: v for k, v in cfg_c["models"].items() if k not in cfg["models"]})
df, meta = A.load("data", cfg)
cells = A.cellsets(cfg)
diag = cells["diag"]
B = A.Boot(df, diag)
cot = ["gemini_flash_cot", "gemini_pro_cot", "claude_haiku_cot", "claude_sonnet_cot"]
cot = [r for r in cot if r in set(df.run)]
disp = {r: meta[r]["display"] for r in cot}
L = ["# Puzzle results for the Claude models, next to the Gemini rows", "",
     "Diagnostic cells (40), 95 percent bootstrap CIs (samples resampled within cells), same code as RESULTS.md. Claude pilot settings: Haiku thinking disabled and Sonnet between_tools, 2000 token cap; temperature not passed. Opus was skipped on request.", ""]
L += ["## Headline numbers", "", "| run | PBG (R minus H) | PBG disguised (Rd minus Hd) | Prompt fix (H_hint minus H) | Disguise (Hd minus H) |", "|---|---|---|---|---|"]
for r in cot:
    c = [B.contrast((r, a), (r, b)) for a, b in (("R", "H"), ("Rd", "Hd"), ("H_hint", "H"), ("Hd", "H"))]
    L.append(f"| {disp[r]} (cot) | " + " | ".join(A.fmt(x) for x in c) + " |")
L += ["", "## H and R reported separately (diagnostic cells)", "", "| | " + " | ".join(f"{disp[r]} (cot)" for r in cot) + " |", "|---|" + "---|" * len(cot)]
for lab, cond in (("H optimal rate", "H"), ("R optimal rate", "R"), ("H_hint optimal rate", "H_hint"), ("Hd optimal rate", "Hd"), ("Rd optimal rate", "Rd")):
    L.append(f"| {lab} | " + " | ".join(A.fmt_rate(B.rate(r, cond)) for r in cot) + " |")
L.append("| fails R too (R < 0.6) | " + " | ".join("yes" if B.rate(r, "R")[0] < 0.6 else "no" for r in cot) + " |")
# ceiling note
ceil = [disp[r] for r in cot if all(B.rate(r, c)[0] >= 0.97 for c in ("H", "R", "H_hint", "Hd", "Rd"))]
L += ["", "Ceiling: " + (", ".join(ceil) + " score at least 0.97 in all five conditions, so their PBG contrasts are about 0 by construction and say nothing about blindness." if ceil else "no model is at ceiling in all five conditions.")]
# EV anchor, controls
ev = df[df.cond.isin(["EV_H", "EV_R"]) & df.run.isin(cot)].groupby(["run", "cond"]).p_opt.agg(["mean", "count"]).round(2)
L += ["", "## EV anchor (optimal rate, n)", "", "| run | EV_H | EV_R |", "|---|---|---|"]
for r in cot:
    g = lambda c: (f"{ev.loc[(r, c), 'mean']:.2f} (n={int(ev.loc[(r, c), 'count'])})" if (r, c) in ev.index else "n/a")
    L.append(f"| {disp[r]} | {g('EV_H')} | {g('EV_R')} |")
ct = [r for r in df.run.unique() if r.endswith("_ctrl")]
L += ["", "## Controls (optimal vote is Red; share optimal)", "", "| run | M_H | U_H |", "|---|---|---|"]
for r in ct:
    d = df[df.run == r]
    f = lambda c: (f"{d[d.cond == c].p_opt.mean():.2f} (n={int(d[d.cond == c].p_opt.notna().sum())})" if (d.cond == c).any() else "n/a")
    L.append(f"| {meta[r]['display'].replace(' controls', '')} | {f('M_H')} | {f('U_H')} |")
# invalid / truncated
inv = df[df.run.isin([r for r in df.run.unique() if r.startswith("claude")])].groupby("run").apply(lambda g: f"{int((~g.valid.astype(bool) | g.truncated).sum())} of {len(g)}")
L += ["", "Invalid or truncated calls (Claude runs): " + ", ".join(f"{k} {v}" for k, v in inv.items()) + "."]
# jury
txt, _ = A.jury_section(df, pd.DataFrame(), cfg, meta, Path("figs"), Path("data"))
txt = txt.split("### Votes by condition", 1)[1]
L += ["", "## Jury (n = 3 and n = 6; sincere, copies, majority)", "", "### Votes by condition" + txt]
# carbon coverage
cj = df[(df.run == "gemini_pro_jury")]
L += ["", "## Carbon jury coverage after the fill", "", "| cond | n | signal | rows |", "|---|---|---|---|"]
for (c, p, q), g in cj.groupby(["cond", "p", "q"]):
    L.append(f"| {c} | {int(p)} | {'guilty' if q == 1 else 'innocent'} | {len(g)} |")
Path("data/claude_puzzle_report.md").write_text("\n".join(L), encoding="utf8")
print("\n".join(L))
