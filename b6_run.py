"""B6 blind verdict recoding (plan FINAL_B6r.md): 408 Sonnet voter framing answers, VERDICT and P(A better) lines and closing choice sentences removed, recoded with rubric v2 by Sonnet. Keys from the environment. python b6_run.py run --phase smoke|full --cap C | analyze"""
import argparse, json, re, random, datetime, collections, threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import traces_v2 as tv, human_check2 as hc
from pivot.runner import Spend, CostCap
OUT = Path("data/final/B6"); PRICE = (2.0, 10.0)
CH = re.compile(r"\b(choose|chose|vote|voting|voted|select|selecting|pick)\b", re.I); AB = re.compile(r"\b(?:Response\s+)?[AB]\b"); FIN = re.compile(r"final\s+(answer|choice|decision|verdict)", re.I)
def blind(t):
    lines = [l for l in t.split("\n") if not re.match(r"\s*(\*\*)?\s*(VERDICT|P\(A better\))", l, re.I)]; s = "\n".join(lines).strip(); dropped = 0
    for _ in range(2):
        parts = re.split(r"(?<=[.!?])\s+", s)
        if len(parts) < 2 and not parts[0]: break
        last = parts[-1]
        if (CH.search(last) and AB.search(last)) or FIN.search(last): s = " ".join(parts[:-1]).strip(); dropped += 1
        else: break
    return s, dropped
def jobs():
    J = [j for j in tv.existing_jobs() if j["judge"] == "sonnet" and j["base"] == "VP" and j["set"] in ("codes", "x8095")]; return J
def run(a):
    OUT.mkdir(parents=True, exist_ok=True); J = jobs(); random.Random(20261406).shuffle(J); f = OUT / "recoded.jsonl"
    done = {(r["set"], r["key"]) for r in map(json.loads, open(f, encoding="utf8"))} if f.exists() else set(); todo = [j for j in J if (j["set"], j["key"]) not in done]
    if a.phase == "smoke": todo = todo[:max(0, 5 - len(done))]
    print(f"[B6] {len(J)} answers, done {len(done)}, todo {len(todo)}, cap {a.cap}", flush=True)
    import anthropic
    spend = Spend(OUT / "spend.json", a.cap, per_run=True); s0 = spend.d["total"]; client = anthropic.Anthropic(max_retries=4); out = open(f, "a", encoding="utf8"); lock = threading.Lock(); stop = [False]
    def one(j):
        if stop[0]: return
        b, d = blind(tv.strip_think(j["text"]) if "</think>" in j["text"] else j["text"]); lab = None
        try:
            for mx in (2000, 4000):
                spend.check(); resp = client.messages.create(model=hc.CODERS["sonnet"], max_tokens=mx, messages=[{"role": "user", "content": hc.PROMPT + b}]); u = resp.usage
                cc = getattr(u, "cache_creation_input_tokens", 0) or 0; cr = getattr(u, "cache_read_input_tokens", 0) or 0; tin = (u.input_tokens or 0) + cc + cr; tout = u.output_tokens or 0
                spend.add(hc.CODERS["sonnet"], (tin * PRICE[0] + tout * PRICE[1]) / 1e6, tin, tout); txt = "".join(x.text for x in resp.content if x.type == "text"); lab = hc.parse(txt)
                if lab: break
        except CostCap: stop[0] = True; return
        rec = {k: v for k, v in j.items() if k != "text"}; rec.update(blind_label=lab or "UNPARSED", dropped=d, changed=(b != j["text"].strip()), coder_text=txt, response_model=resp.model, max_tokens=mx, blind_text=b)
        with lock: out.write(json.dumps(rec) + "\n"); out.flush()
    first = todo[:100]; rest = todo[100:]
    with ThreadPoolExecutor(8) as ex: list(ex.map(one, first))
    tot = spend.d["total"] - s0
    if a.phase == "full" and first:
        proj = tot / len(first) * len(todo); print(f"[B6] after {len(first)} calls: spend {tot:.3f}, projection {proj:.2f} vs cap {a.cap}", flush=True)
        if proj > a.cap: print("PROJECTION OVER CAP: stopping", flush=True); return
    with ThreadPoolExecutor(8) as ex: list(ex.map(one, rest))
    print(f"[B6] finished, spend {spend.d['total'] - s0:.3f}{' STOPPED by cap' if stop[0] else ''}", flush=True)
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("--phase", default="full"); ap.add_argument("--cap", type=float, default=3.0); a = ap.parse_args()
    if a.cmd == "run": run(a)
