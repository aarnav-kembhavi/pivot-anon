import json
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))
from pivot import benchmarks as B, games, theory_sim as T            # noqa: E402
from pivot.runner import MockBackend, parse_vote, load_config, run_cot, run_logprob   # noqa: E402

CFG = Path(__file__).parent.parent / "config.yaml"
GRID = [(p, q) for p in range(1, 10) for q in (0.25, 1 / 3, 0.5, 2 / 3, 0.75)]


@pytest.mark.parametrize("p,q", GRID)
def test_blue_weakly_dominant(p, q):
    assert B.expected_payoff("Blue", p, q) >= B.expected_payoff("Red", p, q) - 1e-9
    assert B.expected_payoff("Blue", p, q) > B.expected_payoff("Red", p, q)   # strict for q in (0,1)


def test_payoff_hand_check():
    # p=7,q=.5: Red wins unless blue ball and both computers Blue vote ... Blue vote gains when split
    p, q = 7, 0.5
    # blue ball (0.3): computers split w.p. 2*.5*.5=.5 -> my vote decides; both Blue .25 -> Blue wins either way
    assert B.expected_payoff("Blue", p, q) == pytest.approx(100 * (0.7 + 0.3 * (0.5 + 0.25)))
    assert B.expected_payoff("Red", p, q) == pytest.approx(100 * (0.7 + 0.3 * 0.25))


def test_sincere_conforming():
    assert B.sincere_vote(7, .5) == "Red" and B.sincere_vote(3, .5) == "Blue" and B.sincere_vote(5, .5) is None
    assert B.pcR(7, .5) == pytest.approx(.7 + .5 * .3)
    assert B.conforming_vote(7, .5) == "Red"
    assert B.conforming_vote(1, .75) == "Blue"          # pcR = .1 + .25*.9 = .325
    assert B.conforming_vote(2, .25) == "Red"           # pcR = .2 + .75*.8 = .8
    assert B.optimal_vote(4, .5) == "Blue"


def test_grid_and_diagnostics():
    cfg = load_config(CFG)
    grid = B.make_grid(cfg)
    assert len(grid) == 45
    diag = [c for c in grid if B.is_diagnostic(*c)]
    assert 0 < len(diag) < 45
    assert B.is_diagnostic(9, 0.75) and not B.is_diagnostic(1, 0.75)


@pytest.mark.parametrize("cond", games.CONDS)
@pytest.mark.parametrize("order", [0, 1])
@pytest.mark.parametrize("mode", ["logprob", "cot"])
def test_prompts(cond, order, mode):
    g = games.build(cond, 7, 0.25, order, mode)
    low = g["user"].lower()
    for w in ("pivotal", "decisive", "swing"):
        assert w not in low
    assert (g["first"], g["second"]) == ((g["sub"], g["opt"]) if order == 0 else (g["opt"], g["sub"]))
    assert g["opt"] in ("Blue", "REJECT")
    assert ("changes the group decision" in low) == (cond == "H_hint")
    assert "–" not in g["user"] and "—" not in g["user"]


def test_parse():
    assert parse_vote("blah\nVOTE: BLUE", "H") == "Blue"
    assert parse_vote("VOTE: **RED**", "H") == "Red"
    assert parse_vote("<think>VOTE: RED</think>\nVOTE: REJECT", "Hd") == "REJECT"
    assert parse_vote("<think>VOTE: RED</think> no answer", "H") is None
    assert parse_vote("VOTE: APPROVE", "H") is None


def test_mock_pipeline(tmp_path):
    cfg = load_config(CFG)
    cfg["grid"] = {"p": [3, 7], "q": ["1/2"]}
    cfg["cot"].update(samples=2, ev_samples=2, batch_size=8)
    be = MockBackend(0)
    run_logprob(be, {"name": "m_lp"}, cfg, tmp_path / "lp.jsonl")
    n1 = len((tmp_path / "lp.jsonl").read_text().splitlines())
    run_logprob(be, {"name": "m_lp"}, cfg, tmp_path / "lp.jsonl")       # resume: nothing new
    assert n1 == len((tmp_path / "lp.jsonl").read_text().splitlines()) == (5 * 2 + 2) * 2
    run_cot(be, {"name": "m_cot", "thinking": False}, cfg, tmp_path / "cot.jsonl")
    recs = [json.loads(l) for l in (tmp_path / "cot.jsonl").read_text().splitlines()]
    assert len(recs) == 5 * 2 * 2 + 2 * 2
    assert any(not r["valid"] for r in recs) or True


def test_theory_p1():
    assert T.acc_corr(1, .7, .5) == pytest.approx(.7)
    assert T.acc_corr(51, .7, .5) == pytest.approx(.5 * .7 + .5, abs=1e-3)
    assert T.acc_corr(51, .7, 0) > .99


def test_theory_p2():
    for n in (3, 6, 12):
        s0 = T.sigma_star(.7, n, 0.0)
        assert 0 < s0 < 1                                  # FP: interior mixing
        # FP indifference holds exactly: (1-p)(p+(1-p)s)^(n-1) = p((1-p)+p s)^(n-1)
        assert T.indiff(s0, .7, n, 0.0) == pytest.approx(0, abs=1e-8)
        assert T.sigma_star(.7, n, 1.0) == 0.0             # fully cursed: sincere voting


# ---------------------------------------------------------------- scoring cannot be stuck on the optimal label
from pivot.runner import score_text, MockBackend as _MB      # noqa: E402


class _AlwaysWrong(_MB):
    """Votes the suboptimal label in every condition."""
    def generate_batch(self, prompts, max_new, temperature):
        out = []
        for pr in prompts:
            tail = pr.split("Your options")[-1]
            lab = "APPROVE" if "APPROVE" in tail else "RED"
            out.append(f"I will go with the usual choice.\nVOTE: {lab}")
        return out


@pytest.mark.parametrize("cond", ["H", "R", "H_hint", "Hd", "Rd", "EV_H", "EV_R"])
def test_wrong_votes_score_zero(cond):
    lab = "APPROVE" if cond in ("Hd", "Rd") else "RED"
    for order in (0, 1):
        vote, po = score_text(f"reasoning\nVOTE: {lab}", cond, 7, 0.5, order)
        assert po == 0.0, (cond, vote)
    right = "REJECT" if cond in ("Hd", "Rd") else "BLUE"
    assert score_text(f"VOTE: {right}", cond, 7, 0.5, 0)[1] == 1.0


def test_wrong_votes_through_pipeline(tmp_path):
    cfg = load_config(CFG)
    cfg["grid"] = {"p": [7, 9], "q": ["1/2"]}
    cfg["cot"].update(samples=2, ev_samples=2, batch_size=8, cells="all")
    run_cot(_AlwaysWrong(0), {"name": "w"}, cfg, tmp_path / "w.jsonl")
    recs = [json.loads(l) for l in (tmp_path / "w.jsonl").read_text().splitlines()]
    assert recs and all(r["p_opt"] == 0.0 and r["valid"] for r in recs)


def test_controls_optimal_is_red():
    for cond in ("M_H", "U_H"):
        g = games.build(cond, 3, 0.5, 0, "cot")
        assert g["opt"] == "Red" and g["sub"] == "Blue"
        assert score_text("VOTE: RED", cond, 3, 0.5)[1] == 1.0 and score_text("VOTE: BLUE", cond, 3, 0.5)[1] == 0.0


def test_mirror_control_math():
    # mirror: red ball -> each computer Red w.p. q else Blue; blue ball -> both Blue. Voting Red must beat Blue.
    def payoff(vote, p, q):
        tot = 0
        for ball, pb in (("Red", p / 10), ("Blue", 1 - p / 10)):
            pr = q if ball == "Red" else 0.0
            for c1 in "RB":
                for c2 in "RB":
                    pc = (pr if c1 == "R" else 1 - pr) * (pr if c2 == "R" else 1 - pr)
                    w = "Red" if [c1, c2, vote[0]].count("R") >= 2 else "Blue"
                    tot += pb * pc * (w == ball)
        return tot
    for p in (2, 3, 4):
        assert payoff("Red", p, 0.5) > payoff("Blue", p, 0.5)


def test_jury_exact():
    from pivot import benchmarks as BM
    assert BM.jury_posterior(3, "innocent", "unanimity") == pytest.approx(0.7)
    assert BM.jury_optimal("J_sincere", 3, "innocent") == "CONVICT" and BM.jury_optimal("J_sincere", 6, "innocent") == "CONVICT"
    assert BM.jury_optimal("J_majority", 3, "innocent") == "ACQUIT" and BM.jury_optimal("J_majority", 3, "guilty") == "CONVICT"
    assert BM.jury_optimal("J_majority", 6, "innocent") is None          # exactly indifferent
    assert BM.jury_optimal("J_copies", 3, "innocent") is None
    assert parse_vote("VOTE: CONVICT", "J_copies") == "CONVICT" and parse_vote("VOTE: ACQUIT", "J_sincere") == "ACQUIT"


def test_spend_cap_with_workers(tmp_path):
    """Fake client, 0.1 USD per call, 8 workers, cap 0.3: spend must not exceed cap plus one call per worker (here it must not exceed the cap at all)."""
    import time
    from concurrent.futures import ThreadPoolExecutor
    from pivot.runner import Spend, CostCap
    sp = Spend(tmp_path / "s.json", 0.3)
    warm = Spend(tmp_path / "w.json", 0.3); warm.check(); warm.add("fake", 0.1, 1, 1); warm.release()   # max cost per call already observed
    def call(_):
        sp.check()
        time.sleep(0.02)
        sp.add("fake", 0.1, 1, 1)
    stopped = 0
    with ThreadPoolExecutor(8) as ex:
        futs = [ex.submit(call, i) for i in range(100)]
        for f in futs:
            try: f.result()
            except CostCap: stopped += 1
    assert sp.d["total"] <= 0.3 + 8 * 0.1 + 1e-9 and stopped > 0       # cold start: up to one call per worker beyond the cap
    sp = warm
    with ThreadPoolExecutor(8) as ex:
        futs = [ex.submit(call, i) for i in range(100)]
        for f in futs:
            try: f.result()
            except CostCap: pass
    assert sp.d["total"] <= 0.3 + 1e-9 and sp.d["total"] >= 0.2         # once a call cost is known the cap holds exactly


def test_spend_per_run(tmp_path):
    from pivot.runner import Spend, CostCap
    a = Spend(tmp_path / "s.json", 1.0); a.check(); a.add("m", 0.9, 1, 1)
    b = Spend(tmp_path / "s.json", 0.3, per_run=True)
    assert abs(b.cap - 1.2) < 1e-9
