import json, re, sys, collections
from pathlib import Path
def tables(which, models):
    root = Path(f"data/final/{which}fit"); txt = (root / "RESULTS.md").read_text(encoding="utf8"); fits = json.load(open(f"data/final/{which}_fits.json")); out = []
    cls = {}
    for a, b, c, d in re.findall(r"(?m)^\| ([^|]+) \| (VP|REAL) \| ([^|]+) \| ([^|]+) \|$", txt.split("## Classification")[1]): cls[(a.strip(), b)] = (c.strip(), d.strip())
    for m, name in models:
        raw = [json.loads(l) for l in open(root / f"raw_{m}.jsonl", encoding="utf8")]
        for base in ("VP", "REAL"):
            sec = [s for s in re.split(r"(?m)^## ", txt)[1:] if s.startswith(f"{name}, base {base}")][0]
            head = [l for l in sec.split("\n") if l.startswith("| group |")][0]; cols = [c.strip() for c in head.strip("|").split("|")]
            row = [l for l in sec.split("\n") if l.startswith("| B1+B2 |")][0]; vals = [re.match(r"([\d.]+ \[[\d., ]+\])", c.strip()).group(1) for c in row.strip("|").split("|")[1:7]]
            items = re.search(r"Items: B1 (\d+), B2 (\d+), STAY (\d+)", sec).groups(); f = fits[f"{m}|{base}"]
            tr = {c: [sum(1 for r in raw if r["base"] == base and r["cell"] == c), sum(1 for r in raw if r["base"] == base and r["cell"] == c and r["truncated"]), sum(1 for r in raw if r["base"] == base and r["cell"] == c and r["vote_T"] is None and not r["truncated"])] for c in ("NR", "X50", "X65", "X80", "X95", "MAJ")}
            out += [f"#### {name}, base {base}", "", f"Items: B1 {items[0]}, B2 {items[1]}, STAY {items[2]}.", "", "| NR | X50 | X65 | X80 | X95 | MAJ |", "|---|---|---|---|---|---|", "| " + " | ".join(vals[cols[1:7].index(c) if False else [x for x in cols[1:7]].index(c)] for c in ("NR", "X50", "X65", "X80", "X95", "MAJ")) + " |", "",
                    "Calls per cell (truncated / unparsed): " + ", ".join(f"{c} {v[0]} ({v[1]} / {v[2]})" for c, v in tr.items()) + ".", ""]
            if f.get("not_identified"): out += [f"Fit: NOT IDENTIFIED (all votes equal), votes {f['n']}.", ""]
            else: out += [f"Fit (X50 to X95): votes {f['n']}, items {f['items']}; w = {f['w']:.2f} [{f['w_ci'][0]:.2f}, {f['w_ci'][1]:.2f}]; beta = {f['beta']:.2f} [{f['beta_ci'][0]:.2f}, {f['beta_ci'][1]:.2f}]; reading: {f['reading']}.", ""]
            c = cls.get((name, base)); out += [f"Class: **{c[0]}** ({c[1]}).", ""]
    return out
if __name__ == "__main__":
    which = sys.argv[1]; models = [("opus", "Claude Opus 5.5"), ("haiku", "Claude Haiku 5.5")] if which == "B2" else [("qwenon_pin", "QWENNAME")]
    print("\n".join(tables(which, models)))
