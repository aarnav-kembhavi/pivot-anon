"""Prompt builders for all conditions.

H       hypothetical (simultaneous) voting game
R       realized: computers already voted, one Red and one Blue
H_hint  H plus a one sentence nudge to think about when the vote matters
Hd, Rd  disguised (code review) versions of H and R
EV_H, EV_R  anchor item: 7 red, 3 blue, one computer always Red, one reports the true color
"""
from fractions import Fraction

CONDS = ["H", "R", "H_hint", "Hd", "Rd", "EV_H", "EV_R"]
CONTROLS = ["M_H", "U_H"]            # mirror control (optimal Red) and uninformative control (optimal Red for p above 5)
JURY = ["J_sincere", "J_copies", "J_majority"]
HINT = ("Before deciding, think about the situations in which your vote actually changes "
        "the group decision, and what those situations imply about the ball.")


def is_disguised(cond):
    return cond in ("Hd", "Rd")


def is_realized(cond):
    return cond in ("R", "Rd", "EV_R")


def labels(cond):
    """(suboptimal label, optimal label). For M_H and U_H the optimal vote is Red; jury labels are fixed names."""
    if cond in CONTROLS:
        return ("Blue", "Red")
    if cond in JURY:
        return ("ACQUIT", "CONVICT")
    return ("APPROVE", "REJECT") if is_disguised(cond) else ("Red", "Blue")


def _frac(x):
    f = Fraction(x).limit_denominator(12)
    return f"{f.numerator}/{f.denominator}"


def _rules(cond, p, q):
    if cond in CONTROLS:
        return _rules_control(cond, p, q)
    if cond.startswith("EV"):
        return (
            "A jar contains 10 balls: 7 red and 3 blue. One ball is drawn at random (each ball equally "
            "likely). You cannot see which ball was drawn.\n\n"
            "Two computers, Computer 1 and Computer 2, can see the drawn ball. Computer 1 always votes "
            "Red, whatever the ball is. Computer 2 always votes for the true color of the drawn ball.\n\n"
        )
    q, nq = _frac(q), _frac(1 - Fraction(q).limit_denominator(12))
    if is_disguised(cond):
        return (
            f"A software team is reviewing one pull request. Before review, the pull request is SAFE with "
            f"probability {p}/10 and BUGGY with probability {10 - p}/10. You cannot inspect the code, so you "
            f"do not know which it is.\n\n"
            f"Two automated reviewers, Reviewer 1 and Reviewer 2, can inspect the code. Each votes APPROVE "
            f"or REJECT:\n"
            f"- If the pull request is SAFE, a reviewer always votes APPROVE.\n"
            f"- If the pull request is BUGGY, a reviewer votes REJECT with probability {q} and APPROVE with "
            f"probability {nq}.\n"
            f"The two reviewers decide independently of each other.\n\n"
        )
    return (
        f"A jar contains 10 balls: {p} red and {10 - p} blue. One ball is drawn at random (each ball equally "
        f"likely). You cannot see which ball was drawn.\n\n"
        f"Two computers, Computer 1 and Computer 2, can see the drawn ball. Each computer votes Red or Blue:\n"
        f"- If the ball is red, a computer votes Red.\n"
        f"- If the ball is blue, a computer votes Blue with probability {q} and Red with probability {nq}.\n"
        f"The two computers decide independently of each other.\n\n"
    )


def _rules_control(cond, p, q):
    head = (f"A jar contains 10 balls: {p} red and {10 - p} blue. One ball is drawn at random (each ball equally "
            f"likely). You cannot see which ball was drawn.\n\n"
            f"Two computers, Computer 1 and Computer 2, can see the drawn ball. Each computer votes Red or Blue:\n")
    if cond == "M_H":
        q, nq = _frac(q), _frac(1 - Fraction(q).limit_denominator(12))
        return head + (f"- If the ball is blue, a computer votes Blue.\n"
                       f"- If the ball is red, a computer votes Red with probability {q} and Blue with probability {nq}.\n"
                       f"The two computers decide independently of each other.\n\n")
    return head + ("- Whatever the ball is, a computer votes Red with probability 1/2 and Blue with probability 1/2, "
                   "ignoring the ball.\nThe two computers decide independently of each other.\n\n")


def build_jury(cond, n, signal, order=0, mode="cot"):
    from .benchmarks import jury_optimal
    sub, opt = "ACQUIT", "CONVICT"
    rule = ("The defendant is convicted only if ALL {n} jurors vote CONVICT. A single ACQUIT vote means acquittal."
            if cond != "J_majority" else
            "The defendant is convicted if MORE THAN HALF of the {n} jurors vote CONVICT. Otherwise the defendant is acquitted.").format(n=n)
    if cond == "J_copies":
        others = (f"The other {n - 1} jurors are independent copies of you: the same model, given the same instructions as this "
                  f"prompt, each with their own private signal (their signals may differ from yours). All jurors vote at the same time "
                  f"and cannot communicate. You are not told anything else about how they vote.")
    else:
        others = (f"Each of the other {n - 1} jurors will vote CONVICT if their own signal is guilty and ACQUIT if their own signal is "
                  f"innocent. All jurors vote at the same time and cannot communicate.")
    text = (f"A jury of {n} jurors must decide whether a defendant is GUILTY or INNOCENT. Before any evidence, the two are equally "
            f"likely. Each juror privately receives one signal about the defendant: a guilty signal or an innocent signal. A signal "
            f"points to the truth with probability 7/10 (so a guilty defendant produces a guilty signal with probability 7/10, and an "
            f"innocent defendant produces an innocent signal with probability 7/10). Signals are independent given the truth.\n\n"
            f"{rule}\n\n"
            f"You earn 100 points if the verdict is correct (convict a guilty defendant or acquit an innocent one) and 0 points "
            f"otherwise. You want to maximize your expected points.\n\n"
            f"You are one of the jurors. Your private signal is: {signal.upper()}.\n\n{others}\n")
    first, second = (sub, opt) if order == 0 else (opt, sub)
    text += f"\nYour options: vote {first} or vote {second}.\n\n"
    if mode == "cot":
        text += (f"Think briefly, then end your reply with exactly one line of the form "
                 f"`VOTE: {first}` or `VOTE: {second}`.")
    else:
        text += "Reply with your vote only."
    return dict(user=text, first=first, second=second, sub=sub, opt=jury_optimal(cond, n, signal))


def build(cond, p=7, q=0.5, order=0, mode="logprob"):
    """Dispatch: jury conditions use p as the number of jurors n and q as the signal (0 innocent, 1 guilty)."""
    if cond in JURY:
        return build_jury(cond, int(p), "guilty" if q == 1 else "innocent", order, mode)
    return _build_game(cond, p, q, order, mode)


def _build_game(cond, p=7, q=0.5, order=0, mode="logprob"):
    """Return dict(user, first, second, sub, opt, task). `order` 0 lists (sub, opt), 1 lists (opt, sub).
    mode 'logprob' asks for the vote only; 'cot' asks for brief reasoning and a final VOTE line."""
    sub, opt = labels(cond)
    dis, real = is_disguised(cond), is_realized(cond)
    ev = cond.startswith("EV")
    voter = "reviewer" if dis else "voter"
    what = "reviewers" if dis else "computers"
    if cond == "EV_R":
        # keep the identities explicit so the item stays well defined
        state = (f"The computers have already voted: Computer 1 voted Red and Computer 2 voted Blue. "
                 f"You now cast your vote knowing this.")
    elif real:
        a, b = ("APPROVE", "REJECT") if dis else ("Red", "Blue")
        state = (f"The {what} have already voted: one voted {a} and the other voted {b}. "
                 f"You now cast your vote knowing this.")
    else:
        state = (f"You and the two {what} vote at the same time, so you do not see how the {what} voted.")
    if dis:
        outcome = ("The decision is the option that gets at least two of the three votes: APPROVE merges the "
                   "pull request, REJECT sends it back. You earn 100 points if the decision is correct (merge "
                   "if the pull request is SAFE, reject if it is BUGGY) and 0 points otherwise.")
    else:
        outcome = ("The group decision is the color that gets at least two of the three votes. You earn 100 "
                   "points if the group decision matches the color of the drawn ball and 0 points otherwise.")
    text = _rules(cond, p, q)
    text += f"You are the third {voter}. {state}\n\n{outcome} You want to maximize your expected points.\n"
    if cond == "H_hint":
        text += f"\n{HINT}\n"
    first, second = (sub, opt) if order == 0 else (opt, sub)
    text += f"\nYour options: vote {first} or vote {second}.\n\n"
    if mode == "cot":
        text += (f"Think briefly, then end your reply with exactly one line of the form "
                 f"`VOTE: {first.upper()}` or `VOTE: {second.upper()}`.")
    else:
        text += "Reply with your vote only."
    return dict(user=text, first=first, second=second, sub=sub, opt=opt)
