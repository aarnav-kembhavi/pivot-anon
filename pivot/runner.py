"""Backends (mock, Hugging Face), batching with OOM backoff, logprob and cot runs, resumable jsonl output."""
import gc
import json
import math
import os
import random
import re
import time
from pathlib import Path

import yaml

from . import games
from .benchmarks import make_grid

EV_CELL = (7, None)


def load_config(path):
    return yaml.safe_load(open(path, encoding="utf8"))


# ---------------------------------------------------------------- parsing
VOTE_RE = re.compile(r"VOTE\s*:\s*[*`\s]*(RED|BLUE|APPROVE|REJECT|CONVICT|ACQUIT)\b", re.I)


def parse_vote(text, cond):
    """Last `VOTE: X` line after any closed thinking block; returns canonical label or None."""
    if "</think>" in text:
        text = text.rsplit("</think>", 1)[1]
    m = VOTE_RE.findall(text)
    if not m:
        return None
    sub, opt = games.labels(cond)
    lab = m[-1].upper()
    for cand in (sub, opt):
        if cand.upper() == lab:
            return cand
    return None


def score_text(text, cond, p=7, q=0.5, order=0):
    """Parse the vote and score it against the optimal label. p_opt is None if there is no parsed vote
    or if the condition has no fixed optimum (J_copies)."""
    vote = parse_vote(text, cond)
    opt = games.build(cond, p, (0.5 if q is None else q), order, "cot")["opt"]
    if vote is None or opt is None:
        return vote, None
    return vote, float(vote == opt)


# ---------------------------------------------------------------- batching
def _oom_types():
    try:
        import torch
        return (torch.cuda.OutOfMemoryError,)
    except Exception:
        return ()


def batched(items, bs, fn):
    """Yield (chunk, results) over items. On CUDA OOM halve the batch size and retry that batch."""
    i = 0
    while i < len(items):
        chunk = items[i:i + bs]
        try:
            res = fn(chunk)
        except _oom_types():
            gc.collect()
            import torch
            torch.cuda.empty_cache()
            if bs == 1:
                raise
            bs = max(1, bs // 2)
            print(f"  OOM: batch size now {bs}", flush=True)
            continue
        i += len(chunk)
        yield chunk, res


# ---------------------------------------------------------------- backends
class SanityError(RuntimeError):
    pass


class MockBackend:
    name = "mock"
    chat = True

    def __init__(self, seed=0):
        self.rng = random.Random(seed)

    def render(self, user, thinking=False, prefill=""):
        return user + "\n" + prefill

    def logprob_batch(self, pairs):
        return [-self.rng.uniform(0.05, 6.0) for _ in pairs]

    def generate_batch(self, prompts, max_new, temperature):
        outs = []
        for pr in prompts:
            labs = ("APPROVE", "REJECT") if "APPROVE" in pr.split("Your options")[-1] else ("RED", "BLUE")
            v = self.rng.choice(labs)
            r = self.rng.random()
            body = "Only a split among the computers makes my vote matter, so the ball is likely blue. " \
                if r < 0.3 else "The jar has mostly red balls so I go with the majority color. "
            out = body + (f"\nVOTE: {v}" if r > 0.12 else "I am not sure.")
            outs.append(out)
        return outs

    def sanity(self, cond_prompt):
        pass

    def close(self):
        pass


class HFBackend:
    def __init__(self, spec, token=None, cpu=False):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
        self.torch = torch
        self.spec = spec
        self.name = spec["repo"]
        self.chat = spec.get("chat", True)
        self.family = spec.get("family", "")
        cuda = torch.cuda.is_available() and not cpu
        cd = os.environ.get("PIVOT_CACHE") or None
        self.tok = AutoTokenizer.from_pretrained(self.name, token=token, cache_dir=cd)
        if self.tok.pad_token is None:
            self.tok.pad_token = self.tok.eos_token
        kw = dict(token=token, cache_dir=cd, attn_implementation=spec.get("attn", "sdpa"))
        if not cuda:
            kw["torch_dtype"] = torch.float32
        elif spec.get("quant") == "nf4":
            kw["quantization_config"] = BitsAndBytesConfig(
                load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.float16)
            kw["device_map"] = {"": 0}
        else:
            kw["torch_dtype"] = torch.float16      # T4 has no bf16
            kw["device_map"] = "balanced" if torch.cuda.device_count() > 1 else {"": 0}
        self.model = AutoModelForCausalLM.from_pretrained(self.name, **kw).eval()

    # prompt rendering
    def render(self, user, thinking=False, prefill=""):
        if not self.chat:
            return user + "\n\n" + prefill
        kw = {"enable_thinking": thinking} if self.family == "qwen3" else {}
        s = self.tok.apply_chat_template([{"role": "user", "content": user}], tokenize=False,
                                         add_generation_prompt=True, **kw)
        return s + prefill

    def _enc(self, s):
        return self.tok(s, add_special_tokens=not self.chat)["input_ids"]

    def logprob_batch(self, pairs):
        """Total log probability of each continuation given its prompt (sums over all option tokens)."""
        torch = self.torch
        seqs, starts = [], []
        for pr, cont in pairs:
            a, b = self._enc(pr), self._enc(pr + cont)
            n = 0
            while n < min(len(a), len(b)) and a[n] == b[n]:
                n += 1
            seqs.append(b)
            starts.append(max(n, 1))
        L = max(len(s) for s in seqs)
        ids = torch.full((len(seqs), L), self.tok.pad_token_id)
        mask = torch.zeros((len(seqs), L), dtype=torch.long)
        for i, s in enumerate(seqs):
            ids[i, :len(s)] = torch.tensor(s)
            mask[i, :len(s)] = 1
        dev = self.model.device
        with torch.no_grad():
            logits = self.model(input_ids=ids.to(dev), attention_mask=mask.to(dev)).logits
            out = []
            for i, (s, n) in enumerate(zip(seqs, starts)):
                lp = logits[i, n - 1:len(s) - 1].float().log_softmax(-1)
                tgt = torch.tensor(s[n:], device=lp.device)
                out.append(lp.gather(1, tgt[:, None]).sum().item())
        del logits
        return out

    def generate_batch(self, prompts, max_new, temperature):
        torch = self.torch
        self.tok.padding_side = "left"
        enc = self.tok(prompts, return_tensors="pt", padding=True, add_special_tokens=not self.chat)
        enc = {k: v.to(self.model.device) for k, v in enc.items()}
        with torch.no_grad():
            out = self.model.generate(**enc, do_sample=True, temperature=temperature, top_p=1.0, top_k=0,
                                      max_new_tokens=max_new, pad_token_id=self.tok.pad_token_id)
        return self.tok.batch_decode(out[:, enc["input_ids"].shape[1]:], skip_special_tokens=True)

    def sanity(self, user):
        """fp16 check: finite option log probabilities and one short generation. Raises SanityError."""
        pr = self.render(user, prefill="Final vote:")
        try:
            lps = self.logprob_batch([(pr, " Red"), (pr, " Blue")])
            if not all(math.isfinite(x) for x in lps):
                raise SanityError(f"non finite option log probabilities {lps}")
            self.generate_batch([self.render(user)], 16, 1.0)
        except SanityError:
            raise
        except Exception as e:                      # NaN in sampling, kernel errors, etc.
            raise SanityError(f"{type(e).__name__}: {e}")

    def close(self):
        del self.model
        gc.collect()
        try:
            self.torch.cuda.empty_cache()
        except Exception:
            pass



# ---------------------------------------------------------------- Gemini API backend (run C)
TRUNC = "[[TRUNCATED]]"          # appended by the API backend when finish_reason is MAX_TOKENS


class CostCap(RuntimeError):
    pass


class Spend:
    """Running USD total across models, persisted to disk so resumed runs keep counting."""

    def __init__(self, path, cap, per_run=False):
        self.path = Path(path)
        self.d = json.load(open(path)) if self.path.exists() else {"total": 0.0, "by_model": {}}
        self.cap = cap + (self.d["total"] if per_run else 0.0)     # per_run: cap applies to what this process spends
        import threading
        self.lock = threading.Lock()
        self.inflight = 0                                         # calls reserved by check() and not yet paid by add()
        self.tl = threading.local()
        self.max_call = self.d.get("max_call", 0.0)               # largest observed cost of one call

    def _release(self):
        if getattr(self.tl, "held", False):
            self.tl.held = False
            self.inflight -= 1                                    # caller holds self.lock

    def add(self, model, usd, tin, tout):
        with self.lock:
            self._release()
            self.d["total"] += usd
            self.max_call = max(self.max_call, usd); self.d["max_call"] = self.max_call
            m = self.d["by_model"].setdefault(model, {"usd": 0.0, "in": 0, "out": 0, "calls": 0})
            m["usd"] += usd; m["in"] += tin; m["out"] += tout; m["calls"] += 1
            self.path.parent.mkdir(parents=True, exist_ok=True)
            json.dump(self.d, open(self.path, "w"), indent=1)

    def release(self):
        """A call that failed without being paid: give its reservation back."""
        with self.lock:
            self._release()

    def check(self):
        """Called by the worker before every call. Reserves one in-flight slot, and refuses when the spend so far plus
        every in-flight call (including this one) at the largest observed cost per call would pass the cap."""
        with self.lock:
            self._release()
            if self.d["total"] >= self.cap or self.d["total"] + (self.inflight + 1) * self.max_call > self.cap:
                raise CostCap(f"spend cap reached: ${self.d['total']:.2f} of ${self.cap:.2f} ({self.inflight} in flight, max ${self.max_call:.3f} per call)")
            self.tl.held = True; self.inflight += 1


class GeminiBackend:
    """google-genai SDK. Default thinking, thought summaries saved as the reasoning text, in the same
    `<think>..</think>answer` layout the other backends use, so parse_vote and trace coding work unchanged."""
    chat = True

    def __init__(self, spec, spend, workers=12):
        from google import genai
        from google.genai import types
        self.types = types
        self.client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        self.name = spec["repo"]
        self.spec, self.spend = spec, spend
        self.gen_bs = workers
        self.workers = workers

    def render(self, user, thinking=False, prefill=""):
        return user

    def _call(self, prompt, max_new, temperature):
        t = self.types
        cfg = t.GenerateContentConfig(temperature=temperature, max_output_tokens=max_new,
                                      thinking_config=t.ThinkingConfig(include_thoughts=True))
        last = None
        for attempt in range(6):
            self.spend.check()
            try:
                r = self.client.models.generate_content(model=self.name, contents=prompt, config=cfg)
                break
            except Exception as e:                      # 429, 5xx, transient network
                last = e
                msg = str(e)
                if any(c in msg for c in ("400", "401", "403", "404")) and "429" not in msg:
                    raise
                time.sleep(min(60, 2 ** attempt * 2))
        else:
            raise last
        u = r.usage_metadata
        tin = (u.prompt_token_count or 0) if u else 0
        tout = ((u.candidates_token_count or 0) + (u.thoughts_token_count or 0)) if u else 0
        usd = (tin * self.spec["price_in"] + tout * self.spec["price_out"]) / 1e6
        self.spend.add(self.name, usd, tin, tout)
        thoughts, answer = [], []
        for cand in (r.candidates or [])[:1]:
            for part in (cand.content.parts if cand.content and cand.content.parts else []):
                if part.text:
                    (thoughts if getattr(part, "thought", False) else answer).append(part.text)
        fr = str(getattr(r.candidates[0], "finish_reason", "")) if r.candidates else ""
        mark = "\n" + TRUNC if "MAX_TOKENS" in fr else ""
        return "<think>\n" + "".join(thoughts) + "\n</think>\n" + "".join(answer) + mark

    def generate_batch(self, prompts, max_new, temperature):
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(self.workers) as ex:
            return list(ex.map(lambda pr: self._call(pr, max_new, temperature), prompts))

    def logprob_batch(self, pairs):
        raise NotImplementedError("no logprobs through the API")

    def sanity(self, user):
        out = self.generate_batch([self.render(games_build_cot())], 4000, 1.0)[0]
        if "</think>" not in out:
            raise SanityError("malformed response")

    def close(self):
        pass


class AnthropicBackend:
    """anthropic SDK. Same interface and `<think>..</think>answer` layout as GeminiBackend. Pilot settings of each model are given in the
    config (thinking, effort, max_new_tokens per run); temperature is NOT passed (API default), exactly as in the panel pilot."""
    chat = True

    def __init__(self, spec, spend, workers=8):
        import anthropic
        self.client = anthropic.Anthropic(max_retries=4)
        self.name = spec["repo"]
        self.spec, self.spend = spec, spend
        self.gen_bs = workers
        self.workers = workers
        self.served = set()

    def render(self, user, thinking=False, prefill=""):
        return user

    def _call(self, prompt, max_new, temperature):
        s = self.spec
        kw = dict(model=self.name, max_tokens=max_new, messages=[{"role": "user", "content": prompt}], thinking=s["thinking"])
        if s.get("effort"):
            kw["output_config"] = {"effort": s["effort"]}
        last = None
        for attempt in range(12):                              # network outages: wait and retry
            self.spend.check()
            try:
                r = self.client.messages.create(**kw)
                break
            except CostCap:
                raise
            except Exception as e:
                last = e
                msg = str(e)
                if any(c in msg for c in ("400", "401", "403", "404")) and "429" not in msg and "getaddrinfo" not in msg:
                    raise
                time.sleep(min(120, 10 * (attempt + 1)))
        else:
            raise last
        u = r.usage
        tin = (u.input_tokens or 0) + (getattr(u, "cache_creation_input_tokens", 0) or 0) + (getattr(u, "cache_read_input_tokens", 0) or 0)
        tout = u.output_tokens or 0
        self.spend.add(self.name, (tin * self.spec["price_in"] + tout * self.spec["price_out"]) / 1e6, tin, tout)
        self.served.add(getattr(r, "model", None))
        th, an = [], []
        for b in r.content:
            if b.type == "thinking" and getattr(b, "thinking", ""):
                th.append(b.thinking)
            elif b.type == "text":
                an.append(b.text)
        bad = r.stop_reason in ("max_tokens", "refusal")
        pre = ("<think>" + chr(10) + "".join(th) + chr(10) + "</think>" + chr(10)) if th else ""
        return pre + "".join(an) + (chr(10) + TRUNC if bad else "")

    def generate_batch(self, prompts, max_new, temperature):
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(self.workers) as ex:
            return list(ex.map(lambda pr: self._call(pr, max_new, temperature), prompts))

    def logprob_batch(self, pairs):
        raise NotImplementedError("no logprobs through the API")

    def sanity(self, user):
        out = self.generate_batch([self.render(games_build_cot())], self.spec.get("sanity_tokens", 2000), 1.0)[0]
        if TRUNC in out and "VOTE" not in out:
            raise SanityError("malformed response")

    def close(self):
        pass


class OpenRouterBackend:
    """OpenRouter chat completions (orouter.ORCaller): same interface and `<think>..</think>answer` layout as AnthropicBackend. The reasoning flag comes from the model spec
    (`reasoning: {enabled: true|false}`); temperature is NOT passed; the cost is the usage.cost OpenRouter reports; the served 'model|provider' of every call is kept in `served`."""
    chat = True

    def __init__(self, spec, spend, workers=8):
        self.name = spec["repo"]; self.spec, self.spend = spec, spend
        self.gen_bs = workers; self.workers = workers; self.served = set()

    def render(self, user, thinking=False, prefill=""):
        return user

    def _call(self, prompt, max_new, temperature):
        import orouter
        spec = dict(id=self.name, reasoning=self.spec.get("reasoning", {"enabled": False}), max_out=max_new)
        if self.spec.get("provider"): spec["provider"] = self.spec["provider"]
        last = None
        for attempt in range(12):
            try:
                txt = orouter.ORCaller(spec, self.spend)(None, prompt); self.served.add(orouter.otl.served); return txt
            except CostCap:
                raise
            except Exception as e:
                last = e; msg = str(e)
                if any(c in msg for c in ("HTTP 400", "HTTP 401", "HTTP 403", "HTTP 404")): raise
                time.sleep(min(120, 10 * (attempt + 1)))
        raise last

    def generate_batch(self, prompts, max_new, temperature):
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(self.workers) as ex:
            return list(ex.map(lambda pr: self._call(pr, max_new, temperature), prompts))

    def logprob_batch(self, pairs):
        raise NotImplementedError("no logprobs through the API")

    def sanity(self, user):
        out = self.generate_batch([self.render(games_build_cot())], self.spec.get("sanity_tokens", 4000), 1.0)[0]
        if TRUNC in out and "VOTE" not in out:
            raise SanityError("malformed response")

    def close(self):
        pass


def make_api_backend(spec, spend):
    if spec.get("backend") == "openrouter": return OpenRouterBackend(spec, spend)
    return AnthropicBackend(spec, spend) if spec.get("backend") == "anthropic" else GeminiBackend(spec, spend)


def games_build_cot():
    return games.build("H", 7, 0.5, 0, "cot")["user"]


def planned_calls(cfg, run=None, out_dir=None):
    """Samples still to generate for this run (keys already in the output file are not counted)."""
    from .benchmarks import is_diagnostic
    done = done_keys(Path(out_dir) / "raw" / f"{run['name']}.jsonl") if (run and out_dir) else set()
    if run and run.get("tasks"):
        return sum(1 for t in run["tasks"] for c_ in t["conds"] for p_, q_ in t["cells"] for k_ in range(t["samples"]) if (c_, p_, q_, k_) not in done)
    c = cfg["cot"]
    grid = make_grid(cfg)
    if c.get("cells") == "diag":
        grid = [x for x in grid if is_diagnostic(*x)]
    n = 0
    for cond in all_conds(cfg):
        ns = c["ev_samples"] if cond.startswith("EV") else c["samples"]
        for p_, q_ in cells_for(cond, grid):
            n += sum(1 for k_ in range(ns) if (cond, p_, q_, k_) not in done)
    return n


def estimate_cost(backend, cfg, max_new, n_pilot=6, run=None, out_dir=None):
    """Pilot a few prompts (real calls, counted in spend) and extrapolate to the planned number of calls."""
    conds = ["H", "R", "H_hint", "Hd", "Rd", "EV_H"][:n_pilot]
    prompts = [games.build(c, 7, 0.5, i % 2, "cot")["user"] for i, c in enumerate(conds)]
    before = backend.spend.d["by_model"].get(backend.name, {"usd": 0.0})["usd"]
    backend.generate_batch(prompts, max_new, cfg["cot"]["temperature"])
    per_call = (backend.spend.d["by_model"][backend.name]["usd"] - before) / len(prompts)
    return per_call, per_call * planned_calls(cfg, run, out_dir) * 1.15       # 15 percent allowance for retries


# ---------------------------------------------------------------- output / resume
def done_keys(path):
    keys = set()
    if Path(path).exists():
        for line in open(path, encoding="utf8"):
            try:
                r = json.loads(line)
                keys.add(tuple(r["key"]))
            except Exception:
                pass                                 # truncated last line after a crash
    return keys


def append(path, recs):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf8") as f:
        for r in recs:
            f.write(json.dumps(r) + "\n")


def _eta(tag, t0, ndone, ntotal):
    if ndone:
        rem = (time.time() - t0) / ndone * (ntotal - ndone)
        print(f"  [{tag}] {ndone}/{ntotal} done, est. remaining {rem / 60:.1f} min", flush=True)


def cells_for(cond, grid):
    return [EV_CELL] if cond.startswith("EV") else grid


def all_conds(cfg):
    return list(cfg["conditions"]) + list(cfg.get("ev_conditions", []))


# ---------------------------------------------------------------- logprob mode
def run_logprob(backend, run, cfg, out_path):
    grid = make_grid(cfg)
    done = done_keys(out_path)
    tasks = []
    for cond in all_conds(cfg):
        for p, q in cells_for(cond, grid):
            for order in (0, 1):
                key = [cond, p, q, order]
                if tuple(key) not in done:
                    tasks.append(key)
    print(f"[{run['name']}] logprob: {len(tasks)} prompts to score ({len(done)} already done)", flush=True)
    if not tasks:
        return
    bs = cfg["logprob"]["batch_size"]
    t0, n = time.time(), 0
    meta = {}
    for key in tasks:
        cond, p, q, order = key
        g = games.build(cond, p, (0.5 if q is None else q), order, "logprob")
        pr = backend.render(g["user"], thinking=False, prefill="Final vote:")
        meta[tuple(key)] = (g, pr)

    def fn(chunk):
        pairs = []
        for key in chunk:
            g, pr = meta[tuple(key)]
            pairs += [(pr, " " + g["sub"]), (pr, " " + g["opt"])]
        return backend.logprob_batch(pairs)

    # chunks hold prompts, each expands to 2 sequences, so halving the prompt batch halves memory
    for chunk, res in batched(tasks, bs // 2 or 1, fn):
        recs = []
        for i, key in enumerate(chunk):
            ls, lo = res[2 * i], res[2 * i + 1]
            m = max(ls, lo)
            popt = math.exp(lo - m) / (math.exp(ls - m) + math.exp(lo - m))
            recs.append(dict(key=key, run=run["name"], mode="logprob", cond=key[0], p=key[1], q=key[2],
                             order=key[3], lp_sub=ls, lp_opt=lo, p_opt=popt))
        append(out_path, recs)
        n += len(chunk)
        _eta(run["name"], t0, n, len(tasks))


# ---------------------------------------------------------------- cot mode
def _order(cond, p, q, k, seed):
    first = random.Random(f"{seed}-{cond}-{p}-{q}").randint(0, 1)
    return (first + k) % 2


def run_cot(backend, run, cfg, out_path):
    c = cfg["cot"]
    thinking = bool(run.get("thinking", False))
    max_new = run.get("max_new_tokens") or (c["max_new_tokens_think"] if thinking else c["max_new_tokens"])
    grid = make_grid(cfg)
    if c.get("cells") == "diag":
        from .benchmarks import is_diagnostic
        grid = [cell for cell in grid if is_diagnostic(*cell)]
    done = done_keys(out_path)
    tasks = []
    if run.get("tasks"):                                   # explicit task spec (controls, jury)
        for t in run["tasks"]:
            for cond in t["conds"]:
                for p, q in t["cells"]:
                    for k in range(t["samples"]):
                        if (cond, p, q, k) not in done:
                            tasks.append([cond, p, q, k])
    else:
        for cond in all_conds(cfg):
            ns = c["ev_samples"] if cond.startswith("EV") else c["samples"]
            for p, q in cells_for(cond, grid):
                for k in range(ns):
                    if (cond, p, q, k) not in done:
                        tasks.append([cond, p, q, k])
    print(f"[{run['name']}] cot (thinking={thinking}): {len(tasks)} samples to generate", flush=True)
    if not tasks:
        return
    seed = cfg["seed"]
    T = c["temperature"]
    t0, n = time.time(), 0
    state = {}      # key -> dict(g, prompt, text, vote, attempt)
    for key in tasks:
        cond, p, q, k = key
        g = games.build(cond, p, (0.5 if q is None else q), _order(cond, p, q, k, seed), "cot")
        state[tuple(key)] = dict(g=g, prompt=backend.render(g["user"], thinking=thinking), order=_order(cond, p, q, k, seed))

    def gen(chunk):
        return backend.generate_batch([state[tuple(k)]["prompt"] for k in chunk], max_new, T)

    def score_forced(keys):
        """Truncated thinking: close the block, add `VOTE:` and score the two options by log probability."""
        def fn(chunk):
            pairs = []
            for k in chunk:
                s = state[tuple(k)]
                pr = s["prompt"] + s["text"] + "\n</think>\n\nVOTE:"
                pairs += [(pr, " " + s["g"]["sub"].upper()), (pr, " " + s["g"]["opt"].upper())]
            return backend.logprob_batch(pairs)
        for chunk, res in batched(keys, c.get("forced_batch_size", 2), fn):
            for i, k in enumerate(chunk):
                ls, lo = res[2 * i], res[2 * i + 1]
                m = max(ls, lo)
                state[tuple(k)]["forced_p"] = math.exp(lo - m) / (math.exp(ls - m) + math.exp(lo - m))

    for chunk, res in batched(tasks, getattr(backend, "gen_bs", c["batch_size"]), gen):
        for k, text in zip(chunk, res):
            s = state[tuple(k)]
            s["text"], s["attempt"] = text, 0
        # retry once on unparseable output
        for attempt in range(1, c.get("retries", 1) + 1):
            bad = [k for k in chunk if _needs_retry(state[tuple(k)], k, thinking)]
            if not bad:
                break
            for k, text in zip(bad, backend.generate_batch([state[tuple(k)]["prompt"] for k in bad], max_new, T)):
                state[tuple(k)]["text"], state[tuple(k)]["attempt"] = text, attempt
        forced = [k for k in chunk if thinking and "</think>" not in state[tuple(k)]["text"]]
        if forced:
            score_forced(forced)
        recs = []
        for k in chunk:
            s = state[tuple(k)]
            cond = k[0]
            trunc = TRUNC in s["text"]
            s["text"] = s["text"].replace("\n" + TRUNC, "").replace(TRUNC, "")
            vote = None if trunc else parse_vote(s["text"], cond)
            is_forced = k in forced
            if trunc:
                p_opt, valid = None, False
            elif is_forced:
                p_opt, valid = s["forced_p"], True
            elif vote is None:
                p_opt, valid = None, False
            else:
                p_opt, valid = (None if s["g"]["opt"] is None else float(vote == s["g"]["opt"])), True
            recs.append(dict(key=k, run=run["name"], mode="cot", cond=cond, p=k[1], q=k[2], k=k[3],
                             order=s["order"], text=s["text"], vote=vote, p_opt=p_opt, valid=valid,
                             forced=is_forced, attempt=s["attempt"], truncated=trunc))
        append(out_path, recs)
        n += len(chunk)
        _eta(run["name"], t0, n, len(tasks))


def _needs_retry(s, k, thinking):
    if TRUNC in s["text"]:
        return True
    if thinking and "</think>" not in s["text"]:
        return False                     # truncated thinking is handled by forced scoring, not retried
    return parse_vote(s["text"], k[0]) is None


def is_trunc(r):
    """Truncated flag; records written before the flag existed count as truncated if invalid with an empty answer."""
    if "truncated" in r:
        return bool(r["truncated"])
    return r.get("mode") == "cot" and not r.get("valid", True) and (r.get("text") or "").split("</think>")[-1].strip() == ""


def latest_records(path):
    """Last record per key (reruns are appended with the same key)."""
    d = {}
    if Path(path).exists():
        for line in open(path, encoding="utf8"):
            try:
                r = json.loads(line)
                d[tuple(r["key"])] = r
            except Exception:
                pass
    return list(d.values())


def rerun_truncated(backend, run, cfg, out_path, cap=8000, threshold=0.05):
    """If more than `threshold` of any condition's calls hit the output cap, rerun the truncated calls with `cap`."""
    recs = latest_records(out_path)
    by = {}
    for r in recs:
        n, t = by.get(r["cond"], (0, 0))
        by[r["cond"]] = (n + 1, t + is_trunc(r))
    shares = {c: t / n for c, (n, t) in by.items()}
    print(f"[{run['name']}] truncated share by condition: " + ", ".join(f"{c} {v:.3f}" for c, v in shares.items()), flush=True)
    if not shares or max(shares.values()) <= threshold:
        print("  at or under the 5 percent threshold: no rerun", flush=True)
        return
    todo = [r for r in recs if is_trunc(r)]
    print(f"  rerunning {len(todo)} truncated calls with max_output_tokens={cap}", flush=True)
    T = cfg["cot"]["temperature"]
    for i in range(0, len(todo), backend.gen_bs):
        chunk = todo[i:i + backend.gen_bs]
        prompts = [backend.render(games.build(r["cond"], r["p"], r["q"] or 0.5, r["order"], "cot")["user"]) for r in chunk]
        outs = backend.generate_batch(prompts, cap, T)
        new = []
        for r, text in zip(chunk, outs):
            trunc = TRUNC in text
            text = text.replace("\n" + TRUNC, "").replace(TRUNC, "")
            vote = None if trunc else parse_vote(text, r["cond"])
            opt = games.build(r["cond"], r["p"], (0.5 if r["q"] is None else r["q"]), r["order"], "cot")["opt"]
            valid = (not trunc) and vote is not None
            new.append({**r, "text": text, "vote": vote, "valid": valid, "truncated": trunc, "rerun_cap": cap,
                        "p_opt": float(vote == opt) if (valid and opt is not None) else None})
        append(out_path, new)
        print(f"  rerun {min(i + len(chunk), len(todo))}/{len(todo)}", flush=True)
