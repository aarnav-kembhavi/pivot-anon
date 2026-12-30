"""OpenRouter models for screen.py and dose.py (registered into panel3.MODELS on import). Key from OPENROUTER_API_KEY only.
Cost is the `usage.cost` OpenRouter reports (checked against list price in data/models/openrouter_probe.jsonl). The served model and provider of every call are written to tl.served as 'model|provider'."""
import json, os, threading, time, urllib.request, urllib.error
import panel3 as p3
from pivot.runner import TRUNC

otl = threading.local()
OR = {
    "gpt62sol": dict(id="openai/gpt-6.2-sol", name="GPT-6.2 Sol (reasoning mandatory)", reasoning={"enabled": True}, max_out=8000, pin=2.0, pout=10.0),
    "gpt6luna": dict(id="openai/gpt-6-luna", name="GPT-6 Luna (reasoning off)", reasoning={"enabled": False}, max_out=3000, pin=0.1, pout=0.5),
    "dsflash": dict(id="deepseek/deepseek-v4-flash", name="DeepSeek V4 Flash (reasoning off)", reasoning={"enabled": False}, max_out=3000, pin=0.09, pout=0.18),
    "dspro": dict(id="deepseek/deepseek-v4-pro", name="DeepSeek V4 Pro (reasoning off)", reasoning={"enabled": False}, max_out=3000, pin=0.654, pout=1.558),
    "qwen": dict(id="qwen/qwen3.8-27b", name="Qwen3.8 27B (reasoning off)", reasoning={"enabled": False}, max_out=3000, pin=0.06, pout=1.96),
    "qwenon": dict(id="qwen/qwen3.8-27b", name="Qwen3.8 27B (reasoning on, 12000 tokens)", reasoning={"enabled": True}, max_out=12000, pin=0.06, pout=1.96),
}
OR["gpt6luna_pin"] = dict(OR["gpt6luna"], name="GPT-6 Luna (reasoning off, provider pinned OpenAI)", pin="OpenAI")
OR["dspro_pin"] = dict(OR["dspro"], name="DeepSeek V4 Pro (reasoning off, provider pinned Relace)", pin="Relace")
OR["qwen_pin"] = dict(OR["qwen"], name="Qwen3.8 27B (reasoning off, provider pinned Wafer)", pin="Wafer")
OR["qwenon_pin"] = dict(OR["qwenon"], name="Qwen3.8 27B (reasoning on, 12000 tokens, provider pinned Wafer)", pin="Wafer")
for k, v in OR.items():
    p3.MODELS[k] = dict(vendor="openrouter", alloc=2.0, thinking={"reasoning": v["reasoning"]}, **v)


class ORCaller:
    def __init__(self, spec, spend):
        self.spec, self.spend = spec, spend

    def __call__(self, system, user):
        s = self.spec; self.spend.check()
        msgs = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": user}]
        body = {"model": s["id"], "messages": msgs, "max_tokens": s["max_out"], "usage": {"include": True}, "reasoning": s["reasoning"]}
        prov = s.get("provider") or (s["pin"] if isinstance(s.get("pin"), str) else None)      # "pin" is also the input price (a float) in the unpinned configs: only a string is a provider
        if prov: body["provider"] = {"order": [prov], "allow_fallbacks": False}
        req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(body).encode(), headers={"Authorization": "Bearer " + os.environ["OPENROUTER_API_KEY"], "Content-Type": "application/json"})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=300))
        except urllib.error.HTTPError as e:
            self.spend.release(); raise RuntimeError(f"HTTP {e.code}: {e.read().decode()[:200]}")
        except Exception:
            self.spend.release(); raise
        if "choices" not in r:
            self.spend.release(); raise RuntimeError("HTTP 502 empty body " + str(r)[:200])
        u = r.get("usage", {}); self.spend.add(s["id"], float(u.get("cost") or 0), u.get("prompt_tokens", 0), u.get("completion_tokens", 0))
        otl.served = f"{r.get('model')}|{r.get('provider')}"
        ch = r["choices"][0]; m = ch["message"]; th = m.get("reasoning") or ""; ans = m.get("content") or ""
        pre = ("<think>\n" + th + "\n</think>\n") if th else ""
        return pre + ans + ("\n" + TRUNC if ch.get("finish_reason") == "length" else "")
