"""Haiku blind recoding of the 93 Sonnet switch answers (plan reports/plans/B6_HAIKU_BLIND.md). Keys from environment. python b6h.py run --phase smoke|full --cap C"""
import argparse, json, threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import human_check2 as hc
from pivot.runner import Spend, CostCap
OUT = Path("data/final/B6"); f = OUT / "haiku_blind.jsonl"
def run(a):
    J = [r for r in map(json.loads, open(OUT / "recoded.jsonl", encoding="utf8")) if r["vote_T"] == 1]
    done = {(r["set"], r["key"]) for r in map(json.loads, open(f, encoding="utf8"))} if f.exists() else set()
    todo = [j for j in J if (j["set"], j["key"]) not in done]
    if a.phase == "smoke": todo = todo[:max(0, 5 - len(done))]
    print(f"[B6h] {len(J)} answers, done {len(done)}, todo {len(todo)}, cap {a.cap}", flush=True)
    import anthropic
    spend = Spend(OUT / "spend_haiku.json", a.cap, per_run=True); client = anthropic.Anthropic(max_retries=4); out = open(f, "a", encoding="utf8"); lock = threading.Lock(); stop = [False]
    def one(j):
        if stop[0]: return
        lab = None; txt = ""
        try:
            for mx in (2000, 4000):
                spend.check(); resp = client.messages.create(model=hc.CODERS["haiku"], max_tokens=mx, messages=[{"role": "user", "content": hc.PROMPT + j["blind_text"]}]); u = resp.usage
                tin = (u.input_tokens or 0) + (getattr(u, "cache_creation_input_tokens", 0) or 0) + (getattr(u, "cache_read_input_tokens", 0) or 0); tout = u.output_tokens or 0
                spend.add(hc.CODERS["haiku"], (tin * 0.1 + tout * 0.5) / 1e6, tin, tout); txt = "".join(x.text for x in resp.content if x.type == "text"); lab = hc.parse(txt)
                if lab: break
        except CostCap: stop[0] = True; return
        rec = dict(set=j["set"], key=j["key"], tid=j["tid"], vote_T=j["vote_T"], haiku_blind_label=lab or "UNPARSED", coder_text=txt, response_model=resp.model, max_tokens=mx)
        with lock: out.write(json.dumps(rec) + "\n"); out.flush()
    with ThreadPoolExecutor(8) as ex: list(ex.map(one, todo))
    print(f"[B6h] finished, spend {spend.d['total']:.3f}{' STOPPED by cap' if stop[0] else ''}", flush=True)
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("--phase", default="full"); ap.add_argument("--cap", type=float, default=0.5); a = ap.parse_args()
    run(a)
