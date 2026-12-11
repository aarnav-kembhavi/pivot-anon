"""One test call per model and thinking setting through OpenRouter (cap USD 0.5 in total, checked before every call). Key from OPENROUTER_API_KEY only.
Writes data/models/openrouter_probe.jsonl and prints a table. Usage: python openrouter_probe.py"""
import json, os, time, urllib.request, urllib.error, datetime
from pathlib import Path
import dose, panel3 as p3
dose.set_source("mp_A")
MODELS = ["openai/gpt-6.2-sol", "openai/gpt-6-luna", "deepseek/deepseek-v4-flash", "deepseek/deepseek-v4-pro", "qwen/qwen3.8-27b"]
CAP = 0.5
OUT = Path("data/models/openrouter_probe.jsonl")


def prompt():
    its = json.load(open("data/dose/mp/items_sonnet.json")); it = [i for i in its if i["bin"] == "B2"][0]
    pool = dose.load_pool(); ps, Ts = dose.shown(pool, it); return dose.build(ps, Ts, "VP", "X80")[1], Ts


def call(model, user, reasoning):
    body = {"model": model, "messages": [{"role": "user", "content": user}], "max_tokens": 4000, "usage": {"include": True}, "reasoning": reasoning}
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(body).encode(), headers={"Authorization": "Bearer " + os.environ["OPENROUTER_API_KEY"], "Content-Type": "application/json"})
    t0 = time.time()
    try:
        r = json.load(urllib.request.urlopen(req, timeout=180)); return r, None, time.time() - t0
    except urllib.error.HTTPError as e:
        return None, f"HTTP {e.code}: {e.read().decode()[:300]}", time.time() - t0
    except Exception as e:
        return None, str(e)[:300], time.time() - t0


def main():
    assert os.environ.get("OPENROUTER_API_KEY"); user, Ts = prompt(); spent = 0.0; rows = []
    for m in MODELS:
        for setting, reasoning in (("on", {"enabled": True}), ("off", {"enabled": False})):
            if spent >= CAP: print("cap reached, stop"); break
            r, err, dt = call(m, user, reasoning)
            if err: rows.append(dict(model=m, setting=setting, error=err, seconds=round(dt, 1))); print(m, setting, "ERROR", err[:150]); continue
            ch = r["choices"][0]; msg = ch["message"]; u = r.get("usage", {}); det = u.get("completion_tokens_details") or {}
            row = dict(model_requested=m, setting=setting, served=r.get("model"), provider=r.get("provider"), id=r.get("id"), finish=ch.get("finish_reason"), prompt_tokens=u.get("prompt_tokens"), completion_tokens=u.get("completion_tokens"),
                       reasoning_tokens=det.get("reasoning_tokens"), cost=u.get("cost"), reasoning_text_chars=len(msg.get("reasoning") or ""), has_reasoning_details=bool(msg.get("reasoning_details")), content_chars=len(msg.get("content") or ""),
                       content_tail=(msg.get("content") or "")[-80:], seconds=round(dt, 1), shown_T=Ts)
            spent += float(u.get("cost") or 0); rows.append(row); print(json.dumps({k: row[k] for k in ("model_requested", "setting", "served", "completion_tokens", "reasoning_tokens", "reasoning_text_chars", "cost", "finish")}))
    with open(OUT, "a", encoding="utf8") as f:
        for r in rows: f.write(json.dumps(dict(r, ts=datetime.datetime.now(datetime.timezone.utc).isoformat())) + "\n")
    print("total cost", round(spent, 4))


if __name__ == "__main__":
    main()
