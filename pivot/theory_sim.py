"""CPU only theory simulations. P1: correlation ceiling. P2: cursed jurors under unanimity."""
import json
import sys
from math import comb
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

PAL = ["#0072B2", "#E69F00", "#009E73", "#D55E00", "#CC79A7", "#56B4E9"]


# ------------------------------------------------------------------ P1
def majority_acc(n, p):
    return sum(comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(n // 2 + 1, n + 1))


def acc_corr(n, p, rho):
    """With prob rho all jurors share one signal (accuracy p), else independent signals."""
    return rho * p + (1 - rho) * majority_acc(n, p)


# ------------------------------------------------------------------ P2
def perceived(sigma, p, chi):
    cG, cI = p + (1 - p) * sigma, (1 - p) + p * sigma
    cbar = (cG + cI) / 2
    return (1 - chi) * cG + chi * cbar, (1 - chi) * cI + chi * cbar


def indiff(sigma, p, n, chi, z=0.5):
    """Net gain to convicting for an i signal juror: posterior(G | i, pivotal) minus z, scaled."""
    tG, tI = perceived(sigma, p, chi)
    a, b = (1 - p) * tG ** (n - 1), p * tI ** (n - 1)
    return (1 - z) * a - z * b          # > 0 iff posterior a/(a+b) > z


def sigma_star(p, n, chi, z=0.5):
    f = lambda s: indiff(s, p, n, chi, z)
    grid = np.linspace(0, 1, 401)
    v = np.array([f(s) for s in grid])
    for i in range(len(grid) - 1):               # stable interior root: f goes from + to -
        if v[i] > 0 >= v[i + 1]:
            return brentq(f, grid[i], grid[i + 1])
    if v[0] <= 0:
        return 0.0
    return 1.0


def outcomes(p, n, chi, z=0.5):
    s = sigma_star(p, n, chi, z)
    cG, cI = p + (1 - p) * s, (1 - p) + p * s
    return dict(sigma=s, wrongful_conviction=cI**n, wrongful_acquittal=1 - cG**n)


_CURVE = {}


def sigma_curve(p, n, grid=401):
    k = (p, n)
    if k not in _CURVE:
        chis = np.linspace(0, 1, grid)
        _CURVE[k] = (chis, np.array([sigma_star(p, n, c) for c in chis]))
    return _CURVE[k]


def implied_chi(sigma, p, n):
    """Invert sigma*(chi). Returns (chi, flag): flag is 'at or above FP' (chi <= 0, over strategic),
    'exact', or 'lower bound' when sigma is at or below the smallest value the curve reaches (chi at least this)."""
    chis, sg = sigma_curve(p, n)
    if sigma >= sg[0] - 1e-9:
        return 0.0, "at or above FP"
    if sigma <= sg[-1] + 1e-9:
        return float(chis[np.argmax(sg <= sg[-1] + 1e-9)]), "lower bound"
    return float(np.interp(sigma, sg[::-1], chis[::-1])), "exact"


def nonmonotone(y, tol=1e-9):
    d = np.diff(y)
    return bool((d > tol).any() and (d < -tol).any())


def make_figs(figdir="figs"):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    figdir = Path(figdir)
    figdir.mkdir(exist_ok=True)
    plt.rcParams.update({"font.size": 13, "axes.spines.top": False, "axes.spines.right": False})
    # P1
    ns = list(range(1, 52, 2))
    fig, ax = plt.subplots(figsize=(8, 5))
    for c, rho in zip(PAL, [0, 0.2, 0.5, 0.8]):
        ax.plot(ns, [acc_corr(n, 0.7, rho) for n in ns], color=c, lw=2.5, label=f"rho = {rho}")
        ax.axhline(rho * 0.7 + (1 - rho), color=c, ls=":", lw=1.5)
    ax.set_xlabel("number of jurors n"); ax.set_ylabel("majority accuracy")
    ax.set_title("Correlated signals cap the value of more voters (dotted: rho*p + 1 - rho)")
    ax.legend(frameon=False); fig.tight_layout(); fig.savefig(figdir / "fig6_P1.png", dpi=300); plt.close(fig)
    # P2
    chis = np.linspace(0, 1, 201)
    res, flags = {}, {}
    fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharex=True)
    for c, n in zip(PAL, [3, 6, 12]):
        o = [outcomes(0.7, n, x) for x in chis]
        wc = np.array([r["wrongful_conviction"] for r in o])
        wa = np.array([r["wrongful_acquittal"] for r in o])
        axes[0].plot(chis, wc, color=c, lw=2.5, label=f"n = {n}")
        axes[1].plot(chis, wa, color=c, lw=2.5, label=f"n = {n}")
        flags[n] = dict(wrongful_conviction_nonmonotone=nonmonotone(wc), wrongful_acquittal_nonmonotone=nonmonotone(wa),
                        sigma_chi0=o[0]["sigma"], sigma_chi1=o[-1]["sigma"],
                        wc_chi0=float(wc[0]), wc_chi1=float(wc[-1]), wa_chi0=float(wa[0]), wa_chi1=float(wa[-1]))
    axes[0].set_title("Wrongful conviction"); axes[1].set_title("Wrongful acquittal")
    for ax in axes:
        ax.set_xlabel("cursedness chi"); ax.legend(frameon=False)
    axes[0].set_ylabel("probability")
    fig.suptitle("Cursed jurors under unanimity (p = 0.7)"); fig.tight_layout()
    fig.savefig(figdir / "fig7_P2.png", dpi=300); plt.close(fig)
    json.dump(flags, open(figdir / "P2_flags.json", "w"), indent=1)
    return flags


if __name__ == "__main__":
    fl = make_figs(sys.argv[1] if len(sys.argv) > 1 else "figs")
    for n, d in fl.items():
        print(n, d)
