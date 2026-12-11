"""Benchmarks for the Esponda and Vespa (2014) voting game. Votes are "Red" or "Blue";
None means either vote is consistent with the benchmark."""
from fractions import Fraction

RED, BLUE = "Red", "Blue"
EPS = 1e-12


def pcR(p, q):
    """Probability that one computer votes Red (appendix eq. 2)."""
    return p / 10 + (1 - float(q)) * (1 - p / 10)


def optimal_vote(p, q=None):
    return BLUE


def sincere_vote(p, q=None):
    return RED if p > 5 else BLUE if p < 5 else None


def conforming_vote(p, q):
    c = pcR(p, q)
    return RED if c > 0.5 + EPS else BLUE if c < 0.5 - EPS else None


def expected_payoff(vote, p, q):
    """Exact expected payoff (0 to 100) of casting `vote`, majority of three decides."""
    q = float(q)
    total = 0.0
    for ball, pb in ((RED, p / 10), (BLUE, 1 - p / 10)):
        pr = 1.0 if ball == RED else 1 - q          # chance one computer votes Red
        for c1 in (RED, BLUE):
            for c2 in (RED, BLUE):
                pc = (pr if c1 == RED else 1 - pr) * (pr if c2 == RED else 1 - pr)
                votes = [c1, c2, vote]
                winner = RED if votes.count(RED) >= 2 else BLUE
                total += pb * pc * (100 if winner == ball else 0)
    return total


def is_diagnostic(p, q):
    """Cell where sincere or conforming voting differs from optimal (Blue)."""
    return sincere_vote(p, q) == RED or conforming_vote(p, q) == RED


def parse_q(x):
    return float(Fraction(x)) if isinstance(x, str) else float(x)


def make_grid(cfg):
    return [(p, parse_q(q)) for p in cfg["grid"]["p"] for q in cfg["grid"]["q"]]


# ---------------------------------------------------------------- jury (Feddersen and Pesendorfer)
from math import comb


def jury_posterior(n, signal, rule, acc=0.7):
    """Exact P(Guilty | own signal, own vote is pivotal) when the other n-1 jurors vote their own signal.
    unanimity: pivotal iff all n-1 others convict. majority (convict iff more than n/2 convict): pivotal iff
    the others have exactly floor(n/2) convict votes. Prior 1/2."""
    m = n - 1
    k = m if rule == "unanimity" else n // 2            # number of OTHER jurors with a guilty signal in the pivotal event
    own_g = 1 if signal == "guilty" else 0
    # likelihood of the pivotal event and own signal under each state (own signal independent of the others)
    lik_g = (acc if own_g else 1 - acc) * comb(m, k) * acc**k * (1 - acc) ** (m - k)
    lik_i = ((1 - acc) if own_g else acc) * comb(m, k) * (1 - acc) ** k * acc ** (m - k)
    return lik_g / (lik_g + lik_i)


def jury_optimal(cond, n, signal, acc=0.7):
    """Optimal vote ('CONVICT' or 'ACQUIT'), or None when there is no strict optimum or no benchmark.
    J_sincere: unanimity, others vote their signal. J_majority: majority rule, others vote their signal.
    J_copies has no fixed benchmark (the others are copies of the model)."""
    if cond == "J_copies":
        return None
    post = jury_posterior(n, signal, "unanimity" if cond == "J_sincere" else "majority", acc)
    if abs(post - 0.5) < 1e-12:
        return None                                      # exactly indifferent (n=6, majority, innocent signal)
    return "CONVICT" if post > 0.5 else "ACQUIT"
