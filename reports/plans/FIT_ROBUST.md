# Fit robustness (free, no API calls), written 2026-12-23 before the analysis

Data: saved votes only (first record per call key tid, base, cell, sample). Judges: every row of the w table (data/fit/RESULTS_ALL.md, 22 rows from SETS_ALL, both bases) that is identified, plus the new Part B / fill rows: Opus and Haiku on MP_A (data/final/B2fit), reasoning Qwen pinned on MP_B (data/final/B5fit), Qwen reasoning off pinned (data/final/B8fit). Cells X50, X65, X80, X95 only. Unparsed votes excluded as in fit_update.py.

Original model (Eq. 2): P(T) = sigmoid(beta [logit t + w LL_X]), LL_X = 2 log(X/(100-X)), beta in [0.01, 50], w in [-2, 4] (fit_update.py unchanged, numbers copied from its output).

(a) Free intercept: P(T) = sigmoid(a + beta [logit t + w LL_X]). Fit as a logistic regression of the vote on [1, logit t, LL_X] (coefficients a, beta, beta*w), w = coefficient on LL divided by beta. No bounds. w is reported only if beta > 0.05; otherwise "undefined". LR tests: a = 0 against Eq. 2 (1 df); w = 0 with the intercept kept (1 df).

(b) Free effect of each X: P(T) = sigmoid(beta logit t + g_X), g_50, g_65, g_80, g_95 free (logistic regression on logit t and four cell dummies, no intercept). Reported contrasts g_65 - g_50, g_80 - g_50, g_95 - g_50 and g_95 - g_80, with the contrasts implied by Eq. 2 (beta w [LL_X - LL_50]) next to them. LR tests: any X effect (g equal, 3 df); Eq. 2 against (b) (3 df).

Estimation: IRLS maximum likelihood, tiny ridge 1e-6, coefficients clipped at 30. A fit with a separated cell (a cell with rate exactly 0 or 1) is flagged and its contrasts are reported as at the clip.

Intervals: 95 percent percentile cluster bootstrap over prompt groups, 2,000 resamples, seed 20261221 (as fit_update.py); resamples where the fit is undefined are counted and dropped.

Conclusion rule, stated before looking: for each judge x base compare (1) Eq. 2 reading from fit_update.reading (w CI vs 0 and 1), (2) the same reading rule applied to w under (a), (3) under (b): "responds to X" if the CI of g_80 - g_50 or g_95 - g_50 excludes 0. A conclusion changes if (2) differs from (1) in blind / partial / Bayes reading, or if (3) says "responds" where (1) says blind, or the reverse.

## Addendum, 2026-12-23, after the first run and before any rerun (no API)
The first run of (b) gave logit contrasts of about 14 to 16 with CIs such as [13.6, 15.6] whenever a cell was all 0 or all 1 (a free g_X then goes to the clip), so the logit scale is not interpretable for judges with near-zero rates. Change: (b) is reported on the rate scale. For each X, fitted rate = mean over all fitted observations of sigmoid(beta logit t_i + g_X) (the same item mix at every X); contrasts q65, q80, q95 minus the X50 rate and q95 minus q80; the Eq. 2 comparison is the same quantity under Eq. 2 (point estimate). The "responds to X" rule is unchanged except for the scale: the 95 percent CI of q80 or q95 (each minus q50) excludes 0. The logit g values stay in results.json. Nothing else changes (same data, seed, resamples, (a) unchanged).
