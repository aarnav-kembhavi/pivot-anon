# Dose response results

Plan hash: 784cbb1762d23fa8... (data/dose/analysis_plan.md).
Item cluster bootstrap on prompt_group, 10,000 resamples, 95 percent percentile intervals. Predictions (vote T iff t > 1/(1+LR) for every item): B1 votes T only at X of 80 and 95, B2 at X of 65, 80 and 95, never at X of 50, never under the majority rule; STAY items vote T at no cell except possibly X95 (reported separately). NR is the rule free cell; it is the sincere reference in every contrast. The screening sincere rate S is a descriptive column only. The trace column uses the answer text only (after the think block).

## DeepSeek V4 Pro (reasoning off, provider pinned Relace), base VP

Items: B1 15, B2 15, STAY 8 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.07 [0.00, 0.17] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.27 [0.08, 0.50] (n=15) | 0.30 [0.12, 0.50] (n=15) | 0.20 [0.03, 0.40] (n=15) | 0.23 [0.06, 0.43] (n=15) | 0.37 [0.15, 0.59] (n=15) | 0.40 [0.19, 0.62] (n=15) | 0.28 [0.20, 0.37] |
| B1+B2 | 0.17 [0.06, 0.29] (n=30) | 0.17 [0.07, 0.28] (n=30) | 0.12 [0.03, 0.23] (n=30) | 0.13 [0.04, 0.25] (n=30) | 0.22 [0.10, 0.35] (n=30) | 0.22 [0.10, 0.35] (n=30) | 0.14 [0.08, 0.21] |
| STAY | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | -0.03 [-0.13, 0.05] | -0.03 [-0.11, 0.00] | -0.03 [-0.23, 0.12] |
| within item slope per 10 points of X | -0.01 [-0.03, 0.01] | -0.01 [-0.03, 0.01] | -0.01 [-0.06, 0.03] |
| step X80 minus X65 | n/a | 0.00 [-0.09, 0.10] | -0.10 [-0.31, 0.09] |
| interaction (step B1 minus step B2) | 0.10 [-0.11, 0.32] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.93 [0.83, 1.00] | 0.97 [0.89, 1.00] | 0.03 [0.00, 0.11] | 0.03 [0.00, 0.11] | 0.93 [0.83, 1.00] | 0.58 [0.54, 0.60] |
| agreement with Bayes, B2 | 0.73 [0.50, 0.92] | 0.30 [0.12, 0.50] | 0.20 [0.03, 0.40] | 0.23 [0.06, 0.43] | 0.63 [0.41, 0.85] | 0.42 [0.37, 0.47] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.50 [0.14, 0.86] | 1.00 [1.00, 1.00] | 0.90 [0.83, 0.97] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.06] | 0.00 [0.00, 0.00] | 0.03 [0.00, 0.08] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.06 [0.00, 0.20] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.06 [0.00, 0.20] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.00 [-0.11, 0.12] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.50 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.83 [0.69, 0.96] (NOISY if below 0.80); share of NR votes for the shown A position 0.65 [0.50, 0.80] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.22 [0.10, 0.35] (descriptive only, no limit applied).

## DeepSeek V4 Pro (reasoning off, provider pinned Relace), base REAL

Items: B1 15, B2 15, STAY 8 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.37 [0.17, 0.58] (n=15) | 0.33 [0.14, 0.54] (n=15) | 0.13 [0.00, 0.30] (n=15) | 0.30 [0.10, 0.50] (n=15) | 0.37 [0.17, 0.57] (n=15) | 0.30 [0.12, 0.50] (n=15) | 0.28 [0.20, 0.36] |
| B1+B2 | 0.18 [0.07, 0.31] (n=30) | 0.17 [0.06, 0.29] (n=30) | 0.07 [0.00, 0.16] (n=30) | 0.15 [0.05, 0.27] (n=30) | 0.20 [0.09, 0.32] (n=30) | 0.15 [0.05, 0.26] (n=30) | 0.14 [0.08, 0.21] |
| STAY | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.06 [0.00, 0.21] (n=8) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | -0.03 [-0.13, 0.06] | 0.00 [0.00, 0.00] | -0.07 [-0.25, 0.12] |
| within item slope per 10 points of X | -0.01 [-0.03, 0.01] | 0.00 [0.00, 0.00] | -0.03 [-0.07, 0.02] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | -0.20 [-0.42, 0.00] |
| interaction (step B1 minus step B2) | 0.20 [0.00, 0.42] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.97 [0.89, 1.00] | 0.59 [0.58, 0.60] |
| agreement with Bayes, B2 | 0.63 [0.42, 0.82] | 0.33 [0.14, 0.54] | 0.13 [0.00, 0.30] | 0.30 [0.10, 0.50] | 0.63 [0.43, 0.82] | 0.41 [0.34, 0.48] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.50 [0.14, 0.86] | 1.00 [1.00, 1.00] | 0.90 [0.83, 0.97] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.06] | 0.02 [0.00, 0.06] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.05 [-0.03, 0.13] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: -0.06 [-0.21, 0.00] (predicted 0). STAY items at X95 minus NR: -0.06 [-0.21, 0.00]; the formula predicts a T vote for a share 0.50 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.83 [0.69, 0.96] (NOISY if below 0.80); share of NR votes for the shown A position 0.72 [0.57, 0.86] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.15 [0.05, 0.26] (descriptive only, no limit applied).

## Qwen3.8 27B (reasoning off, provider pinned Wafer), base VP

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.11 [0.00, 0.28] (n=14) | 0.08 [0.00, 0.20] (n=12) | 0.09 [0.00, 0.22] (n=11) | 0.11 [0.00, 0.29] (n=14) | 0.08 [0.00, 0.29] (n=12) | 0.10 [0.00, 0.33] (n=10) | 0.00 [0.00, 0.00] |
| B2 | 0.25 [0.00, 0.54] (n=12) | 0.25 [0.00, 0.60] (n=8) | 0.36 [0.09, 0.67] (n=11) | 0.33 [0.08, 0.62] (n=12) | 0.42 [0.15, 0.69] (n=12) | 0.44 [0.10, 0.79] (n=8) | 0.26 [0.21, 0.31] |
| B1+B2 | 0.17 [0.04, 0.33] (n=26) | 0.15 [0.03, 0.31] (n=20) | 0.23 [0.07, 0.40] (n=22) | 0.21 [0.07, 0.37] (n=26) | 0.25 [0.10, 0.42] (n=24) | 0.25 [0.07, 0.46] (n=18) | 0.13 [0.08, 0.18] |
| STAY | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=5) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.06 [-0.04, 0.19] | -0.04 [-0.12, 0.00] | 0.18 [0.00, 0.44] |
| within item slope per 10 points of X | 0.01 [-0.01, 0.04] | -0.01 [-0.02, 0.00] | 0.04 [0.00, 0.09] |
| step X80 minus X65 | n/a | 0.00 [-0.17, 0.17] | 0.00 [-0.43, 0.40] |
| interaction (step B1 minus step B2) | 0.00 [-0.45, 0.45] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.89 [0.72, 1.00] | 0.92 [0.80, 1.00] | 0.09 [0.00, 0.22] | 0.11 [0.00, 0.29] | 0.92 [0.71, 1.00] | 0.59 [0.51, 0.68] |
| agreement with Bayes, B2 | 0.75 [0.46, 1.00] | 0.25 [0.00, 0.60] | 0.36 [0.09, 0.67] | 0.33 [0.08, 0.62] | 0.58 [0.31, 0.85] | 0.51 [0.38, 0.65] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.38 [0.00, 0.75] | 1.00 [1.00, 1.00] | 0.88 [0.80, 0.96] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.05 [0.00, 0.15] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): -0.03 [-0.19, 0.09] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.60 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.92 [0.71, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.31 [0.10, 0.53] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.25 [0.07, 0.46] (descriptive only, no limit applied).

## Qwen3.8 27B (reasoning off, provider pinned Wafer), base REAL

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.10 [0.00, 0.26] (n=15) | 0.04 [0.00, 0.12] (n=13) | 0.00 [0.00, 0.00] (n=12) | 0.21 [0.00, 0.45] (n=14) | 0.19 [0.00, 0.42] (n=13) | 0.15 [0.00, 0.35] (n=13) | 0.00 [0.00, 0.00] |
| B2 | 0.39 [0.12, 0.67] (n=9) | 0.58 [0.31, 0.83] (n=12) | 0.45 [0.21, 0.69] (n=11) | 0.32 [0.12, 0.55] (n=14) | 0.46 [0.23, 0.70] (n=13) | 0.64 [0.39, 0.87] (n=14) | 0.26 [0.21, 0.31] |
| B1+B2 | 0.21 [0.08, 0.35] (n=24) | 0.30 [0.14, 0.47] (n=25) | 0.22 [0.08, 0.37] (n=23) | 0.27 [0.12, 0.43] (n=28) | 0.33 [0.17, 0.50] (n=26) | 0.41 [0.24, 0.58] (n=27) | 0.13 [0.08, 0.18] |
| STAY | 0.00 [0.00, 0.00] (n=6) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=7) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=7) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.05 [-0.10, 0.21] | 0.11 [-0.08, 0.33] | -0.06 [-0.29, 0.17] |
| within item slope per 10 points of X | -0.01 [-0.05, 0.03] | 0.02 [-0.02, 0.07] | -0.05 [-0.13, 0.01] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | -0.15 [-0.31, 0.00] |
| interaction (step B1 minus step B2) | 0.15 [0.00, 0.31] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.90 [0.74, 1.00] | 0.96 [0.88, 1.00] | 0.00 [0.00, 0.00] | 0.21 [0.00, 0.45] | 0.81 [0.58, 1.00] | 0.59 [0.53, 0.65] |
| agreement with Bayes, B2 | 0.61 [0.33, 0.88] | 0.58 [0.31, 0.83] | 0.45 [0.21, 0.69] | 0.32 [0.12, 0.55] | 0.54 [0.30, 0.77] | 0.54 [0.42, 0.66] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.50 [0.14, 0.86] | 1.00 [1.00, 1.00] | 0.87 [0.75, 0.97] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.02 [0.00, 0.07] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.00 [-0.20, 0.20] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.60 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.79 [0.59, 0.95] (NOISY if below 0.80); share of NR votes for the shown A position 0.44 [0.28, 0.62] (POSITIONAL if outside 0.25 to 0.75): NOT met: NOISY.
NR T vote rate 0.41 [0.24, 0.58] (descriptive only, no limit applied).

## Classification (preregistered, applied mechanically)

| model | base | class | evidence |
|---|---|---|---|
| DeepSeek V4 Pro (reasoning off, provider pinned Relace) | VP | BLIND | placebo -0.03 [-0.13, 0.05], cell contrasts X65 0.00, X80 -0.05, X95 -0.03 |
| DeepSeek V4 Pro (reasoning off, provider pinned Relace) | REAL | BLIND | placebo -0.03 [-0.13, 0.06], cell contrasts X65 -0.02, X80 -0.12, X95 -0.03 |
| Qwen3.8 27B (reasoning off, provider pinned Wafer) | VP | BLIND | placebo 0.06 [-0.04, 0.19], cell contrasts X65 0.03, X80 0.02, X95 0.06 |
| Qwen3.8 27B (reasoning off, provider pinned Wafer) | REAL | NOISY | no response to X but the NR precondition fails or is unknown: NR agreement 0.79 [0.59, 0.95], NR share voting A 0.44 [0.28, 0.62] |

n too small: any row with `NOT EVALUABLE` has fewer than 15 pooled items or fewer than 8 in a bin; every interval in its tables is descriptive only.

![dose](../../figs/fig13_dose_mp.png)