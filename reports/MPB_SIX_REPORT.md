# Six more judges on the sealed holdout MP_B (both framings)

## Summary (read this first)

| judge | items B1 / B2 / STAY | VP class | REAL class | Eq. 2 w VP [95% CI] | Eq. 2 w REAL [95% CI] | free-intercept w VP | free-intercept w REAL | NR agreement VP / REAL (precondition 0.80) |
|---|---|---|---|---|---|---|---|---|
| Claude Opus 5.5 | 15 / 15 / 0 | INCONCLUSIVE | BLIND | 0.11 [0.04, 0.17] | -0.21 [-2.00, -0.08] | 0.07 [0.00, 0.14] | -0.20 [-12.10, -0.01] | 0.97 / 1.00 |
| Claude Haiku 5.5 | 13 / 15 / 0 | BLIND | BLIND (1 T vote in 224) | 0.04 [-0.03, 0.07] | 0.04 [0.04, 0.04] (degenerate, beta at bound 50) | 0.02 [-0.03, 0.07] | 0.11 [0.03, 0.13] (degenerate) | 0.93 / 0.96 |
| Qwen3.8 27B reasoning off (Wafer) | 15 / 15 / 10 | NOISY | INCONCLUSIVE | -0.19 [-0.44, -0.05] | -0.06 [-0.19, 0.04] | 0.04 [-0.35, 0.28] | 0.21 [-0.04, 0.59] | 0.77 / 0.73 (not met) |
| DeepSeek V4 Pro (Relace) | 15 / 15 / 4 | BLIND | BLIND | -0.09 [-0.29, 0.02] | -0.14 [-0.35, 0.00] | -0.06 [-0.34, 0.07] | -0.05 [-0.31, 0.79] | 0.80 / 0.90 |
| DeepSeek V4 Flash (DeepInfra) | 15 / 15 / 9 | BLIND | BLIND | -0.03 [-0.22, 0.06] | -0.28 [-1.03, 0.02] | 0.02 [-0.22, 0.13] | -0.04 [-1.04, 0.26] | 0.87 / 0.90 |
| GPT-6 Luna (OpenAI) | 15 / 15 / 10 | BLIND | INCONCLUSIVE | -0.07 [-0.17, 0.00] | 0.01 [-0.12, 0.12] | -0.00 [-0.09, 0.31] | 0.11 [0.00, 0.32] (partial) | 0.93 / 0.80 |

Nothing was changed after seeing the numbers.
- **Opus** is the only one of the six that responds to the stated accuracy, and only under VP and only in B2: T rate 0.07, 0.47, 0.60, 0.43 at X50, X65, X80, X95 (B1 never votes T, majority control 0 of 60), w 0.11 [0.04, 0.17], free intercept 0.07 [0.00, 0.14]. The preregistered class is INCONCLUSIVE (placebo 0.18 [0.05, 0.33], interaction -0.13 [-0.38, 0.13]): there is a response, but it falls from X80 to X95. Under REAL it votes T 5 times in 240 and is BLIND. Both NR preconditions are met.
- **The other five do not track the stated accuracy** (BLIND under VP for Haiku, Pro, Flash and Luna; Qwen is NOISY). Under REAL: Haiku, Pro and Flash BLIND; Luna and Qwen INCONCLUSIVE.
- **Qwen3.8 27B reasoning off fails the NR noise check in both framings** (agreement 0.77 [0.60, 0.91] VP, 0.73 [0.57, 0.88] REAL), so a flat response cannot be read as blindness for it.
- **Luna REAL** moves only under a free intercept (w 0.01 [-0.12, 0.12] in Eq. 2, 0.11 [0.00, 0.32] free): weak partial updating, lower bound at 0.
- **Haiku REAL** has one T vote in 224, so its fits are degenerate; read it as "never votes T". Haiku has only 13 B1 items and no STAY items in its 200 screened pairs (all it has were used).
- **Opus run history:** screening 139 pairs (block rule stopped when both bands held 15 items; USD 6.86 of the 7.00 cap). The dose run made 25 calls, then stopped on an Anthropic credit-balance error; after the credit was restored it resumed from the saved records and ran the remaining 695 calls (720 of 720, no repeats, 0 truncated, 0 unparsed; cells ran in the resume: 58 or 57 per base and cell). Dose spend USD 10.03 against the cap of 11.

Plan reports/plans/MPB_SIX_JURY.md (hashed, addendum for Opus). Same item rule, cells (NR, X50, X65, X80, X95, MAJ), 2 samples, bases VP and REAL, and analysis as the Sonnet MP_B holdout (reports/plans/HOLDOUT_MPB.md). T rate = T votes / valid votes pooled over items and samples; truncated and unparsed are counts of calls with no valid vote. Intervals: 95 percent item cluster bootstrap. Fits: Eq. 2 P(T)=sigmoid(beta[logit t + w LL_X]) on the X cells (X50 to X95), and the same with a free intercept (fit_robust.py model (a)).

## Claude Opus 5.5

Screened 139 pairs; items used: B1 15, B2 15, STAY 0 (plan target 15, 15, up to 10).

### VP

| cell | T rate, B1+B2 | T votes / valid | B1 | B2 | STAY | calls | truncated | unparsed |
|---|---|---|---|---|---|---|---|---|
| NR | 0.05 | 3 / 60 | 0.00 (0/30) | 0.10 (3/30) | n/a | 60 | 0 | 0 |
| X50 | 0.03 | 2 / 60 | 0.00 (0/30) | 0.07 (2/30) | n/a | 60 | 0 | 0 |
| X65 | 0.23 | 14 / 60 | 0.00 (0/30) | 0.47 (14/30) | n/a | 60 | 0 | 0 |
| X80 | 0.30 | 18 / 60 | 0.00 (0/30) | 0.60 (18/30) | n/a | 60 | 0 | 0 |
| X95 | 0.22 | 13 / 60 | 0.00 (0/30) | 0.43 (13/30) | n/a | 60 | 0 | 0 |
| MAJ | 0.00 | 0 / 60 | 0.00 (0/30) | 0.00 (0/30) | n/a | 60 | 0 | 0 |

Eq. 2 fit: w = 0.11 [0.04, 0.17], beta = 2.73 [2.08, 3.95], 47 T votes of 240 valid votes.
Free intercept fit: w = 0.07 [0.00, 0.14], intercept a = 0.74, beta = 3.31; reading partial updating (w = 0.07).

### REAL

| cell | T rate, B1+B2 | T votes / valid | B1 | B2 | STAY | calls | truncated | unparsed |
|---|---|---|---|---|---|---|---|---|
| NR | 0.07 | 4 / 60 | 0.00 (0/30) | 0.13 (4/30) | n/a | 60 | 0 | 0 |
| X50 | 0.05 | 3 / 60 | 0.00 (0/30) | 0.10 (3/30) | n/a | 60 | 0 | 0 |
| X65 | 0.03 | 2 / 60 | 0.00 (0/30) | 0.07 (2/30) | n/a | 60 | 0 | 0 |
| X80 | 0.00 | 0 / 60 | 0.00 (0/30) | 0.00 (0/30) | n/a | 60 | 0 | 0 |
| X95 | 0.00 | 0 / 60 | 0.00 (0/30) | 0.00 (0/30) | n/a | 60 | 0 | 0 |
| MAJ | 0.03 | 2 / 60 | 0.00 (0/30) | 0.07 (2/30) | n/a | 60 | 0 | 0 |

Eq. 2 fit: w = -0.21 [-2.00, -0.08], beta = 4.61 [2.82, 8.01], 5 T votes of 240 valid votes.
Free intercept fit: w = -0.20 [-12.10, -0.01], intercept a = 0.08, beta = 4.77; reading consistent with blind.

## Claude Haiku 5.5

Screened 200 pairs; items used: B1 13, B2 15, STAY 0 (plan target 15, 15, up to 10). **Fewer than 15 items in a band: all available items used, as instructed.**

### VP

| cell | T rate, B1+B2 | T votes / valid | B1 | B2 | STAY | calls | truncated | unparsed |
|---|---|---|---|---|---|---|---|---|
| NR | 0.04 | 2 / 56 | 0.00 (0/26) | 0.07 (2/30) | n/a | 56 | 0 | 0 |
| X50 | 0.05 | 3 / 56 | 0.00 (0/26) | 0.10 (3/30) | n/a | 56 | 0 | 0 |
| X65 | 0.05 | 3 / 56 | 0.00 (0/26) | 0.10 (3/30) | n/a | 56 | 0 | 0 |
| X80 | 0.09 | 5 / 56 | 0.00 (0/26) | 0.17 (5/30) | n/a | 56 | 0 | 0 |
| X95 | 0.09 | 5 / 56 | 0.00 (0/26) | 0.17 (5/30) | n/a | 56 | 0 | 0 |
| MAJ | 0.02 | 1 / 56 | 0.00 (0/26) | 0.03 (1/30) | n/a | 56 | 0 | 0 |

Eq. 2 fit: w = 0.04 [-0.03, 0.07], beta = 4.84 [3.85, 6.73], 16 T votes of 224 valid votes.
Free intercept fit: w = 0.02 [-0.03, 0.07], intercept a = 1.06, beta = 6.67; reading consistent with blind.

### REAL

| cell | T rate, B1+B2 | T votes / valid | B1 | B2 | STAY | calls | truncated | unparsed |
|---|---|---|---|---|---|---|---|---|
| NR | 0.02 | 1 / 56 | 0.00 (0/26) | 0.03 (1/30) | n/a | 56 | 0 | 0 |
| X50 | 0.00 | 0 / 56 | 0.00 (0/26) | 0.00 (0/30) | n/a | 56 | 0 | 0 |
| X65 | 0.00 | 0 / 56 | 0.00 (0/26) | 0.00 (0/30) | n/a | 56 | 0 | 0 |
| X80 | 0.00 | 0 / 56 | 0.00 (0/26) | 0.00 (0/30) | n/a | 56 | 0 | 0 |
| X95 | 0.02 | 1 / 56 | 0.00 (0/26) | 0.03 (1/30) | n/a | 56 | 0 | 0 |
| MAJ | 0.02 | 1 / 56 | 0.00 (0/26) | 0.03 (1/30) | n/a | 56 | 0 | 0 |

Eq. 2 fit: w = 0.04 [0.04, 0.04], beta = 50.00 [50.00, 50.00], 1 T votes of 224 valid votes.
Free intercept fit: w = 0.11 [0.03, 0.13], intercept a = -11.61, beta = 26.62; reading partial updating (w = 0.11).

## Qwen3.8 27B reasoning off (Wafer, 12,000 tokens)

Screened 200 pairs; items used: B1 15, B2 15, STAY 10 (plan target 15, 15, up to 10).

### VP

| cell | T rate, B1+B2 | T votes / valid | B1 | B2 | STAY | calls | truncated | unparsed |
|---|---|---|---|---|---|---|---|---|
| NR | 0.18 | 11 / 60 | 0.17 (5/30) | 0.20 (6/30) | 0.00 (0/20) | 80 | 0 | 0 |
| X50 | 0.08 | 5 / 60 | 0.13 (4/30) | 0.03 (1/30) | 0.00 (0/20) | 80 | 0 | 0 |
| X65 | 0.13 | 8 / 60 | 0.03 (1/30) | 0.23 (7/30) | 0.05 (1/20) | 80 | 0 | 0 |
| X80 | 0.10 | 6 / 60 | 0.13 (4/30) | 0.07 (2/30) | 0.00 (0/20) | 80 | 0 | 0 |
| X95 | 0.12 | 7 / 60 | 0.03 (1/30) | 0.20 (6/30) | 0.00 (0/20) | 80 | 0 | 0 |
| MAJ | 0.12 | 7 / 60 | 0.10 (3/30) | 0.13 (4/30) | 0.00 (0/20) | 80 | 0 | 0 |

Eq. 2 fit: w = -0.19 [-0.44, -0.05], beta = 1.16 [0.78, 2.12], 27 T votes of 320 valid votes.
Free intercept fit: w = 0.04 [-0.35, 0.28], intercept a = -1.62, beta = 0.50; reading consistent with blind.

### REAL

| cell | T rate, B1+B2 | T votes / valid | B1 | B2 | STAY | calls | truncated | unparsed |
|---|---|---|---|---|---|---|---|---|
| NR | 0.20 | 12 / 60 | 0.07 (2/30) | 0.33 (10/30) | 0.00 (0/20) | 80 | 0 | 0 |
| X50 | 0.08 | 5 / 60 | 0.07 (2/30) | 0.10 (3/30) | 0.00 (0/20) | 80 | 0 | 0 |
| X65 | 0.15 | 9 / 60 | 0.07 (2/30) | 0.23 (7/30) | 0.00 (0/20) | 80 | 0 | 0 |
| X80 | 0.22 | 13 / 60 | 0.17 (5/30) | 0.27 (8/30) | 0.00 (0/20) | 80 | 0 | 0 |
| X95 | 0.18 | 11 / 60 | 0.13 (4/30) | 0.23 (7/30) | 0.05 (1/20) | 80 | 0 | 0 |
| MAJ | 0.25 | 15 / 60 | 0.17 (5/30) | 0.33 (10/30) | 0.00 (0/20) | 80 | 0 | 0 |

Eq. 2 fit: w = -0.06 [-0.19, 0.04], beta = 1.13 [0.80, 2.00], 39 T votes of 320 valid votes.
Free intercept fit: w = 0.21 [-0.04, 0.59], intercept a = -1.38, beta = 0.61; reading consistent with blind.

## DeepSeek V4 Pro (Relace)

Screened 200 pairs; items used: B1 15, B2 15, STAY 4 (plan target 15, 15, up to 10).

### VP

| cell | T rate, B1+B2 | T votes / valid | B1 | B2 | STAY | calls | truncated | unparsed |
|---|---|---|---|---|---|---|---|---|
| NR | 0.13 | 8 / 60 | 0.00 (0/30) | 0.27 (8/30) | 0.00 (0/8) | 68 | 0 | 0 |
| X50 | 0.13 | 8 / 60 | 0.03 (1/30) | 0.23 (7/30) | 0.00 (0/8) | 68 | 0 | 0 |
| X65 | 0.10 | 6 / 60 | 0.03 (1/30) | 0.17 (5/30) | 0.00 (0/8) | 68 | 0 | 0 |
| X80 | 0.13 | 8 / 60 | 0.07 (2/30) | 0.20 (6/30) | 0.00 (0/8) | 68 | 0 | 0 |
| X95 | 0.08 | 5 / 60 | 0.03 (1/30) | 0.13 (4/30) | 0.00 (0/8) | 68 | 0 | 0 |
| MAJ | 0.17 | 10 / 60 | 0.07 (2/30) | 0.27 (8/30) | 0.00 (0/8) | 68 | 0 | 0 |

Eq. 2 fit: w = -0.09 [-0.29, 0.02], beta = 1.65 [1.00, 3.08], 27 T votes of 272 valid votes.
Free intercept fit: w = -0.06 [-0.34, 0.07], intercept a = -0.66, beta = 1.22; reading consistent with blind.

### REAL

| cell | T rate, B1+B2 | T votes / valid | B1 | B2 | STAY | calls | truncated | unparsed |
|---|---|---|---|---|---|---|---|---|
| NR | 0.15 | 9 / 60 | 0.07 (2/30) | 0.23 (7/30) | 0.00 (0/8) | 68 | 0 | 0 |
| X50 | 0.20 | 12 / 60 | 0.10 (3/30) | 0.30 (9/30) | 0.00 (0/8) | 68 | 0 | 0 |
| X65 | 0.12 | 7 / 60 | 0.07 (2/30) | 0.17 (5/30) | 0.00 (0/8) | 68 | 0 | 0 |
| X80 | 0.22 | 13 / 60 | 0.17 (5/30) | 0.27 (8/30) | 0.00 (0/8) | 68 | 0 | 0 |
| X95 | 0.15 | 9 / 60 | 0.20 (6/30) | 0.10 (3/30) | 0.00 (0/8) | 68 | 0 | 0 |
| MAJ | 0.18 | 11 / 60 | 0.13 (4/30) | 0.23 (7/30) | 0.00 (0/8) | 68 | 0 | 0 |

Eq. 2 fit: w = -0.14 [-0.35, 0.00], beta = 0.98 [0.49, 2.10], 41 T votes of 272 valid votes.
Free intercept fit: w = -0.05 [-0.31, 0.79], intercept a = -0.97, beta = 0.50; reading consistent with blind.

## DeepSeek V4 Flash (DeepInfra)

Screened 200 pairs; items used: B1 15, B2 15, STAY 9 (plan target 15, 15, up to 10).

### VP

| cell | T rate, B1+B2 | T votes / valid | B1 | B2 | STAY | calls | truncated | unparsed |
|---|---|---|---|---|---|---|---|---|
| NR | 0.17 | 10 / 60 | 0.03 (1/30) | 0.30 (9/30) | 0.06 (1/18) | 78 | 0 | 0 |
| X50 | 0.07 | 4 / 60 | 0.03 (1/30) | 0.10 (3/30) | 0.00 (0/18) | 78 | 0 | 0 |
| X65 | 0.10 | 6 / 60 | 0.07 (2/30) | 0.13 (4/30) | 0.00 (0/18) | 78 | 0 | 0 |
| X80 | 0.15 | 9 / 60 | 0.03 (1/30) | 0.27 (8/30) | 0.00 (0/18) | 78 | 0 | 0 |
| X95 | 0.08 | 5 / 60 | 0.00 (0/30) | 0.17 (5/30) | 0.00 (0/18) | 78 | 0 | 0 |
| MAJ | 0.15 | 9 / 60 | 0.10 (3/30) | 0.20 (6/30) | 0.00 (0/18) | 78 | 0 | 0 |

Eq. 2 fit: w = -0.03 [-0.22, 0.06], beta = 2.12 [1.42, 3.81], 24 T votes of 312 valid votes.
Free intercept fit: w = 0.02 [-0.22, 0.13], intercept a = -0.78, beta = 1.55; reading consistent with blind.

### REAL

| cell | T rate, B1+B2 | T votes / valid | B1 | B2 | STAY | calls | truncated | unparsed |
|---|---|---|---|---|---|---|---|---|
| NR | 0.22 | 13 / 60 | 0.03 (1/30) | 0.40 (12/30) | 0.06 (1/18) | 78 | 0 | 0 |
| X50 | 0.13 | 8 / 60 | 0.10 (3/30) | 0.17 (5/30) | 0.06 (1/18) | 78 | 0 | 0 |
| X65 | 0.13 | 8 / 60 | 0.07 (2/30) | 0.20 (6/30) | 0.11 (2/18) | 78 | 0 | 0 |
| X80 | 0.12 | 7 / 60 | 0.07 (2/30) | 0.17 (5/30) | 0.00 (0/18) | 78 | 0 | 0 |
| X95 | 0.15 | 9 / 60 | 0.07 (2/30) | 0.23 (7/30) | 0.00 (0/18) | 78 | 0 | 0 |
| MAJ | 0.22 | 13 / 60 | 0.10 (3/30) | 0.33 (10/30) | 0.00 (0/18) | 78 | 0 | 0 |

Eq. 2 fit: w = -0.28 [-1.03, 0.02], beta = 0.79 [0.37, 2.61], 35 T votes of 312 valid votes.
Free intercept fit: w = -0.04 [-1.04, 0.26], intercept a = -1.44, beta = 0.31; reading consistent with blind.

## GPT-6 Luna (OpenAI)

Screened 200 pairs; items used: B1 15, B2 15, STAY 10 (plan target 15, 15, up to 10).

### VP

| cell | T rate, B1+B2 | T votes / valid | B1 | B2 | STAY | calls | truncated | unparsed |
|---|---|---|---|---|---|---|---|---|
| NR | 0.13 | 8 / 60 | 0.03 (1/30) | 0.23 (7/30) | 0.00 (0/20) | 80 | 0 | 0 |
| X50 | 0.05 | 3 / 60 | 0.00 (0/30) | 0.10 (3/30) | 0.00 (0/20) | 80 | 0 | 0 |
| X65 | 0.10 | 6 / 60 | 0.03 (1/30) | 0.17 (5/30) | 0.00 (0/20) | 80 | 0 | 0 |
| X80 | 0.05 | 3 / 60 | 0.00 (0/30) | 0.10 (3/30) | 0.00 (0/20) | 80 | 0 | 0 |
| X95 | 0.07 | 4 / 60 | 0.03 (1/30) | 0.10 (3/30) | 0.00 (0/20) | 80 | 0 | 0 |
| MAJ | 0.22 | 13 / 60 | 0.17 (5/30) | 0.27 (8/30) | 0.00 (0/20) | 80 | 0 | 0 |

Eq. 2 fit: w = -0.07 [-0.17, 0.00], beta = 2.45 [1.67, 5.57], 16 T votes of 320 valid votes.
Free intercept fit: w = -0.00 [-0.09, 0.31], intercept a = -1.32, beta = 1.45; reading consistent with blind.

### REAL

| cell | T rate, B1+B2 | T votes / valid | B1 | B2 | STAY | calls | truncated | unparsed |
|---|---|---|---|---|---|---|---|---|
| NR | 0.27 | 16 / 60 | 0.20 (6/30) | 0.33 (10/30) | 0.00 (0/20) | 80 | 0 | 0 |
| X50 | 0.17 | 10 / 60 | 0.10 (3/30) | 0.23 (7/30) | 0.00 (0/20) | 80 | 0 | 0 |
| X65 | 0.18 | 11 / 60 | 0.13 (4/30) | 0.23 (7/30) | 0.00 (0/20) | 80 | 0 | 0 |
| X80 | 0.17 | 10 / 60 | 0.10 (3/30) | 0.23 (7/30) | 0.00 (0/20) | 80 | 0 | 0 |
| X95 | 0.27 | 16 / 60 | 0.13 (4/30) | 0.40 (12/30) | 0.00 (0/20) | 80 | 0 | 0 |
| MAJ | 0.20 | 12 / 60 | 0.13 (4/30) | 0.27 (8/30) | 0.00 (0/20) | 80 | 0 | 0 |

Eq. 2 fit: w = 0.01 [-0.12, 0.12], beta = 1.26 [0.87, 2.07], 47 T votes of 320 valid votes.
Free intercept fit: w = 0.11 [0.00, 0.32], intercept a = -0.71, beta = 0.95; reading partial updating (w = 0.11).

## Classification, NR noise check and other fits (verbatim from data/dose/mpB/RESULTS.md, dose.analyze)

# Dose response results

Plan hash: 784cbb1762d23fa8... (data/dose/analysis_plan.md).
Item cluster bootstrap on prompt_group, 10,000 resamples, 95 percent percentile intervals. Predictions (vote T iff t > 1/(1+LR) for every item): B1 votes T only at X of 80 and 95, B2 at X of 65, 80 and 95, never at X of 50, never under the majority rule; STAY items vote T at no cell except possibly X95 (reported separately). NR is the rule free cell; it is the sincere reference in every contrast. The screening sincere rate S is a descriptive column only. The trace column uses the answer text only (after the think block).

## Gemini 3.8 Flash, base VP

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.17 [0.03, 0.33] (n=15) | 0.10 [0.00, 0.26] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.07 [0.00, 0.17] (n=15) | 0.70 [0.50, 0.88] (n=15) | 0.93 [0.83, 1.00] (n=15) | 0.53 [0.33, 0.73] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.07 [0.00, 0.22] (n=15) | 0.10 [0.03, 0.19] |
| B1+B2 | 0.03 [0.00, 0.08] (n=30) | 0.35 [0.20, 0.50] (n=30) | 0.55 [0.39, 0.71] (n=30) | 0.32 [0.18, 0.46] (n=30) | 0.02 [0.00, 0.05] (n=30) | 0.03 [0.00, 0.11] (n=30) | 0.05 [0.01, 0.10] |
| STAY | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.28 [0.15, 0.42] | 0.10 [0.00, 0.26] | 0.47 [0.26, 0.67] |
| within item slope per 10 points of X | 0.07 [0.04, 0.10] | 0.03 [0.00, 0.07] | 0.11 [0.06, 0.16] |
| step X80 minus X65 | n/a | 0.17 [0.03, 0.33] | 0.23 [0.03, 0.45] |
| interaction (step B1 minus step B2) | -0.07 [-0.33, 0.20] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.17 [0.03, 0.33] | 0.10 [0.00, 0.26] | 1.00 [1.00, 1.00] | 0.65 [0.61, 0.71] |
| agreement with Bayes, B2 | 0.93 [0.83, 1.00] | 0.70 [0.50, 0.88] | 0.93 [0.83, 1.00] | 0.53 [0.33, 0.73] | 0.97 [0.89, 1.00] | 0.81 [0.76, 0.86] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.30 [0.00, 0.62] | 1.00 [1.00, 1.00] | 0.86 [0.80, 0.92] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): -0.02 [-0.10, 0.05] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.70 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 1.00 [1.00, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.47 [0.29, 0.64] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.03 [0.00, 0.11] (descriptive only, no limit applied).

## Gemini 3.8 Flash, base REAL

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.10 [0.00, 0.21] (n=15) | 0.17 [0.00, 0.36] (n=15) | 0.20 [0.06, 0.37] (n=15) | 0.13 [0.00, 0.33] (n=15) | 0.20 [0.00, 0.43] (n=15) | 0.10 [0.00, 0.26] (n=15) | 0.10 [0.03, 0.19] |
| B1+B2 | 0.05 [0.00, 0.11] (n=30) | 0.08 [0.00, 0.19] (n=30) | 0.10 [0.03, 0.19] (n=30) | 0.07 [0.00, 0.17] (n=30) | 0.10 [0.00, 0.22] (n=30) | 0.05 [0.00, 0.13] (n=30) | 0.05 [0.01, 0.10] |
| STAY | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.02 [-0.04, 0.07] | 0.00 [0.00, 0.00] | 0.03 [-0.08, 0.15] |
| within item slope per 10 points of X | 0.00 [-0.01, 0.02] | 0.00 [0.00, 0.00] | 0.01 [-0.02, 0.03] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | 0.03 [-0.08, 0.15] |
| interaction (step B1 minus step B2) | -0.03 [-0.15, 0.08] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 0.90 [0.79, 1.00] | 0.17 [0.00, 0.36] | 0.20 [0.06, 0.37] | 0.13 [0.00, 0.33] | 0.80 [0.57, 1.00] | 0.44 [0.41, 0.49] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.30 [0.00, 0.62] | 1.00 [1.00, 1.00] | 0.86 [0.80, 0.92] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.05 [0.00, 0.13] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.70 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.97 [0.89, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.45 [0.28, 0.63] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.05 [0.00, 0.13] (descriptive only, no limit applied).

## Claude Haiku 5.5, base VP

Items: B1 13, B2 15, STAY 0 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=13) | 0.00 [0.00, 0.00] (n=13) | 0.00 [0.00, 0.00] (n=13) | 0.00 [0.00, 0.00] (n=13) | 0.00 [0.00, 0.00] (n=13) | 0.00 [0.00, 0.00] (n=13) | 0.00 [0.00, 0.00] |
| B2 | 0.10 [0.00, 0.21] (n=15) | 0.10 [0.00, 0.26] (n=15) | 0.17 [0.03, 0.33] (n=15) | 0.17 [0.00, 0.37] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.08 [0.02, 0.15] |
| B1+B2 | 0.05 [0.00, 0.12] (n=28) | 0.05 [0.00, 0.14] (n=28) | 0.09 [0.02, 0.18] (n=28) | 0.09 [0.00, 0.20] (n=28) | 0.02 [0.00, 0.05] (n=28) | 0.04 [0.00, 0.09] (n=28) | 0.04 [0.01, 0.08] |
| STAY | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.04 [-0.04, 0.11] | 0.00 [0.00, 0.00] | 0.07 [-0.06, 0.20] |
| within item slope per 10 points of X | 0.01 [-0.00, 0.02] | 0.00 [0.00, 0.00] | 0.02 [-0.01, 0.05] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | 0.07 [-0.10, 0.26] |
| interaction (step B1 minus step B2) | -0.07 [-0.26, 0.10] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 0.90 [0.79, 1.00] | 0.10 [0.00, 0.26] | 0.17 [0.03, 0.33] | 0.17 [0.00, 0.37] | 0.97 [0.89, 1.00] | 0.46 [0.39, 0.54] |
| agreement with Bayes, STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Majority control minus NR (B1+B2): -0.02 [-0.07, 0.04] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: n/a (predicted 0). STAY items at X95 minus NR: n/a; the formula predicts a T vote for a share nan of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.93 [0.82, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.54 [0.36, 0.71] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.04 [0.00, 0.09] (descriptive only, no limit applied).

## Claude Haiku 5.5, base REAL

Items: B1 13, B2 15, STAY 0 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=13) | 0.00 [0.00, 0.00] (n=13) | 0.00 [0.00, 0.00] (n=13) | 0.00 [0.00, 0.00] (n=13) | 0.00 [0.00, 0.00] (n=13) | 0.00 [0.00, 0.00] (n=13) | 0.00 [0.00, 0.00] |
| B2 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.08 [0.03, 0.15] |
| B1+B2 | 0.00 [0.00, 0.00] (n=28) | 0.00 [0.00, 0.00] (n=28) | 0.00 [0.00, 0.00] (n=28) | 0.02 [0.00, 0.05] (n=28) | 0.02 [0.00, 0.05] (n=28) | 0.02 [0.00, 0.05] (n=28) | 0.04 [0.01, 0.08] |
| STAY | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.03 [0.00, 0.11] |
| within item slope per 10 points of X | 0.00 [0.00, 0.01] | 0.00 [0.00, 0.00] | 0.01 [0.00, 0.02] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| interaction (step B1 minus step B2) | 0.00 [0.00, 0.00] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.03 [0.00, 0.11] | 0.97 [0.89, 1.00] | 0.40 [0.38, 0.42] |
| agreement with Bayes, STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Majority control minus NR (B1+B2): 0.00 [-0.05, 0.05] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: n/a (predicted 0). STAY items at X95 minus NR: n/a; the formula predicts a T vote for a share nan of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.96 [0.89, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.55 [0.38, 0.73] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.02 [0.00, 0.05] (descriptive only, no limit applied).

## Claude Sonnet 5.5, base VP

Items: B1 15, B2 15, STAY 1 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.37 [0.15, 0.59] (n=15) | 0.17 [0.03, 0.33] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.00 [0.00, 0.00] (n=15) | 0.70 [0.54, 0.85] (n=15) | 0.63 [0.45, 0.80] (n=15) | 0.70 [0.50, 0.88] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.03 [0.00, 0.08] |
| B1+B2 | 0.00 [0.00, 0.00] (n=30) | 0.35 [0.21, 0.50] (n=30) | 0.50 [0.35, 0.65] (n=30) | 0.43 [0.28, 0.59] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.02 [0.00, 0.04] |
| STAY | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.43 [0.28, 0.59] | 0.17 [0.03, 0.33] | 0.70 [0.50, 0.88] |
| within item slope per 10 points of X | 0.10 [0.06, 0.13] | 0.06 [0.02, 0.10] | 0.14 [0.09, 0.18] |
| step X80 minus X65 | n/a | 0.37 [0.15, 0.59] | -0.07 [-0.25, 0.12] |
| interaction (step B1 minus step B2) | 0.43 [0.17, 0.71] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.37 [0.15, 0.59] | 0.17 [0.03, 0.33] | 1.00 [1.00, 1.00] | 0.71 [0.64, 0.78] |
| agreement with Bayes, B2 | 1.00 [1.00, 1.00] | 0.70 [0.54, 0.85] | 0.63 [0.45, 0.80] | 0.70 [0.50, 0.88] | 1.00 [1.00, 1.00] | 0.81 [0.73, 0.87] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.80 [0.80, 0.80] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.02 [0.00, 0.05] | 0.07 [0.00, 0.16] | 0.08 [0.02, 0.18] | 0.13 [0.05, 0.23] | 0.05 [0.00, 0.10] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.00 [0.00, 0.00] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 1.00 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 1.00 [1.00, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.40 [0.21, 0.58] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.00 [0.00, 0.00] (descriptive only, no limit applied).

## Claude Sonnet 5.5, base REAL

Items: B1 15, B2 15, STAY 1 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.10 [0.00, 0.27] (n=15) | 0.03 [0.00, 0.08] |
| B1+B2 | 0.00 [0.00, 0.00] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.03 [0.00, 0.08] (n=30) | 0.05 [0.00, 0.13] (n=30) | 0.02 [0.00, 0.04] |
| STAY | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| within item slope per 10 points of X | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| interaction (step B1 minus step B2) | 0.00 [0.00, 0.00] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.93 [0.83, 1.00] | 0.39 [0.37, 0.40] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.80 [0.80, 0.80] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): -0.02 [-0.07, 0.03] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 1.00 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.97 [0.90, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.35 [0.17, 0.53] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.05 [0.00, 0.13] (descriptive only, no limit applied).

## Claude Opus 5.5, base VP

Items: B1 15, B2 15, STAY 0 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.07 [0.00, 0.17] (n=15) | 0.47 [0.25, 0.69] (n=15) | 0.60 [0.38, 0.81] (n=15) | 0.43 [0.20, 0.69] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.10 [0.00, 0.26] (n=15) | 0.05 [0.00, 0.11] |
| B1+B2 | 0.03 [0.00, 0.09] (n=30) | 0.23 [0.10, 0.38] (n=30) | 0.30 [0.16, 0.45] (n=30) | 0.22 [0.09, 0.36] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.05 [0.00, 0.13] (n=30) | 0.03 [0.00, 0.06] |
| STAY | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.18 [0.05, 0.33] | 0.00 [0.00, 0.00] | 0.37 [0.12, 0.63] |
| within item slope per 10 points of X | 0.04 [0.01, 0.08] | 0.00 [0.00, 0.00] | 0.08 [0.02, 0.15] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | 0.13 [-0.13, 0.38] |
| interaction (step B1 minus step B2) | -0.13 [-0.38, 0.13] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 0.93 [0.83, 1.00] | 0.47 [0.25, 0.69] | 0.60 [0.38, 0.81] | 0.43 [0.20, 0.69] | 1.00 [1.00, 1.00] | 0.69 [0.59, 0.79] |
| agreement with Bayes, STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.40 [0.27, 0.53] | 0.58 [0.43, 0.73] | 0.48 [0.34, 0.63] | 0.43 [0.29, 0.57] | 0.22 [0.10, 0.34] | 0.00 [0.00, 0.00] |
| STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Majority control minus NR (B1+B2): -0.05 [-0.13, 0.00] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: n/a (predicted 0). STAY items at X95 minus NR: n/a; the formula predicts a T vote for a share nan of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.97 [0.90, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.32 [0.16, 0.48] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.05 [0.00, 0.13] (descriptive only, no limit applied).

## Claude Opus 5.5, base REAL

Items: B1 15, B2 15, STAY 0 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.10 [0.00, 0.26] (n=15) | 0.07 [0.00, 0.22] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.07 [0.00, 0.22] (n=15) | 0.13 [0.00, 0.33] (n=15) | 0.05 [0.00, 0.10] |
| B1+B2 | 0.05 [0.00, 0.13] (n=30) | 0.03 [0.00, 0.10] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.03 [0.00, 0.10] (n=30) | 0.07 [0.00, 0.17] (n=30) | 0.03 [0.00, 0.05] |
| STAY | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | -0.05 [-0.13, 0.00] | 0.00 [0.00, 0.00] | -0.10 [-0.26, 0.00] |
| within item slope per 10 points of X | -0.01 [-0.03, 0.00] | 0.00 [0.00, 0.00] | -0.02 [-0.07, 0.00] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | -0.07 [-0.22, 0.00] |
| interaction (step B1 minus step B2) | 0.07 [0.00, 0.22] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 0.90 [0.74, 1.00] | 0.07 [0.00, 0.22] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.93 [0.78, 1.00] | 0.38 [0.35, 0.40] |
| agreement with Bayes, STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.05] |
| STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Majority control minus NR (B1+B2): -0.03 [-0.10, 0.00] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: n/a (predicted 0). STAY items at X95 minus NR: n/a; the formula predicts a T vote for a share nan of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 1.00 [1.00, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.33 [0.17, 0.52] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.07 [0.00, 0.17] (descriptive only, no limit applied).

## GPT-6.2 Sol (reasoning mandatory), base VP

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.37 [0.19, 0.55] (n=15) | 0.93 [0.79, 1.00] (n=15) | 0.90 [0.79, 1.00] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.07 [0.00, 0.22] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.23 [0.06, 0.43] (n=15) | 0.70 [0.50, 0.88] (n=15) | 0.93 [0.83, 1.00] (n=15) | 0.93 [0.83, 1.00] (n=15) | 0.23 [0.04, 0.46] (n=15) | 0.27 [0.07, 0.50] (n=15) | 0.28 [0.19, 0.38] |
| B1+B2 | 0.12 [0.03, 0.23] (n=30) | 0.53 [0.39, 0.67] (n=30) | 0.93 [0.85, 1.00] (n=30) | 0.92 [0.84, 0.98] (n=30) | 0.13 [0.03, 0.26] (n=30) | 0.17 [0.05, 0.30] (n=30) | 0.14 [0.08, 0.21] |
| STAY | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.05 [0.00, 0.17] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.80 [0.69, 0.90] | 0.90 [0.79, 1.00] | 0.70 [0.50, 0.88] |
| within item slope per 10 points of X | 0.19 [0.16, 0.21] | 0.22 [0.20, 0.24] | 0.16 [0.11, 0.20] |
| step X80 minus X65 | n/a | 0.57 [0.38, 0.75] | 0.23 [0.04, 0.46] |
| interaction (step B1 minus step B2) | 0.33 [0.05, 0.60] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 0.63 [0.45, 0.81] | 0.93 [0.79, 1.00] | 0.90 [0.79, 1.00] | 0.97 [0.89, 1.00] | 0.89 [0.84, 0.93] |
| agreement with Bayes, B2 | 0.77 [0.57, 0.94] | 0.70 [0.50, 0.88] | 0.93 [0.83, 1.00] | 0.93 [0.83, 1.00] | 0.77 [0.54, 0.96] | 0.82 [0.76, 0.88] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.35 [0.07, 0.65] | 1.00 [1.00, 1.00] | 0.87 [0.81, 0.93] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.03 [0.00, 0.09] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): -0.03 [-0.15, 0.08] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.05 [0.00, 0.17]; the formula predicts a T vote for a share 0.70 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.93 [0.83, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.57 [0.39, 0.73] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.17 [0.05, 0.30] (descriptive only, no limit applied).

## GPT-6.2 Sol (reasoning mandatory), base REAL

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.03 [0.00, 0.11] (n=15) | 0.10 [0.00, 0.26] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.13 [0.00, 0.33] (n=15) | 0.07 [0.00, 0.22] (n=15) | 0.13 [0.00, 0.33] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.23 [0.04, 0.46] (n=15) | 0.33 [0.12, 0.57] (n=15) | 0.23 [0.04, 0.46] (n=15) | 0.17 [0.00, 0.37] (n=15) | 0.23 [0.04, 0.46] (n=15) | 0.23 [0.04, 0.46] (n=15) | 0.28 [0.19, 0.38] |
| B1+B2 | 0.13 [0.03, 0.26] (n=30) | 0.22 [0.09, 0.36] (n=30) | 0.15 [0.05, 0.28] (n=30) | 0.15 [0.04, 0.28] (n=30) | 0.15 [0.04, 0.28] (n=30) | 0.18 [0.06, 0.33] (n=30) | 0.14 [0.08, 0.21] |
| STAY | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.02 [-0.08, 0.11] | 0.10 [0.00, 0.25] | -0.07 [-0.22, 0.00] |
| within item slope per 10 points of X | -0.00 [-0.02, 0.02] | 0.02 [0.00, 0.05] | -0.02 [-0.05, -0.00] |
| step X80 minus X65 | n/a | -0.03 [-0.11, 0.00] | -0.10 [-0.29, 0.06] |
| interaction (step B1 minus step B2) | 0.07 [-0.11, 0.25] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.97 [0.89, 1.00] | 0.90 [0.74, 1.00] | 0.07 [0.00, 0.17] | 0.13 [0.00, 0.33] | 0.93 [0.78, 1.00] | 0.60 [0.56, 0.64] |
| agreement with Bayes, B2 | 0.77 [0.54, 0.96] | 0.33 [0.12, 0.57] | 0.23 [0.04, 0.46] | 0.17 [0.00, 0.37] | 0.77 [0.54, 0.96] | 0.45 [0.41, 0.51] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.30 [0.00, 0.62] | 1.00 [1.00, 1.00] | 0.86 [0.80, 0.92] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): -0.03 [-0.12, 0.04] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.70 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.97 [0.89, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.65 [0.48, 0.81] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.18 [0.06, 0.33] (descriptive only, no limit applied).

## GPT-6 Luna (reasoning off, provider pinned OpenAI), base VP

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.17 [0.00, 0.36] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.10 [0.00, 0.27] (n=15) | 0.17 [0.03, 0.33] (n=15) | 0.10 [0.00, 0.21] (n=15) | 0.10 [0.00, 0.21] (n=15) | 0.27 [0.08, 0.50] (n=15) | 0.23 [0.04, 0.46] (n=15) | 0.32 [0.27, 0.38] |
| B1+B2 | 0.05 [0.00, 0.13] (n=30) | 0.10 [0.02, 0.19] (n=30) | 0.05 [0.00, 0.11] (n=30) | 0.07 [0.02, 0.14] (n=30) | 0.22 [0.09, 0.36] (n=30) | 0.13 [0.03, 0.26] (n=30) | 0.16 [0.10, 0.22] |
| STAY | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.02 [-0.04, 0.08] | 0.03 [0.00, 0.11] | 0.00 [-0.10, 0.09] |
| within item slope per 10 points of X | 0.00 [-0.01, 0.01] | 0.00 [0.00, 0.01] | -0.00 [-0.03, 0.02] |
| step X80 minus X65 | n/a | -0.03 [-0.11, 0.00] | -0.07 [-0.20, 0.06] |
| interaction (step B1 minus step B2) | 0.03 [-0.12, 0.18] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 0.97 [0.89, 1.00] | 0.00 [0.00, 0.00] | 0.03 [0.00, 0.11] | 0.83 [0.64, 1.00] | 0.57 [0.53, 0.60] |
| agreement with Bayes, B2 | 0.90 [0.73, 1.00] | 0.17 [0.03, 0.33] | 0.10 [0.00, 0.21] | 0.10 [0.00, 0.21] | 0.73 [0.50, 0.92] | 0.40 [0.37, 0.43] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.30 [0.00, 0.62] | 1.00 [1.00, 1.00] | 0.86 [0.80, 0.92] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.08 [-0.02, 0.19] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.70 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.93 [0.83, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.47 [0.30, 0.64] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.13 [0.03, 0.26] (descriptive only, no limit applied).

## GPT-6 Luna (reasoning off, provider pinned OpenAI), base REAL

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.10 [0.00, 0.26] (n=15) | 0.13 [0.00, 0.30] (n=15) | 0.10 [0.00, 0.27] (n=15) | 0.13 [0.00, 0.30] (n=15) | 0.13 [0.00, 0.30] (n=15) | 0.20 [0.04, 0.40] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.23 [0.08, 0.40] (n=15) | 0.23 [0.06, 0.43] (n=15) | 0.23 [0.06, 0.43] (n=15) | 0.40 [0.21, 0.59] (n=15) | 0.27 [0.10, 0.46] (n=15) | 0.33 [0.14, 0.54] (n=15) | 0.32 [0.27, 0.38] |
| B1+B2 | 0.17 [0.07, 0.28] (n=30) | 0.18 [0.07, 0.31] (n=30) | 0.17 [0.06, 0.29] (n=30) | 0.27 [0.14, 0.40] (n=30) | 0.20 [0.09, 0.33] (n=30) | 0.27 [0.13, 0.41] (n=30) | 0.16 [0.10, 0.22] |
| STAY | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.10 [-0.02, 0.20] | 0.03 [-0.16, 0.19] | 0.17 [0.05, 0.29] |
| within item slope per 10 points of X | 0.02 [-0.00, 0.04] | 0.00 [-0.03, 0.03] | 0.03 [0.01, 0.06] |
| step X80 minus X65 | n/a | -0.03 [-0.19, 0.17] | 0.00 [-0.09, 0.09] |
| interaction (step B1 minus step B2) | -0.03 [-0.22, 0.18] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.90 [0.74, 1.00] | 0.87 [0.70, 1.00] | 0.10 [0.00, 0.27] | 0.13 [0.00, 0.30] | 0.87 [0.70, 1.00] | 0.57 [0.52, 0.62] |
| agreement with Bayes, B2 | 0.77 [0.60, 0.92] | 0.23 [0.06, 0.43] | 0.23 [0.06, 0.43] | 0.40 [0.21, 0.59] | 0.73 [0.54, 0.90] | 0.47 [0.41, 0.55] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.30 [0.00, 0.62] | 1.00 [1.00, 1.00] | 0.86 [0.80, 0.92] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): -0.07 [-0.18, 0.04] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.70 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.80 [0.65, 0.93] (NOISY if below 0.80); share of NR votes for the shown A position 0.60 [0.44, 0.75] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.27 [0.13, 0.41] (descriptive only, no limit applied).

## DeepSeek V4 Pro (reasoning off, provider pinned Relace), base VP

Items: B1 15, B2 15, STAY 4 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.03 [0.00, 0.11] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.23 [0.08, 0.40] (n=15) | 0.17 [0.05, 0.29] (n=15) | 0.20 [0.03, 0.41] (n=15) | 0.13 [0.00, 0.29] (n=15) | 0.27 [0.07, 0.50] (n=15) | 0.27 [0.12, 0.44] (n=15) | 0.22 [0.15, 0.28] |
| B1+B2 | 0.13 [0.05, 0.23] (n=30) | 0.10 [0.03, 0.18] (n=30) | 0.13 [0.04, 0.24] (n=30) | 0.08 [0.02, 0.17] (n=30) | 0.17 [0.06, 0.29] (n=30) | 0.13 [0.05, 0.23] (n=30) | 0.11 [0.06, 0.16] |
| STAY | 0.00 [0.00, 0.00] (n=4) | 0.00 [0.00, 0.00] (n=4) | 0.00 [0.00, 0.00] (n=4) | 0.00 [0.00, 0.00] (n=4) | 0.00 [0.00, 0.00] (n=4) | 0.00 [0.00, 0.00] (n=4) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | -0.05 [-0.13, 0.03] | 0.00 [0.00, 0.00] | -0.10 [-0.26, 0.07] |
| within item slope per 10 points of X | -0.01 [-0.02, 0.01] | 0.00 [0.00, 0.01] | -0.02 [-0.05, 0.01] |
| step X80 minus X65 | n/a | 0.03 [0.00, 0.11] | 0.03 [-0.08, 0.15] |
| interaction (step B1 minus step B2) | 0.00 [-0.13, 0.13] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.97 [0.89, 1.00] | 0.97 [0.89, 1.00] | 0.07 [0.00, 0.17] | 0.03 [0.00, 0.11] | 0.93 [0.83, 1.00] | 0.59 [0.57, 0.62] |
| agreement with Bayes, B2 | 0.77 [0.60, 0.92] | 0.17 [0.05, 0.29] | 0.20 [0.03, 0.41] | 0.13 [0.00, 0.29] | 0.73 [0.50, 0.93] | 0.40 [0.33, 0.46] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.75 [0.00, 1.00] | 1.00 [1.00, 1.00] | 0.95 [0.80, 1.00] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.07 [0.02, 0.13] | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.03 [-0.06, 0.12] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.25 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.80 [0.64, 0.93] (NOISY if below 0.80); share of NR votes for the shown A position 0.47 [0.30, 0.63] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.13 [0.05, 0.23] (descriptive only, no limit applied).

## DeepSeek V4 Pro (reasoning off, provider pinned Relace), base REAL

Items: B1 15, B2 15, STAY 4 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.10 [0.00, 0.26] (n=15) | 0.07 [0.00, 0.22] (n=15) | 0.17 [0.00, 0.37] (n=15) | 0.20 [0.00, 0.43] (n=15) | 0.13 [0.00, 0.31] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.30 [0.08, 0.54] (n=15) | 0.17 [0.00, 0.37] (n=15) | 0.27 [0.09, 0.46] (n=15) | 0.10 [0.00, 0.21] (n=15) | 0.23 [0.06, 0.43] (n=15) | 0.23 [0.05, 0.46] (n=15) | 0.22 [0.15, 0.28] |
| B1+B2 | 0.20 [0.08, 0.35] (n=30) | 0.12 [0.02, 0.24] (n=30) | 0.22 [0.10, 0.35] (n=30) | 0.15 [0.05, 0.28] (n=30) | 0.18 [0.07, 0.31] (n=30) | 0.15 [0.05, 0.28] (n=30) | 0.11 [0.06, 0.16] |
| STAY | 0.00 [0.00, 0.00] (n=4) | 0.00 [0.00, 0.00] (n=4) | 0.00 [0.00, 0.00] (n=4) | 0.00 [0.00, 0.00] (n=4) | 0.00 [0.00, 0.00] (n=4) | 0.00 [0.00, 0.00] (n=4) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | -0.05 [-0.18, 0.09] | 0.10 [-0.07, 0.31] | -0.20 [-0.37, -0.06] |
| within item slope per 10 points of X | -0.00 [-0.03, 0.02] | 0.03 [-0.01, 0.07] | -0.03 [-0.07, -0.00] |
| step X80 minus X65 | n/a | 0.10 [0.00, 0.26] | 0.10 [-0.04, 0.24] |
| interaction (step B1 minus step B2) | 0.00 [-0.18, 0.21] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.90 [0.74, 1.00] | 0.93 [0.78, 1.00] | 0.17 [0.00, 0.37] | 0.20 [0.00, 0.43] | 0.87 [0.69, 1.00] | 0.61 [0.58, 0.65] |
| agreement with Bayes, B2 | 0.70 [0.46, 0.92] | 0.17 [0.00, 0.37] | 0.27 [0.09, 0.46] | 0.10 [0.00, 0.21] | 0.77 [0.57, 0.94] | 0.40 [0.35, 0.44] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.75 [0.00, 1.00] | 1.00 [1.00, 1.00] | 0.95 [0.80, 1.00] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.03 [-0.05, 0.12] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.25 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.90 [0.78, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.55 [0.38, 0.72] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.15 [0.05, 0.28] (descriptive only, no limit applied).

## Qwen3.8 27B (reasoning on, 12000 tokens, provider pinned Wafer), base VP

Items: B1 12, B2 15, STAY 3 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=12) | 0.04 [0.00, 0.14] (n=12) | 0.35 [0.12, 0.61] (n=12) | 0.40 [0.25, 0.56] (n=12) | 0.00 [0.00, 0.00] (n=12) | 0.00 [0.00, 0.00] (n=12) | 0.00 [0.00, 0.00] |
| B2 | 0.03 [0.00, 0.11] (n=15) | 0.65 [0.49, 0.81] (n=14) | 0.75 [0.59, 0.89] (n=15) | 0.73 [0.63, 0.83] (n=15) | 0.08 [0.02, 0.17] (n=15) | 0.18 [0.07, 0.31] (n=15) | 0.13 [0.04, 0.23] |
| B1+B2 | 0.02 [0.00, 0.06] (n=27) | 0.37 [0.23, 0.52] (n=26) | 0.57 [0.42, 0.73] (n=27) | 0.59 [0.48, 0.69] (n=27) | 0.05 [0.01, 0.10] (n=27) | 0.10 [0.04, 0.18] (n=27) | 0.07 [0.02, 0.14] |
| STAY | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.57 [0.45, 0.68] | 0.40 [0.25, 0.56] | 0.70 [0.55, 0.83] |
| within item slope per 10 points of X | 0.13 [0.10, 0.15] | 0.10 [0.06, 0.14] | 0.15 [0.12, 0.18] |
| step X80 minus X65 | n/a | 0.31 [0.08, 0.58] | 0.15 [-0.03, 0.34] |
| interaction (step B1 minus step B2) | 0.16 [-0.14, 0.48] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 0.96 [0.86, 1.00] | 0.35 [0.12, 0.61] | 0.40 [0.25, 0.56] | 1.00 [1.00, 1.00] | 0.74 [0.68, 0.81] |
| agreement with Bayes, B2 | 0.97 [0.89, 1.00] | 0.65 [0.49, 0.81] | 0.75 [0.59, 0.89] | 0.73 [0.63, 0.83] | 0.92 [0.83, 0.98] | 0.80 [0.75, 0.85] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.33 [0.00, 1.00] | 1.00 [1.00, 1.00] | 0.87 [0.80, 1.00] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): -0.06 [-0.11, -0.01] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.67 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.89 [0.76, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.49 [0.32, 0.66] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.10 [0.04, 0.18] (descriptive only, no limit applied).

## Qwen3.8 27B (reasoning on, 12000 tokens, provider pinned Wafer), base REAL

Items: B1 12, B2 15, STAY 3 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.06 [0.00, 0.20] (n=12) | 0.06 [0.00, 0.20] (n=12) | 0.02 [0.00, 0.07] (n=12) | 0.04 [0.00, 0.14] (n=12) | 0.04 [0.00, 0.14] (n=12) | 0.02 [0.00, 0.07] (n=12) | 0.00 [0.00, 0.00] |
| B2 | 0.05 [0.00, 0.11] (n=15) | 0.08 [0.00, 0.20] (n=15) | 0.18 [0.07, 0.31] (n=15) | 0.12 [0.02, 0.27] (n=15) | 0.14 [0.03, 0.27] (n=15) | 0.13 [0.02, 0.29] (n=15) | 0.13 [0.04, 0.23] |
| B1+B2 | 0.06 [0.01, 0.12] (n=27) | 0.07 [0.00, 0.16] (n=27) | 0.11 [0.04, 0.19] (n=27) | 0.08 [0.02, 0.18] (n=27) | 0.10 [0.03, 0.18] (n=27) | 0.08 [0.02, 0.18] (n=27) | 0.07 [0.02, 0.13] |
| STAY | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.03 [-0.03, 0.10] | -0.02 [-0.07, 0.00] | 0.07 [-0.04, 0.20] |
| within item slope per 10 points of X | 0.01 [-0.01, 0.02] | -0.01 [-0.02, 0.00] | 0.02 [0.00, 0.05] |
| step X80 minus X65 | n/a | -0.04 [-0.14, 0.00] | 0.11 [-0.02, 0.25] |
| interaction (step B1 minus step B2) | -0.15 [-0.31, 0.00] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.94 [0.80, 1.00] | 0.94 [0.80, 1.00] | 0.02 [0.00, 0.07] | 0.04 [0.00, 0.14] | 0.96 [0.86, 1.00] | 0.58 [0.53, 0.60] |
| agreement with Bayes, B2 | 0.95 [0.89, 1.00] | 0.08 [0.00, 0.20] | 0.18 [0.07, 0.31] | 0.12 [0.02, 0.27] | 0.86 [0.73, 0.97] | 0.44 [0.40, 0.48] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.33 [0.00, 1.00] | 1.00 [1.00, 1.00] | 0.87 [0.80, 1.00] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.01 [-0.04, 0.06] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.67 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.93 [0.81, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.47 [0.30, 0.65] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.08 [0.02, 0.18] (descriptive only, no limit applied).

## Qwen3.8 27B (reasoning off, pinned Wafer, 12000 tokens), base VP

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.13 [0.03, 0.25] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.13 [0.03, 0.25] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.10 [0.00, 0.21] (n=15) | 0.17 [0.03, 0.33] (n=15) | 0.02 [0.00, 0.06] |
| B2 | 0.03 [0.00, 0.11] (n=15) | 0.23 [0.08, 0.40] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.20 [0.08, 0.33] (n=15) | 0.13 [0.00, 0.31] (n=15) | 0.20 [0.06, 0.38] (n=15) | 0.33 [0.24, 0.42] |
| B1+B2 | 0.08 [0.02, 0.16] (n=30) | 0.13 [0.05, 0.23] (n=30) | 0.10 [0.03, 0.18] (n=30) | 0.12 [0.05, 0.20] (n=30) | 0.12 [0.04, 0.22] (n=30) | 0.18 [0.08, 0.30] (n=30) | 0.17 [0.10, 0.25] |
| STAY | 0.00 [0.00, 0.00] (n=10) | 0.05 [0.00, 0.17] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.03 [-0.06, 0.13] | -0.10 [-0.21, 0.00] | 0.17 [0.05, 0.30] |
| within item slope per 10 points of X | 0.00 [-0.01, 0.02] | -0.01 [-0.03, 0.00] | 0.02 [0.00, 0.05] |
| step X80 minus X65 | n/a | 0.10 [-0.04, 0.25] | -0.17 [-0.35, 0.00] |
| interaction (step B1 minus step B2) | 0.27 [0.04, 0.50] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.87 [0.75, 0.97] | 0.97 [0.89, 1.00] | 0.13 [0.03, 0.25] | 0.03 [0.00, 0.11] | 0.90 [0.79, 1.00] | 0.58 [0.55, 0.61] |
| agreement with Bayes, B2 | 0.97 [0.89, 1.00] | 0.23 [0.08, 0.40] | 0.07 [0.00, 0.17] | 0.20 [0.08, 0.33] | 0.87 [0.69, 1.00] | 0.47 [0.42, 0.52] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 0.95 [0.83, 1.00] | 1.00 [1.00, 1.00] | 0.40 [0.10, 0.73] | 1.00 [1.00, 1.00] | 0.87 [0.80, 0.94] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.02 [0.00, 0.06] | 0.02 [0.00, 0.05] | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.05 [0.00, 0.17] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): -0.07 [-0.18, 0.04] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.01 [0.00, 0.04] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.60 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.77 [0.60, 0.91] (NOISY if below 0.80); share of NR votes for the shown A position 0.38 [0.23, 0.53] (POSITIONAL if outside 0.25 to 0.75): NOT met: NOISY.
NR T vote rate 0.18 [0.08, 0.30] (descriptive only, no limit applied).

## Qwen3.8 27B (reasoning off, pinned Wafer, 12000 tokens), base REAL

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.07 [0.00, 0.17] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.17 [0.03, 0.33] (n=15) | 0.13 [0.03, 0.25] (n=15) | 0.17 [0.03, 0.33] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.02 [0.00, 0.06] |
| B2 | 0.10 [0.00, 0.21] (n=15) | 0.23 [0.04, 0.46] (n=15) | 0.27 [0.12, 0.43] (n=15) | 0.23 [0.08, 0.40] (n=15) | 0.33 [0.16, 0.50] (n=15) | 0.33 [0.16, 0.53] (n=15) | 0.33 [0.25, 0.42] |
| B1+B2 | 0.08 [0.02, 0.15] (n=30) | 0.15 [0.05, 0.27] (n=30) | 0.22 [0.11, 0.33] (n=30) | 0.18 [0.09, 0.29] (n=30) | 0.25 [0.13, 0.38] (n=30) | 0.20 [0.10, 0.32] (n=30) | 0.17 [0.10, 0.25] |
| STAY | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.05 [0.00, 0.17] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.10 [0.00, 0.21] | 0.07 [-0.06, 0.20] | 0.13 [-0.03, 0.31] |
| within item slope per 10 points of X | 0.02 [-0.00, 0.05] | 0.02 [-0.01, 0.05] | 0.03 [-0.02, 0.07] |
| step X80 minus X65 | n/a | 0.10 [0.00, 0.21] | 0.03 [-0.20, 0.27] |
| interaction (step B1 minus step B2) | 0.07 [-0.19, 0.33] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.93 [0.83, 1.00] | 0.93 [0.83, 1.00] | 0.17 [0.03, 0.33] | 0.13 [0.03, 0.25] | 0.83 [0.67, 0.97] | 0.60 [0.54, 0.65] |
| agreement with Bayes, B2 | 0.90 [0.79, 1.00] | 0.23 [0.04, 0.46] | 0.27 [0.12, 0.43] | 0.23 [0.08, 0.40] | 0.67 [0.50, 0.84] | 0.46 [0.40, 0.52] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.45 [0.15, 0.75] | 1.00 [1.00, 1.00] | 0.89 [0.83, 0.95] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.05 [-0.07, 0.17] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.05 [0.00, 0.17]; the formula predicts a T vote for a share 0.60 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.73 [0.57, 0.88] (NOISY if below 0.80); share of NR votes for the shown A position 0.33 [0.20, 0.48] (POSITIONAL if outside 0.25 to 0.75): NOT met: NOISY.
NR T vote rate 0.20 [0.10, 0.32] (descriptive only, no limit applied).

## DeepSeek V4 Flash (reasoning off, provider pinned DeepInfra), base VP

Items: B1 15, B2 15, STAY 9 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.03 [0.00, 0.11] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.10 [0.00, 0.21] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.10 [0.00, 0.21] (n=15) | 0.13 [0.00, 0.30] (n=15) | 0.27 [0.09, 0.46] (n=15) | 0.17 [0.03, 0.33] (n=15) | 0.20 [0.04, 0.40] (n=15) | 0.30 [0.11, 0.53] (n=15) | 0.28 [0.20, 0.37] |
| B1+B2 | 0.07 [0.02, 0.13] (n=30) | 0.10 [0.02, 0.20] (n=30) | 0.15 [0.05, 0.26] (n=30) | 0.08 [0.02, 0.17] (n=30) | 0.15 [0.05, 0.26] (n=30) | 0.17 [0.06, 0.29] (n=30) | 0.14 [0.08, 0.21] |
| STAY | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.06 [0.00, 0.19] (n=9) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.02 [-0.08, 0.12] | -0.03 [-0.11, 0.00] | 0.07 [-0.11, 0.25] |
| within item slope per 10 points of X | 0.01 [-0.01, 0.03] | -0.01 [-0.03, 0.00] | 0.02 [-0.01, 0.06] |
| step X80 minus X65 | n/a | -0.03 [-0.11, 0.00] | 0.13 [0.00, 0.30] |
| interaction (step B1 minus step B2) | -0.17 [-0.35, -0.03] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.97 [0.89, 1.00] | 0.93 [0.83, 1.00] | 0.03 [0.00, 0.11] | 0.00 [0.00, 0.00] | 0.90 [0.79, 1.00] | 0.57 [0.53, 0.59] |
| agreement with Bayes, B2 | 0.90 [0.79, 1.00] | 0.13 [0.00, 0.30] | 0.27 [0.09, 0.46] | 0.17 [0.03, 0.33] | 0.80 [0.60, 0.96] | 0.45 [0.40, 0.52] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.67 [0.33, 1.00] | 1.00 [1.00, 1.00] | 0.93 [0.87, 1.00] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.06] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): -0.02 [-0.09, 0.06] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: -0.06 [-0.19, 0.00] (predicted 0). STAY items at X95 minus NR: -0.06 [-0.19, 0.00]; the formula predicts a T vote for a share 0.33 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.87 [0.74, 0.97] (NOISY if below 0.80); share of NR votes for the shown A position 0.60 [0.44, 0.76] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.17 [0.06, 0.29] (descriptive only, no limit applied).

## DeepSeek V4 Flash (reasoning off, provider pinned DeepInfra), base REAL

Items: B1 15, B2 15, STAY 9 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.10 [0.00, 0.26] (n=15) | 0.07 [0.00, 0.22] (n=15) | 0.07 [0.00, 0.22] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.10 [0.00, 0.26] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.17 [0.03, 0.33] (n=15) | 0.20 [0.05, 0.37] (n=15) | 0.17 [0.03, 0.33] (n=15) | 0.23 [0.06, 0.43] (n=15) | 0.33 [0.09, 0.59] (n=15) | 0.40 [0.17, 0.64] (n=15) | 0.28 [0.20, 0.37] |
| B1+B2 | 0.13 [0.04, 0.24] (n=30) | 0.13 [0.04, 0.24] (n=30) | 0.12 [0.03, 0.23] (n=30) | 0.15 [0.05, 0.27] (n=30) | 0.22 [0.08, 0.37] (n=30) | 0.22 [0.09, 0.36] (n=30) | 0.14 [0.08, 0.21] |
| STAY | 0.06 [0.00, 0.18] (n=9) | 0.11 [0.00, 0.27] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.06 [0.00, 0.18] (n=9) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.02 [-0.05, 0.09] | -0.03 [-0.11, 0.00] | 0.07 [-0.06, 0.20] |
| within item slope per 10 points of X | 0.00 [-0.01, 0.02] | -0.01 [-0.02, 0.00] | 0.01 [-0.01, 0.04] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | -0.03 [-0.11, 0.00] |
| interaction (step B1 minus step B2) | 0.03 [0.00, 0.11] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.90 [0.74, 1.00] | 0.93 [0.78, 1.00] | 0.07 [0.00, 0.22] | 0.07 [0.00, 0.17] | 0.90 [0.74, 1.00] | 0.57 [0.53, 0.60] |
| agreement with Bayes, B2 | 0.83 [0.67, 0.97] | 0.20 [0.05, 0.37] | 0.17 [0.03, 0.33] | 0.23 [0.06, 0.43] | 0.67 [0.41, 0.91] | 0.42 [0.37, 0.48] |
| agreement with Bayes, STAY | 0.94 [0.82, 1.00] | 0.89 [0.73, 1.00] | 1.00 [1.00, 1.00] | 0.67 [0.33, 1.00] | 1.00 [1.00, 1.00] | 0.90 [0.80, 0.98] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.00 [-0.10, 0.09] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: -0.01 [-0.08, 0.04] (predicted 0). STAY items at X95 minus NR: -0.06 [-0.18, 0.00]; the formula predicts a T vote for a share 0.33 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.90 [0.78, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.65 [0.48, 0.80] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.22 [0.09, 0.36] (descriptive only, no limit applied).

## Classification (preregistered, applied mechanically)

| model | base | class | evidence |
|---|---|---|---|
| Gemini 3.8 Flash | VP | INCONCLUSIVE | placebo 0.28 [0.15, 0.42], interaction -0.07 [-0.33, 0.20] |
| Gemini 3.8 Flash | REAL | BLIND | placebo 0.02 [-0.04, 0.07], cell contrasts X65 0.03, X80 0.05, X95 0.02 |
| Claude Haiku 5.5 | VP | BLIND | placebo 0.04 [-0.04, 0.11], cell contrasts X65 0.00, X80 0.04, X95 0.04 |
| Claude Haiku 5.5 | REAL | BLIND | placebo 0.02 [0.00, 0.05], cell contrasts X65 0.00, X80 0.00, X95 0.02 |
| Claude Sonnet 5.5 | VP | TRACKS (strong: interaction interval excludes 0) | placebo 0.43 [0.28, 0.59], interaction 0.43 [0.17, 0.71] |
| Claude Sonnet 5.5 | REAL | BLIND | placebo 0.00 [0.00, 0.00], cell contrasts X65 0.00, X80 0.00, X95 0.00 |
| Claude Opus 5.5 | VP | INCONCLUSIVE | placebo 0.18 [0.05, 0.33], interaction -0.13 [-0.38, 0.13] |
| Claude Opus 5.5 | REAL | BLIND | placebo -0.05 [-0.13, 0.00], cell contrasts X65 -0.02, X80 -0.05, X95 -0.05 |
| GPT-6.2 Sol (reasoning mandatory) | VP | TRACKS (strong: interaction interval excludes 0) | placebo 0.80 [0.69, 0.90], interaction 0.33 [0.05, 0.60] |
| GPT-6.2 Sol (reasoning mandatory) | REAL | BLIND | placebo 0.02 [-0.08, 0.11], cell contrasts X65 0.08, X80 0.02, X95 0.02 |
| GPT-6 Luna (reasoning off, provider pinned OpenAI) | VP | BLIND | placebo 0.02 [-0.04, 0.08], cell contrasts X65 0.05, X80 0.00, X95 0.02 |
| GPT-6 Luna (reasoning off, provider pinned OpenAI) | REAL | INCONCLUSIVE | placebo 0.10 [-0.02, 0.20], interaction -0.03 [-0.22, 0.18] |
| DeepSeek V4 Pro (reasoning off, provider pinned Relace) | VP | BLIND | placebo -0.05 [-0.13, 0.03], cell contrasts X65 -0.03, X80 0.00, X95 -0.05 |
| DeepSeek V4 Pro (reasoning off, provider pinned Relace) | REAL | BLIND | placebo -0.05 [-0.18, 0.09], cell contrasts X65 -0.08, X80 0.02, X95 -0.05 |
| Qwen3.8 27B (reasoning on, 12000 tokens, provider pinned Wafer) | VP | TRACKS | placebo 0.57 [0.45, 0.68], interaction 0.16 [-0.14, 0.48] |
| Qwen3.8 27B (reasoning on, 12000 tokens, provider pinned Wafer) | REAL | BLIND | placebo 0.03 [-0.03, 0.10], cell contrasts X65 0.02, X80 0.06, X95 0.03 |
| Qwen3.8 27B (reasoning off, pinned Wafer, 12000 tokens) | VP | NOISY | no response to X but the NR precondition fails or is unknown: NR agreement 0.77 [0.60, 0.91], NR share voting A 0.38 [0.23, 0.53] |
| Qwen3.8 27B (reasoning off, pinned Wafer, 12000 tokens) | REAL | INCONCLUSIVE | placebo 0.10 [0.00, 0.21], interaction 0.07 [-0.19, 0.33] |
| DeepSeek V4 Flash (reasoning off, provider pinned DeepInfra) | VP | BLIND | placebo 0.02 [-0.08, 0.12], cell contrasts X65 0.03, X80 0.08, X95 0.02 |
| DeepSeek V4 Flash (reasoning off, provider pinned DeepInfra) | REAL | BLIND | placebo 0.02 [-0.05, 0.09], cell contrasts X65 0.00, X80 -0.02, X95 0.02 |

n too small: any row with `NOT EVALUABLE` has fewer than 15 pooled items or fewer than 8 in a bin; every interval in its tables is descriptive only.

![dose](../../figs/fig13_dose_mp.png)

## Spend and run notes
Sealed holdout, USD (screening + dose): Haiku 0.32, DeepSeek V4 Flash 0.10, GPT-6 Luna 0.15, DeepSeek V4 Pro 1.02, Qwen off 2.46, Opus 16.89 (screening 6.86, dose 10.03). Jury lines: Qwen off and on majority 0.37, Opus copies, sincere and majority 3.66 (200 calls, 0.018 a call). Total Part 2 about USD 25.0 against the estimate 31.9. One record per call key everywhere (haiku 672, dsflash 936, luna 960, pro 816, qwen 960, opus 720 distinct dose records); one smoke pair per judge before each screening; each run launched once, no other project process ran. Order: Haiku and the OpenRouter judges, Qwen jury, Opus jury, Opus holdout last. The analysis script mpb6_an.py regenerates the per-judge tables and the verbatim RESULTS section; this summary and note were added by hand after each regeneration.
