import sys
from pathlib import Path
import numpy as np
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import theory_check as tc


def simulate(rho, n=40000, a=0.8, seed=1):
    rng = np.random.default_rng(seed)
    q = rng.beta(0.8, 0.8, n)                                 # focal credence that T is better (calibrated)
    Tb = rng.random(n) < q
    focal_sincere = q > 0.5
    O = np.ones(n, bool)
    for _ in range(2):
        indep = np.where(rng.random(n) < a, Tb, ~Tb)           # accurate with probability a given the truth
        copy = rng.random(n) < rho                              # with probability rho the co-judge repeats the focal judge's sincere verdict
        vote = np.where(copy, focal_sincere, indep)
        O &= vote
    return q, Tb, O


@pytest.mark.parametrize("rho", [0.0, 0.3, 0.6, 0.9])
def test_identity_exact(rho):
    q, Tb, O = simulate(rho)
    r = tc.identity(q, Tb, O)
    assert abs(r["real"] - r["formula"]) < 1e-12
    assert r["nB"] > 100


def test_independent_prediction_close():
    q, Tb, O = simulate(0.0, n=200000)
    r = tc.identity(q, Tb, O)
    assert abs(r["real"] - r["pred"]) < 0.01


def test_sign_flips_with_correlation():
    d = [tc.identity(*simulate(rho, n=100000))["real"] for rho in (0.0, 0.9)]
    assert d[0] > d[1]


def test_tau_value():
    assert abs(tc.tau_of() - 1 / 17) < 1e-12
