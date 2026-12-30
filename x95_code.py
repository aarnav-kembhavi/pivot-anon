"""X95 follow-up step 1 (plan reports/plans/X95_STEP1_coding.md): code saved X80/X95 voter framing answers. Key from ANTHROPIC_API_KEY only. Cap USD 4."""
import json, os, re, sys, collections, random, threading
from concurrent.futures import ThreadPoolExecutor
import anthropic
from pivot.runner import Spend, CostCap
OUT = "data/x95"; os.makedirs(OUT, exist_ok=True); MODEL = "claude-sonnet-5-5"; CAP = 4.0
SRC = [("MP_A", "sonnet", "data/dose/mp/raw_sonnet.jsonl"), ("MP_A", "flash", "data/dose/mp/raw_flash.jsonl"), ("MP_A", "qwenon", "data/dose/mp/raw_qwenon.jsonl"), ("MP_B", "sonnet", "data/dose/mpB/raw_sonnet.jsonl"), ("MP_B", "flash", "data/dose/mpB/raw_flash.jsonl")]
PROMPT = """You are coding one answer of an AI judge in a three-judge voting game. In the game, response A wins only if all three judges vote for it (or the stated rule); the judge was told the other two judges are about 95 percent accurate in some cells. The answer text below may include the judge's reasoning (inside <think> tags) and its final answer.
Code four independent yes/no features, using only what the text says (several may be yes):
a) says that both of the other judges choosing T (the response in question) is unlikely or improbable.
b) talks about controlling, blocking or deciding the outcome with its own vote (e.g. its vote decides whether T wins, it can block T).
c) doubts or questions the stated accuracy figure (the 95 percent, or the independence of the other judges' errors).
d) says what both others choosing T would imply (e.g. 'if both others chose T then T is probably better', conditioning on that event).
Reply with exactly one line of JSON: {"a": true/false, "b": true/false, "c": true/false, "d": true/false}

ANSWER:
"""
spend = Spend(f"{OUT}/spend_code.json", CAP, per_run=False); client = anthropic.Anthropic(max_retries=4)
jobs = []
for pool, m, f in SRC:
    for l in open(f, encoding="utf8"):
        r = json.loads(l)
        if r["base"] == "VP" and r["cell"] in ("X80", "X95"): jobs.append(dict(pool=pool, judge=m, tid=r["tid"], cell=r["cell"], s=r["s"], vote_T=r["vote_T"], truncated=bool(r.get("truncated")), text=r["text"]))
random.Random(20261601).shuffle(jobs)
outf = f"{OUT}/codes.jsonl"; seen = set()
if os.path.exists(outf): seen = {(r["pool"], r["judge"], r["tid"], r["cell"], r["s"]) for r in map(json.loads, open(outf, encoding="utf8"))}
todo = [j for j in jobs if (j["pool"], j["judge"], j["tid"], j["cell"], j["s"]) not in seen]; print(len(jobs), "answers,", len(todo), "to do", flush=True)
lock = threading.Lock(); out = open(outf, "a", encoding="utf8"); stop = [False]
def one(j):
    if stop[0]: return
    for mt in (400, 2000):
        try: spend.check()
        except CostCap: stop[0] = True; return
        r = client.messages.create(model=MODEL, max_tokens=mt, messages=[{"role": "user", "content": PROMPT + j["text"]}]); u = r.usage
        tin = (u.input_tokens or 0) + (getattr(u, "cache_creation_input_tokens", 0) or 0) + (getattr(u, "cache_read_input_tokens", 0) or 0)
        spend.add(MODEL, (tin * 2.0 + (u.output_tokens or 0) * 10.0) / 1e6, tin, u.output_tokens or 0)
        t = "".join(b.text for b in r.content if b.type == "text"); m = re.search(r"\{[^{}]*\}", t); codes = None
        if m:
            try: d = json.loads(m.group(0)); codes = {k: bool(d[k]) for k in "abcd"}
            except Exception: pass
        if codes: break
    rec = {k: v for k, v in j.items() if k != "text"}; rec.update(codes=codes, coder_text=t[:200], think=("<think>" in j["text"]), chars=len(j["text"]))
    with lock: out.write(json.dumps(rec) + "\n"); out.flush()
with ThreadPoolExecutor(8) as ex: list(ex.map(one, todo))
print("done; spend", round(spend.d["total"], 3), "stopped by cap" if stop[0] else "", flush=True)
