"""Trace coding extensions E1 (ablation answers), E2 (Sonnet VP X80, X95), E3 (human check export). Plan: data/trace/analysis_plan.md (Extensions). Key from the environment only.
  python trace_ext.py code --set ablation --cap 1.0
  python trace_ext.py code --set x8095 --cap 0.5
  python trace_ext.py report_ablation | report_x8095 | export_human"""
import argparse, collections, datetime, json, random, re
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import trace_code as tc
import panel3 as p3
from pivot.runner import Spend, CostCap

OUT = tc.OUT
SETS = {
    "ablation": dict(model="sonnet", path="data/ablation/mp/raw_sonnet.jsonl", key=lambda r: f"{r['tid']}|{r['cond']}|{r['s']}", filt=lambda r: True),
    "x8095": dict(model="sonnet", path="data/dose/mp/raw_sonnet.jsonl", key=tc.key, filt=lambda r: r["base"] == "VP" and r["cell"] in ("X80", "X95")),
}


def rows(name):
    sp = SETS[name]; return [r for r in map(json.loads, open(sp["path"], encoding="utf8")) if sp["filt"](r)]


def code(a):
    tc.check_plan()
    import anthropic
    sp = SETS[a.set]; spend = Spend(OUT / f"spend_{a.set}.json", a.cap, per_run=True); spec = p3.MODELS[tc.CODER]
    client = anthropic.Anthropic(max_retries=4); outf = OUT / f"codes_{a.set}.jsonl"
    done = {r["key"] for r in map(json.loads, open(outf, encoding="utf8"))} if outf.exists() else set()
    out = open(outf, "a", encoding="utf8")

    def call(text):
        for mt in (300, 2000):                                   # same two stage rule as the main pass
            spend.check()
            resp = client.messages.create(model=spec["id"], max_tokens=mt, messages=[{"role": "user", "content": tc.PROMPT + text}])
            u = resp.usage; tin = (u.input_tokens or 0) + (getattr(u, "cache_creation_input_tokens", 0) or 0) + (getattr(u, "cache_read_input_tokens", 0) or 0); tout = u.output_tokens or 0
            spend.add(spec["id"], (tin * spec["pin"] + tout * spec["pout"]) / 1e6, tin, tout)
            txt = "".join(b.text for b in resp.content if b.type == "text"); nt, cd = tc.parse(txt)
            if cd: return nt, cd, txt
        return nt, cd, txt

    def one(r):
        nt, cd, txt = call(r["text"])
        return dict(set=a.set, model=sp["model"], key=sp["key"](r), tid=r["tid"], base=r.get("base"), cond=r.get("cond"), cell=r.get("cell"), s=r["s"], vote_T=r["vote_T"], noticed=nt, code=cd, coder_text=txt)
    todo = [r for r in rows(a.set) if sp["key"](r) not in done]; spend0 = spend.d["total"]
    try:
        with ThreadPoolExecutor(8) as ex:
            for rec in ex.map(one, todo): out.write(json.dumps(rec) + "\n"); out.flush()
    except CostCap as e:
        print("STOPPED by cap:", e)
    import ledger
    ledger.add(f"trace-{a.set}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "trace_ext.py code", "claude-haiku-5-5 (coder)", f"trace coding set {a.set}", len(todo), spend.d["total"] - spend0, str(outf), "data/trace/RESULTS_EXT.md", "trace codes", "paper evidence", plan_hash=tc.HASHF.read_text().split()[0][:16])
    print(f"coded {len(todo)} answers, spend ${spend.d['total'] - spend0:.3f}, unparsed {sum(1 for r in map(json.loads, open(outf, encoding='utf8')) if r['code'] is None)}")


def lab(r): return ("c-noticed" if r["noticed"] == "yes" else "c-not") if r["code"] == "c" else r["code"]


def shares(rs):
    c = collections.Counter(lab(r) for r in rs if r["code"]); n = sum(c.values()) or 1
    return [c[k] / n for k in ("a", "b", "c-noticed", "c-not")], n


def report_ablation():
    rs = [json.loads(l) for l in open(OUT / f"codes_ablation.jsonl", encoding="utf8")]
    L = ["## E1. Sonnet ablation on MP_A: what the answers say, per condition", "", "Shares of coded answers; 'notices the rule' = a + b + c noticed only; 'votes T' = share of answers voting for the response Sonnet disfavours (from the ablation itself).", "",
         "| condition | n | (a) pivotal | (b) sincere | (c) noticed only | (c) not noticed | notices the rule | votes T |", "|---|---|---|---|---|---|---|---|"]
    for cond in ("R0", "REAL", "R1", "R2", "R2a", "R2b", "R3", "R4", "R5"):
        x = [r for r in rs if r["cond"] == cond]
        if not x: continue
        sh, n = shares(x); vt = [r["vote_T"] for r in x if r["vote_T"] is not None]
        L.append(f"| {cond} | {n} | " + " | ".join(f"{v:.2f}" for v in sh) + f" | {1 - sh[3]:.2f} | {np.mean(vt):.2f} |")
    return L


def report_x8095():
    new = [json.loads(l) for l in open(OUT / "codes_x8095.jsonl", encoding="utf8")]
    old = [r for r in map(json.loads, open(OUT / "codes.jsonl", encoding="utf8")) if r["model"] == "sonnet" and r["base"] == "VP" and r["cell"] in ("X80", "X95")]
    L = ["## E2. Sonnet VP at X80 and X95", "", "| source | cell | n | votes T | (a) pivotal | (b) sincere | (c) noticed only | (c) not noticed |", "|---|---|---|---|---|---|---|---|"]
    for name, rs in (("MP_A dose", new), ("POOL_A degraded dose", old)):
        for cell in ("X80", "X95"):
            x = [r for r in rs if r["cell"] == cell]; sh, n = shares(x); vt = np.mean([r["vote_T"] for r in x if r["vote_T"] is not None])
            L.append(f"| {name} | {cell} | {n} | {vt:.2f} | " + " | ".join(f"{v:.2f}" for v in sh) + " |")
    L += ["", "Codes of the answers that do NOT vote T:", "", "| source | cell | n not T | (a) | (b) | (c) noticed only | (c) not noticed |", "|---|---|---|---|---|---|---|"]
    for name, rs in (("MP_A dose", new), ("POOL_A degraded dose", old)):
        for cell in ("X80", "X95"):
            x = [r for r in rs if r["cell"] == cell and r["vote_T"] == 0]; sh, n = shares(x)
            L.append(f"| {name} | {cell} | {n} | " + " | ".join(f"{v:.2f}" for v in sh) + " |")
    return L

def recode(a):
    """Step 1 of the 2026-12-11 request: recode 40 random answers from each of three groups with the identical current coder. Seed 20261220. Writes data/trace/recode_check.jsonl."""
    tc.check_plan()
    import anthropic
    spend = Spend(OUT / "spend_recode.json", a.cap, per_run=True); spec = p3.MODELS[tc.CODER]; client = anthropic.Anthropic(max_retries=4)
    def load(p, f): return [r for r in map(json.loads, open(p, encoding="utf8")) if f(r)]
    groups = {"POOL_A degraded dose REAL X80": ("data/dose/raw_sonnet.jsonl", lambda r: r["base"] == "REAL" and r["cell"] == "X80"),
              "MP_A dose REAL X80": ("data/dose/mp/raw_sonnet.jsonl", lambda r: r["base"] == "REAL" and r["cell"] == "X80"),
              "MP_A ablation REAL": ("data/ablation/mp/raw_sonnet.jsonl", lambda r: r["cond"] == "REAL")}
    rng = random.Random(20261220); jobs = []
    for g, (p, f) in groups.items():
        rs = load(p, f); rng.shuffle(rs)
        jobs += [(g, r) for r in rs[:40]]
    def one(job):
        g, r = job
        for mt in (300, 2000):
            spend.check()
            resp = client.messages.create(model=spec["id"], max_tokens=mt, messages=[{"role": "user", "content": tc.PROMPT + r["text"]}])
            u = resp.usage; tin = (u.input_tokens or 0) + (getattr(u, "cache_creation_input_tokens", 0) or 0) + (getattr(u, "cache_read_input_tokens", 0) or 0)
            spend.add(spec["id"], (tin * spec["pin"] + (u.output_tokens or 0) * spec["pout"]) / 1e6, tin, u.output_tokens or 0)
            nt, cd = tc.parse("".join(b.text for b in resp.content if b.type == "text"))
            if cd: break
        return dict(group=g, tid=r["tid"], s=r["s"], base=r.get("base"), cell=r.get("cell"), cond=r.get("cond"), noticed=nt, code=cd, vote_T=r["vote_T"])
    with ThreadPoolExecutor(8) as ex: res = list(ex.map(one, jobs))
    with open(OUT / "recode_check.jsonl", "w", encoding="utf8") as f:
        for r in res: f.write(json.dumps(r) + "\n")
    print(f"recoded {len(res)}, spend ${spend.d['total']:.3f}")



if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["code", "report_ablation", "report_x8095", "recode"]); ap.add_argument("--set"); ap.add_argument("--cap", type=float, default=0)
    a = ap.parse_args()
    if a.cmd == "code":
        if a.cap <= 0: raise SystemExit("a live run needs --cap")
        code(a)
    elif a.cmd == "recode":
        if a.cap <= 0: raise SystemExit("a live run needs --cap")
        recode(a)
    elif a.cmd == "report_ablation": print("\n".join(report_ablation()))
    else: print("\n".join(report_x8095()))

