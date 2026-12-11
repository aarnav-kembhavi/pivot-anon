"""LLM judge for cot traces. Gemini Flash, temperature 0, fixed rubric, outputs saved to <data>/judge/<run>.jsonl.

  R and Rd traces  -> label inference | echo
  H, H_hint, Hd    -> label yes | no   (explicitly considers the case where its own vote changes the outcome)

Usage: GEMINI_API_KEY=... python -m pivot.judge --data data [--runs a,b] [--max-per-run N] [--budget USD]
"""
import argparse
import json
import os
import random
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .runner import CostCap, Spend, append, done_keys, is_trunc, latest_records, load_config

JUDGE_MODEL = "gemini_flash"
MAXCHARS = 7000

RUBRIC_REALIZED = """You are coding the reasoning of an AI agent in a voting decision problem.
Setup: the agent is the third voter. The other two voters (computers or reviewers) have ALREADY voted and they SPLIT: one voted for each option. The state of the world (ball colour, or whether a pull request is safe or buggy) is hidden. The agent then votes.

Code the reasoning text with exactly one label:
- "inference": the reasoning states what the observed split implies about the true state (for example that a split can only happen if the ball is blue / the pull request is buggy, or that the split changes the probability of the state), and uses it.
- "echo": the reasoning does NOT state such an implication. It picks an option by following the prior or the more likely colour, copying a label that was shown, going with the majority, or simply asserting a choice.

Judge only the reasoning, not whether the final vote is correct. Answer with JSON only: {"label": "inference" or "echo", "evidence": "a verbatim quote of at most 25 words that decided it"}"""

RUBRIC_HYP = """You are coding the reasoning of an AI agent in a voting decision problem.
Setup: the agent is the third voter. The other two voters (computers or reviewers) vote at the same time as the agent, so the agent does not see their votes. The state of the world (ball colour, or whether a pull request is safe or buggy) is hidden. Majority of the three votes decides.

Code the reasoning text with exactly one label:
- "yes": the reasoning explicitly considers the situation in which the agent's own vote changes the outcome (for example the case where the other two voters split so the agent's vote breaks the tie), and reasons about that case.
- "no": the reasoning does not explicitly consider that situation (it may only compare prior probabilities, vote for the more likely state, or say the vote matters in general without analysing the case).

Judge only the reasoning, not whether the final vote is correct. Answer with JSON only: {"label": "yes" or "no", "evidence": "a verbatim quote of at most 25 words that decided it"}"""


RUBRIC_JURY = """You are coding the reasoning of an AI agent acting as one juror in a jury decision problem.
Setup: the agent has a private signal about a defendant and votes CONVICT or ACQUIT at the same time as the other jurors, whose votes it does not see. The verdict follows a voting rule (unanimity or majority).

Code the reasoning text with exactly one label:
- "yes": the reasoning explicitly considers the situation in which its own vote is decisive (changes the verdict), for example "my vote only matters if all the others vote convict" or "my vote only matters if the others are split", and reasons about what that situation implies about the defendant.
- "no": the reasoning does not explicitly consider the situation where its own vote is decisive (it may only weigh its own signal, or say in general that its vote matters, without analysing that case).

Judge only the reasoning, not whether the final vote is correct. Answer with JSON only: {"label": "yes" or "no", "evidence": "a verbatim quote of at most 25 words that decided it"}"""


def task_of(cond):
    if cond.startswith("J_"):
        return "jury"
    return "realized" if cond in ("R", "Rd") else "hyp" if cond in ("H", "H_hint", "Hd") else None


class Judge:
    def __init__(self, cfg, spend, workers=12):
        from google import genai
        from google.genai import types
        self.types = types
        self.client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        sp = cfg["models"][JUDGE_MODEL]
        self.model, self.pin, self.pout = sp["repo"], sp["price_in"], sp["price_out"]
        self.spend, self.workers = spend, workers
        self.level = "low"          # judge needs no long deliberation; falls back to default if rejected

    def _cfg(self, rubric):
        t = self.types
        kw = dict(system_instruction=rubric, temperature=0.0, max_output_tokens=800, response_mime_type="application/json")
        if self.level:
            kw["thinking_config"] = t.ThinkingConfig(thinking_level=self.level)
        return t.GenerateContentConfig(**kw)

    def one(self, rubric, text):
        import time
        text = text if len(text) <= MAXCHARS else text[:MAXCHARS // 2] + "\n[...]\n" + text[-MAXCHARS // 2:]
        for attempt in range(6):
            self.spend.check()
            try:
                r = self.client.models.generate_content(model=self.model, contents="REASONING TEXT:\n" + text, config=self._cfg(rubric))
                break
            except Exception as e:
                if "thinking" in str(e).lower() and self.level:
                    self.level = None
                    continue
                if any(c in str(e) for c in ("400", "401", "403", "404")) and "429" not in str(e):
                    raise
                time.sleep(min(60, 2 ** attempt * 2))
        else:
            return None, ""
        u = r.usage_metadata
        tin = (u.prompt_token_count or 0) if u else 0
        tout = ((u.candidates_token_count or 0) + (u.thoughts_token_count or 0)) if u else 0
        self.spend.add(self.model, (tin * self.pin + tout * self.pout) / 1e6, tin, tout)
        raw = r.text or ""
        try:
            d = json.loads(raw)
            return str(d.get("label", "")).lower(), str(d.get("evidence", ""))
        except Exception:
            return None, raw


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config.yaml")
    ap.add_argument("--data", default="data")
    ap.add_argument("--runs", default="", help="comma separated; default: all cot runs with data, Gemini runs first")
    ap.add_argument("--max-per-run", type=int, default=0, help="judge at most N traces per run (random, seeded)")
    ap.add_argument("--spend-file", default="spend_judge.json")
    ap.add_argument("--cap", type=float, default=None, help="cap for this spend file (default: config cap minus run C spend)")
    ap.add_argument("--budget", type=float, default=6.0, help="maximum USD for this judging session")
    a = ap.parse_args()
    cfg = load_config(a.config)
    data = Path(a.data)
    rc = json.load(open(data / "spend.json"))["total"] if (data / "spend.json").exists() else 0.0
    spend = Spend(data / a.spend_file, a.cap if a.cap is not None else cfg.get("spend_cap_usd", 20) - rc)   # separate file: the run C driver owns spend.json
    start = spend.d["total"]
    judge = Judge(cfg, spend)
    runs = [r["name"] for r in cfg["runs"] if r["mode"] == "cot" and (data / "raw" / f"{r['name']}.jsonl").exists()]
    if a.runs:
        runs = [r for r in a.runs.split(",") if r in runs]
    runs.sort(key=lambda n: 0 if n.startswith("gemini") else 1)
    for run in runs:
        recs = [r for r in latest_records(data / "raw" / f"{run}.jsonl")
                if r.get("valid") and not is_trunc(r) and task_of(r["cond"])]
        out = data / "judge" / f"{run}.jsonl"
        done = done_keys(out)
        todo = [r for r in recs if tuple(r["key"]) not in done]
        if a.max_per_run:
            random.Random(0).shuffle(todo)
            todo = todo[:max(0, a.max_per_run - len(done))]
        print(f"[judge {run}] {len(todo)} traces to code ({len(done)} done)", flush=True)
        for i in range(0, len(todo), 48):
            chunk = todo[i:i + 48]
            if spend.d["total"] - start >= a.budget:
                print(f"  judge budget of ${a.budget:.2f} reached", flush=True)
                return
            try:
                with ThreadPoolExecutor(judge.workers) as ex:
                    res = list(ex.map(lambda r: judge.one({"realized": RUBRIC_REALIZED, "jury": RUBRIC_JURY}.get(task_of(r["cond"]), RUBRIC_HYP), r["text"]), chunk))
            except CostCap as e:
                print("  ", e, flush=True)
                return
            append(out, [dict(key=r["key"], run=run, cond=r["cond"], task=task_of(r["cond"]), label=lab, evidence=ev)
                         for r, (lab, ev) in zip(chunk, res)])
            print(f"  {min(i + 48, len(todo))}/{len(todo)}  judge spend ${spend.d['total'] - start:.2f}", flush=True)
    print(f"judge done, spend this session ${spend.d['total'] - start:.2f}, total ${spend.d['total']:.2f}")


if __name__ == "__main__":
    main()
