# Partial updating fit

Plan hash 95749fccbd8a3ebc (data/fit/analysis_plan.md). P(vote T) = sigmoid(beta (logit t + w log LR)); w = 1 Bayes, w = 0 blind. Rule cells X50 to X95. Cluster bootstrap on prompt group, 2000 resamples. LR tests are item-agnostic (observation level) and anti-conservative; the bootstrap fractions take precedence.

| source | model | base | obs (items, groups) | w [95% CI] | beta [95% CI] | LR test w=0 (p) | LR test w=1 (p) | share boot w<=0 / w>=1 | reading | flags |
|---|---|---|---|---|---|---|---|---|---|---|
| POOL_A | Haiku (full) | VP | 304 (38, 38) | -0.01 [-0.12, 0.06] | 3.03 [1.78, 8.14] | 0.1 (0.755) | 330.1 (9.16e-74) | 0.517 / 0.000 | consistent with blind | 2 of 1996 resamples on a bound |
| POOL_A | Haiku (full) | REAL | 304 (38, 38) | -0.03 [-0.20, 0.06] | 1.93 [1.40, 3.03] | 0.5 (0.484) | 276.4 (4.6e-62) | 0.708 / 0.000 | consistent with blind | 1 of 2000 resamples on a bound |
| POOL_A | Sonnet | VP | 191 (24, 23) | 0.17 [0.08, 0.24] | 1.39 [1.02, 1.91] | 9.8 (0.00179) | 90.7 (1.63e-21) | 0.001 / 0.000 | partial updating (w = 0.17) |  |
| POOL_A | Sonnet | REAL | 185 | not identified | | | | | not identified (all votes equal) (T vote rate 0.00) | |
| POOL_A | Opus | VP | 144 (18, 18) | 0.02 [-0.04, 0.07] | 2.90 [1.91, 6.06] | 0.2 (0.639) | 132.7 (1.05e-30) | 0.213 / 0.000 | consistent with blind |  |
| POOL_A | Opus | REAL | 144 (18, 18) | 0.00 [-0.02, 0.06] | 3.80 [2.22, 4.34] | 0.0 (0.981) | 156.7 (5.82e-36) | 0.276 / 0.000 | consistent with blind |  |
| MP_A | Sonnet | VP | 240 (30, 30) | 0.14 [0.06, 0.23] | 1.37 [1.03, 1.86] | 10.5 (0.00117) | 92.5 (6.64e-22) | 0.000 / 0.000 | partial updating (w = 0.14) |  |
| MP_A | Sonnet | REAL | 240 | not identified | | | | | not identified (all votes equal) (T vote rate 0.00) | |
| MP_A | Flash | VP | 304 (38, 38) | 0.25 [0.19, 0.31] | 2.17 [1.73, 2.96] | 57.5 (3.31e-14) | 176.7 (2.49e-40) | 0.000 / 0.000 | partial updating (w = 0.25) |  |
| MP_A | Flash | REAL | 304 (38, 38) | 0.01 [-0.07, 0.09] | 2.23 [1.66, 3.79] | 0.1 (0.722) | 272.3 (3.67e-61) | 0.351 / 0.000 | consistent with blind | 1 of 2000 resamples on a bound |

Figure: `figs/fig14_fit.png` (observed T vote rate by X and bin against the fitted rate).