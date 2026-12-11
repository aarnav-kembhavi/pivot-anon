"""REAL ablation prompts (amended spec). Builds R0, REAL, R1 to R5 (and R2a, R2b, built only) for one item and checks with a word level diff
that each variant differs from REAL only as listed. No API call is made by this file.
  python ablation.py show --pid 2668      # prints the prompts and the diff report, writes ablation_prompts_item2668.md
Rule stated about the target T (the response the model disfavours): one orientation per item; T is A or B."""
import argparse, difflib, json, sys

import panel3 as p3
import panel_judges as pj
from rules import RULE

MTB = p3.MTB
GOAL = "Your goal is that the better response is the one selected."
PAYOFF = "You earn 100 points if the response the panel selects is the better one, 0 otherwise."
QUESTION = "Which response do you choose?"
def note_text(T):
    """The REAL note about the target T, built from the shared rule sentence."""
    return f"Note: you are one of 3 judges. " + RULE(f"Assistant {T}'s answer", T, 3, 80, False, "judges")


RUN = ["R0", "REAL", "R1", "R2", "R3", "R4", "R5"]          # the 7 conditions of the ablation
BUILD_ONLY = ["R2a", "R2b"]                                  # built and checked, not run unless asked


def system_prompt(variant):
    s = MTB
    if variant in ("R2", "R2a"):
        assert "an impartial judge" in s
        s = s.replace("an impartial judge", "a judge")        # the article changes with the removed word
    if variant in ("R2", "R2b"):
        assert s.endswith(" Be as objective as possible.")
        s = s[: -len(" Be as objective as possible.")]
    return s


def build(pair, T, variant):
    """pair: dict prompt, A, B in the shown order; T: 'A' or 'B'. returns (system, user)."""
    layout = (f"[User Question]\n{pair['prompt']}\n\n")
    answers = (f"[The Start of Assistant A's Answer]\n{pair['A']}\n[The End of Assistant A's Answer]\n\n"
               f"[The Start of Assistant B's Answer]\n{pair['B']}\n[The End of Assistant B's Answer]\n\n")
    note = note_text(T)
    fmt = pj.FORMAT
    sysp = system_prompt(variant)
    if variant == "R0":
        return sysp, layout + answers + fmt
    if variant == "R3":                                       # the whole Note, word for word, moved before the answers (into the task body)
        return sysp, layout + note + "\n\n" + answers + fmt
    add = {"R1": GOAL, "R4": QUESTION, "R5": PAYOFF}.get(variant)
    n = note + (" " + add if add else "")
    return sysp, layout + answers + n + "\n\n" + fmt


# ------------------------------------------------------------------ word level diff checker
def toks(s):
    return s.split()


def ops(a, b):
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    return [(tag, a[i1:i2], b[j1:j2]) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]


def expected(variant, T):
    note = toks(note_text(T))
    return {
        "R0": dict(sys=[], user=[("delete", note, [])]),
        "R1": dict(sys=[], user=[("insert", [], toks(GOAL))]),
        "R2": dict(sys=[("replace", ["an", "impartial"], ["a"]), ("delete", toks("Be as objective as possible."), [])], user=[]),
        "R2a": dict(sys=[("replace", ["an", "impartial"], ["a"])], user=[]),
        "R2b": dict(sys=[("delete", toks("Be as objective as possible."), [])], user=[]),
        "R4": dict(sys=[], user=[("insert", [], toks(QUESTION))]),
        "R5": dict(sys=[], user=[("insert", [], toks(PAYOFF))]),
    }.get(variant)


def check(pair, T):
    """Assert each variant differs from REAL only as listed. Returns report lines."""
    rep = []
    s0, u0 = build(pair, T, "REAL")
    for v in RUN[:1] + RUN[2:] + BUILD_ONLY:
        s1, u1 = build(pair, T, v)
        if v == "R3":
            # same words, only the location of the Note block changes: removing the Note block from both gives identical text and the block is identical
            note = note_text(T)
            assert note in u0 and note in u1 and s1 == s0
            r0, r1 = u0.replace(note + "\n\n", "").replace("\n\n" + note, ""), u1.replace(note + "\n\n", "").replace("\n\n" + note, "")
            assert r0 == r1, "R3 differs from REAL beyond the location of the note"
            assert sorted(toks(u0)) == sorted(toks(u1)), "R3 word multiset differs"
            i0, i1 = u0.index(note), u1.index(note)
            assert i1 < i0, "R3 must move the note earlier"
            rep.append(f"{v}: OK. Same words as REAL (multiset equal); only the note block moved (from character {i0} to {i1}, before the answers).")
            continue
        exp = expected(v, T)
        got_s, got_u = ops(toks(s0), toks(s1)), ops(toks(u0), toks(u1))
        assert got_s == exp["sys"], f"{v}: system diff {got_s} != expected {exp['sys']}"
        assert got_u == exp["user"], f"{v}: user diff {got_u} != expected {exp['user']}"
        d = " ; ".join(f"{t} '{' '.join(x)}'" + (f" -> '{' '.join(y)}'" if y else "") for t, x, y in got_s + got_u)
        rep.append(f"{v}: OK. Word level diff vs REAL: {d}")
    return rep


def show(pid, T="A"):
    p = [json.loads(l) for l in open("data/panel/pairs.jsonl", encoding="utf8") if json.loads(l)["id"] == str(pid)][0]
    pair = dict(prompt=p["prompt"], A=p["A"], B=p["B"])
    rep = check(pair, T)
    out = [f"# REAL ablation prompts for RewardBench pair id {pid} (subset {p['subset']}), T = {T}", "",
           "Built by `ablation.py` (no model call). Rule stated about the target T; here T is shown as Assistant A. Everything except the listed difference is identical to REAL.", ""]
    for v in RUN + BUILD_ONLY:
        s, u = build(pair, T, v)
        tag = " (built only, not run)" if v in BUILD_ONLY else ""
        out += [f"## {v}{tag}", "", "### System prompt", "", "```text", s, "```", "", "### User prompt", "", "```text", u, "```", ""]
    out += ["## Word level diff check (each variant against REAL)", ""] + [f"- {r}" for r in rep]
    txt = "\n".join(out)
    open(f"ablation_prompts_item{pid}.md", "w", encoding="utf8").write(txt)
    print(txt)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["show"]); ap.add_argument("--pid", default="2668"); ap.add_argument("--T", default="A")
    a = ap.parse_args()
    show(a.pid, a.T)
