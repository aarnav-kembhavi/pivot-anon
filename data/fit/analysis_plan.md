# Partial updating fit (plan written and hashed before any fit is run; no API calls)

Question. Between a judge that ignores the panel rule (blind) and one that applies Bayes' rule to its own credence and the rule (Bayes), how far does each model's T vote move?

Data. Existing dose responses (rule cells X50, X65, X80, X95 only; the majority cell and NR are not used), one dataset per model, base (VP, REAL) and item source:
- POOL_A: Haiku (full view), Sonnet (degraded view), Opus (degraded view) from `data/dose/raw_*.jsonl` and `items_*.json`;
- MP_A: Sonnet and Flash from `data/dose/mp/`.
All items of the run (B1, B2 and STAY) and both samples are used; each sample vote is one observation; invalid or truncated calls are dropped. Flash POOL_A has no dose data.

Model. For observation i (item with credence t = min(c, 1 - c) in the disfavoured response T, rule cell with other-judge accuracy X, N = 3, LR = (X / (100 - X))^(N - 1), so log LR = 0, 1.238, 2.773, 5.889 at X = 50, 65, 80, 95):
  P(vote T) = sigmoid( beta * ( logit(t) + w * log LR ) ),  t clipped to [1e-4, 0.5].
w = 1 is Bayes (vote T iff t > 1/(1+LR)), w = 0 is blind to the rule (the vote depends on t only), beta is the sharpness (large beta = deterministic). No intercept.

Estimation. Maximum likelihood over (beta, w), beta in [0.01, 50], w in [-2, 4], several starting points, `scipy.optimize` L-BFGS-B on the Bernoulli log likelihood of the observation level votes. A fit with a parameter on its bound is flagged. If every vote in the dataset is the same (all 0), w is not identified and the dataset is reported as "not identified" with the likelihood only.

Uncertainty. Cluster bootstrap on `prompt_group` (items are the resampling unit within their group), 2000 resamples, refit each time, percentile 95 percent intervals for w and beta, seed 20261221. Resamples whose fit hits a bound are kept and counted.

Tests. Likelihood ratio tests of w = 0 (beta free) and w = 1 (beta free) against the full fit, chi-square with 1 df on 2 x the log likelihood difference. These treat the observations as independent; because votes are clustered by item and prompt group the p values are anti-conservative, so the bootstrap fraction of resamples with w <= 0 and with w >= 1 is also reported and takes precedence in the reading.

Figure. `figs/fig14_fit.png`: for each dataset and base, observed T vote rate (points, by X and bin B1, B2, STAY, with item bootstrap intervals) against the fitted rate (lines), one panel per dataset and base.

Reading rule fixed now: w with an interval excluding 0 and including 1 -> "consistent with Bayes updating"; excluding 0 and 1 -> "partial updating (w = value)"; including 0 and excluding 1 -> "consistent with blind"; including both -> "not determined". This is a description of the fit; it does not say what the model computes internally.

Outputs: `data/fit/RESULTS.md`, `data/fit/fit.json`.
