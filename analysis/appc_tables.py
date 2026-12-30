"""Appendix C tables (Tables 3 and 4 of the paper): focal miscalibration and correlated co-judges. No API calls.
Setting from the appendix text: stated credence t ~ Beta(0.6, 0.6), 400,000 items, N = 3, a = 0.8, tau = 1/17.
Table 3: true P(T better) = sigmoid(k logit t), co-judges independent, each accurate with probability a given the truth.
Table 4: calibrated focal judge (k = 1); with probability rho, per item, both co-judges vote from the focal judge's credence (one shared Bernoulli(t) draw), otherwise each votes independently at a.
Reading chosen after the literal reading 'co-judge repeats the focal sincere verdict' (t > 0.5) gave pi about 0.85 at every rho, i.e. did not reproduce the paper.
Delta and pi as in Proposition 1 via theory_check.identity. Fixed seeds. Usage: python analysis/appc_tables.py  (run from the repo root)"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import theory_check as tc
NITEMS, A, SEED = 400_000, 0.8, 20261231
PAPER3 = {0.3: (0.41, 0.090), 0.5: (0.36, 0.076), 1: (0.26, 0.051), 2: (0.15, 0.024), 4: (0.08, 0.006)}
PAPER4 = {0: (0.85, 0.051), 0.3: (0.65, 0.025), 0.6: (0.50, 0.001), 0.9: (0.36, -0.026)}


def draw(seed):
    rng = np.random.default_rng(seed); return rng, rng.beta(0.6, 0.6, NITEMS)


def cojudges(rng, Tb, focal_sincere, rho):
    O = np.ones(len(Tb), bool)
    for _ in range(2):
        indep = np.where(rng.random(len(Tb)) < A, Tb, ~Tb); copy = rng.random(len(Tb)) < rho
        O &= np.where(copy, focal_sincere, indep)
    return O


def table3():
    out = []
    for k in PAPER3:
        rng, t = draw(SEED); p = 1 / (1 + np.exp(-k * np.log(t / (1 - t)))); Tb = rng.random(NITEMS) < p
        O = cojudges(rng, Tb, t > 0.5, 0.0); r = tc.identity(t, Tb, O)
        D = (t > r["tau"]) & (t <= 0.5); out.append((k, float(Tb[D].mean()), r["formula"], r["real"], r["post"]))
    return out


def table4():
    out = []
    for rho in PAPER4:
        rng, t = draw(SEED + 1); Tb = rng.random(NITEMS) < t   # calibrated: P(T better) = t
        copy = rng.random(NITEMS) < rho; shared = rng.random(NITEMS) < t
        ind = [np.where(rng.random(NITEMS) < A, Tb, ~Tb) for _ in range(2)]
        O = np.where(copy, shared, ind[0]) & np.where(copy, shared, ind[1]); r = tc.identity(t, Tb, O); out.append((rho, r["post"], r["formula"], r["real"]))
    return out


if __name__ == "__main__":
    print(f"seed {SEED} (table 3), {SEED + 1} (table 4); {NITEMS} items, a = {A}, tau = {tc.tau_of():.4f}\n")
    print("| k | win rate on D (sim) | win rate (paper) | Delta (sim) | Delta (paper) | match at paper rounding |\n|---|---|---|---|---|---|")
    for k, w, d, dr, _ in table3():
        pw, pd = PAPER3[k]; print(f"| {k} | {w:.3f} | {pw:.2f} | {d:+.4f} | {pd:+.3f} | {'yes' if round(w, 2) == pw and round(d, 3) == pd else 'NO'} |")
    print("\n| rho | pi (sim) | pi (paper) | Delta (sim) | Delta (paper) | match at paper rounding |\n|---|---|---|---|---|---|")
    for rho, pi, d, dr in table4():
        pp, pd = PAPER4[rho]; print(f"| {rho} | {pi:.3f} | {pp:.2f} | {d:+.4f} | {pd:+.3f} | {'yes' if round(pi, 2) == pp and round(d, 3) == pd else 'NO'} (diff pi {pi - pp:+.3f}, Delta {d - pd:+.4f}) |")
