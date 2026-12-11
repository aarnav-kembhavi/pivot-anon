"""Trace recoding with rubric v2 (plan reports/plans/TRACES_V2.md). Keys from the environment.
  python traces_v2.py code --coder sonnet --set existing        (codes.jsonl, codes_x8095.jsonl, codes_ablation.jsonl answers)
  python traces_v2.py code --coder haiku  --set existing
  python traces_v2.py code --coder sonnet --set new --samples 0   (then --samples 1)
Output data/trace/v2/{coder}_{set}.jsonl; spend data/trace/v2/spend.json (cap USD 25 over all invocations, list prices)."""
import argparse, json, re, datetime, collections
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import human_check2 as hc
import trace_code as tc
from pivot.runner import Spend, CostCap
OUT = Path("data/trace/v2"); PRICE = {"sonnet": (2.0, 10.0), "haiku": (0.1, 0.5)}
def jl(p): return [json.loads(l) for l in open(p, encoding="utf8")]
def strip_think(t): return re.sub(r"(?s)<think>.*?</think>\s*", "", t).strip()


def existing_jobs():
    jobs = []; seen = set()
    for m in ("opus", "sonnet", "haiku"):
        raw = {tc.key(r): r for r in jl(f"data/dose/raw_{m}.jsonl")}
        for c in jl("data/trace/codes.jsonl"):
            if c["model"] == m: r = raw[c["key"]]; jobs.append(dict(set="codes", judge=m, key=c["key"], tid=r["tid"], base=r["base"], cond=None, cell=r["cell"], s=r["s"], vote_T=r["vote_T"], text=r["text"]))
    raw = {tc.key(r): r for r in jl("data/dose/mp/raw_sonnet.jsonl")}
    for c in jl("data/trace/codes_x8095.jsonl"):
        r = raw[c["key"]]; jobs.append(dict(set="x8095", judge="sonnet", key=c["key"], tid=r["tid"], base=r["base"], cond=None, cell=r["cell"], s=r["s"], vote_T=r["vote_T"], text=r["text"]))
    raw = {f"{r['tid']}|{r['cond']}|{r['s']}": r for r in jl("data/ablation/mp/raw_sonnet.jsonl")}
    for c in jl("data/trace/codes_ablation.jsonl"):
        r = raw[c["key"]]; jobs.append(dict(set="ablation", judge="sonnet", key=c["key"], tid=r["tid"], base=r.get("base"), cond=r["cond"], cell=r.get("cell"), s=r["s"], vote_T=r["vote_T"], text=r["text"]))
    return jobs


def new_jobs(samples, judges=("flash", "gpt62sol", "qwenon")):
    jobs = []
    for m in judges:
        for r in jl(f"data/dose/mp/raw_{m}.jsonl"):
            if r["cell"] == "NR" or (samples is not None and r["s"] != samples): continue
            jobs.append(dict(set="new", judge=m, key=tc.key(r), tid=r["tid"], base=r["base"], cond=None, cell=r["cell"], s=r["s"], vote_T=r["vote_T"], text=strip_think(r["text"]), had_think=("<think>" in r["text"]), truncated=bool(r.get("truncated"))))
    return jobs


def code(a):
    import anthropic
    spend = Spend(OUT / "spend.json", a.cap, per_run=False); client = anthropic.Anthropic(max_retries=4); pin, pout = PRICE[a.coder]
    jobs = existing_jobs() if a.set == "existing" else new_jobs(a.samples if a.samples >= 0 else None, tuple(a.judges.split(",")))
    outf = OUT / f"{a.coder}_{a.set}.jsonl"; done = {(r["set"], r["judge"], r["key"]) for r in map(json.loads, open(outf, encoding="utf8"))} if outf.exists() else set()
    todo = [j for j in jobs if (j["set"], j["judge"], j["key"]) not in done]; print(f"{a.coder} {a.set}: {len(jobs)} answers, {len(todo)} to code, spend so far ${spend.d['total']:.2f} of {a.cap}", flush=True)
    f = open(outf, "a", encoding="utf8")
    def one(j):
        if not j["text"]: return dict(j, coder=a.coder, label="EMPTY", text_len=0, text=None)
        for mx in (2000, 4000):
            spend.check(); resp = client.messages.create(model=hc.CODERS[a.coder], max_tokens=mx, messages=[{"role": "user", "content": hc.PROMPT + j["text"]}])
            u = resp.usage; cc = getattr(u, "cache_creation_input_tokens", 0) or 0; cr = getattr(u, "cache_read_input_tokens", 0) or 0; tin = (u.input_tokens or 0) + cc + cr; tout = u.output_tokens or 0
            spend.add(hc.CODERS[a.coder], (tin * pin + tout * pout) / 1e6, tin, tout)
            txt = "".join(b.text for b in resp.content if b.type == "text"); lab = hc.parse(txt)
            if lab: break
        lab = lab or "UNPARSED"; rec = {k: v for k, v in j.items() if k != "text"}
        return dict(rec, coder=a.coder, label=lab, noticed=("no" if lab == "c-not" else "yes" if lab != "UNPARSED" else None), code=("c" if lab.startswith("c-") else lab if lab in ("a", "b") else None), text_len=len(j["text"]), response_model=resp.model, max_tokens=mx, input_tokens=u.input_tokens, output_tokens=tout, coder_text=txt)
    n = 0
    try:
        with ThreadPoolExecutor(a.workers) as ex:
            for rec in ex.map(one, todo):
                f.write(json.dumps(rec) + "\n"); n += 1
                if n % 200 == 0: print(f"  {n}/{len(todo)} coded, spend ${spend.d['total']:.2f}", flush=True)
    except CostCap as e: print("STOPPED by cap:", e, flush=True)
    f.flush(); print(f"{a.coder} {a.set}: coded {n}, spend now ${spend.d['total']:.3f} of {a.cap}", flush=True)
    import ledger
    ledger.add(f"traces-v2-{a.coder}-{a.set}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "traces_v2.py code", hc.CODERS[a.coder], f"rubric v2 coding, set {a.set}", n, 0.0, str(outf), "reports/TRACES_V2.md", "rubric v2 trace codes", "paper evidence", plan_hash="685a1c747ac2286a")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["code"]); ap.add_argument("--coder", choices=["sonnet", "haiku"]); ap.add_argument("--set", choices=["existing", "new"]); ap.add_argument("--samples", type=int, default=-1); ap.add_argument("--cap", type=float, default=25.0); ap.add_argument("--workers", type=int, default=12); ap.add_argument("--judges", default="flash,gpt62sol,qwenon")
    code(ap.parse_args())
