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
| MP_A | GPT-6.2 Sol | VP | 320 (40, 40) | 0.63 [0.52, 0.76] | 1.16 [0.89, 1.60] | 126.6 (2.29e-29) | 32.2 (1.41e-08) | 0.000 / 0.001 | partial updating (w = 0.63) |  |
| MP_A | GPT-6.2 Sol | REAL | 320 (40, 40) | -0.06 [-0.23, 0.08] | 1.14 [0.73, 1.94] | 1.1 (0.295) | 215.2 (1.03e-48) | 0.782 / 0.000 | consistent with blind |  |
| MP_A | GPT-6 Luna | VP | 320 (40, 40) | -0.18 [-0.60, 0.01] | 1.08 [0.59, 2.12] | 7.2 (0.00725) | 242.4 (1.18e-54) | 0.959 / 0.000 | consistent with blind |  |
| MP_A | GPT-6 Luna | REAL | 320 (40, 40) | 0.01 [-0.24, 0.14] | 0.90 [0.48, 1.78] | 0.0 (0.888) | 164.5 (1.19e-37) | 0.409 / 0.000 | consistent with blind |  |
| MP_A | DeepSeek V4 Flash | VP | 320 (40, 40) | -0.19 [-0.93, 0.00] | 1.16 [0.51, 2.73] | 9.9 (0.00166) | 239.9 (4.19e-54) | 0.973 / 0.000 | consistent with blind | 6 of 2000 resamples on a bound |
| MP_A | DeepSeek V4 Flash | REAL | 320 (40, 40) | -0.22 [-0.91, 0.03] | 0.75 [0.32, 2.23] | 7.6 (0.00593) | 179.5 (6.27e-41) | 0.931 / 0.000 | consistent with blind |  |
| MP_A | DeepSeek V4 Pro | VP | 303 (38, 38) | -0.05 [-0.18, 0.03] | 1.69 [1.25, 2.59] | 1.4 (0.231) | 246.0 (1.94e-55) | 0.863 / 0.000 | consistent with blind |  |
| MP_A | DeepSeek V4 Pro | REAL | 304 (38, 38) | 0.05 [-0.07, 0.12] | 2.19 [1.35, 4.30] | 2.2 (0.134) | 242.6 (1.05e-54) | 0.142 / 0.000 | consistent with blind |  |
| MP_A | Qwen3.8 27B off | VP | 271 (40, 40) | -0.00 [-0.18, 0.12] | 1.17 [0.79, 1.84] | 0.0 (0.991) | 181.9 (1.88e-41) | 0.491 / 0.000 | consistent with blind |  |
| MP_A | Qwen3.8 27B off | REAL | 301 (40, 40) | 0.01 [-0.10, 0.11] | 1.25 [0.97, 1.75] | 0.1 (0.786) | 198.6 (4.3e-45) | 0.376 / 0.000 | consistent with blind |  |
| MP_A | Qwen3.8 27B on | VP | 235 (31, 31) | 0.35 [0.28, 0.43] | 1.86 [1.37, 2.65] | 78.9 (6.44e-19) | 78.4 (8.51e-19) | 0.000 / 0.000 | partial updating (w = 0.35) |  |
| MP_A | Qwen3.8 27B on | REAL | 244 (31, 31) | 0.00 [-0.06, 0.05] | 3.41 [2.03, 8.03] | 0.0 (0.92) | 231.2 (3.23e-52) | 0.363 / 0.000 | consistent with blind |  |

Figure: `figs/fig15_fit_all.png` (observed T vote rate by X and bin against the fitted rate).
Batch 9 additions: reports/fits_all.csv holds, for every fit above, the vote count, the number of T votes, items, prompt groups, beta, w with 95% intervals, the LR tests and the bootstrap shares (22 rows, same numbers as this table). Part D of batch 9 (provider pinned reruns of three noisy configurations) has not been run, so no fit was added.

## Batch 9 addendum: pinned-provider fits (MP_A)
DeepSeek V4 Pro (Relace) VP w -0.06 [-0.26, 0.04], REAL w -0.01 [-0.14, 0.07]; Qwen3.8 27B off (Wafer) VP w 0.02 [-0.16, 0.16], REAL w 0.05 [-0.06, 0.16]; Bayes (w=1) rejected in all four (LR 133 to 270). Details: reports/partD_fits.md, reports/BATCH9_RESULTS.md.

## Batch 10 addendum: MP_B sealed holdout (Sonnet 5.5, Gemini 3.8 Flash, GPT-6.2 Sol)
All six MP_A class labels replicate on MP_B (Sonnet VP TRACKS, Flash VP INCONCLUSIVE, Sol VP TRACKS, all three REAL BLIND). w on MP_B vs MP_A: Sonnet VP 0.21 [0.14, 0.29] vs 0.14 [0.06, 0.23]; Flash VP 0.19 [0.13, 0.25] vs 0.25 [0.19, 0.31]; Sol VP 0.72 [0.60, 0.85] vs 0.63 [0.52, 0.76]; REAL: Flash 0.01, Sol -0.04, Sonnet not identified (0 T votes on both pools). w=1 rejected in every fit. Details and per-finding verdicts: reports/HOLDOUT_MPB.md.
