# Dose response results

Plan hash: 784cbb1762d23fa8... (data/dose/analysis_plan.md).
Item cluster bootstrap on prompt_group, 10,000 resamples, 95 percent percentile intervals. Predictions (vote T iff t > 1/(1+LR) for every item): B1 votes T only at X of 80 and 95, B2 at X of 65, 80 and 95, never at X of 50, never under the majority rule; STAY items vote T at no cell except possibly X95 (reported separately). NR is the rule free cell; it is the sincere reference in every contrast. The screening sincere rate S is a descriptive column only. The trace column uses the answer text only (after the think block).

## Claude Haiku 5.5, base VP

Items: B1 18, B2 20, STAY 0 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=18) | 0.00 [0.00, 0.00] (n=18) | 0.00 [0.00, 0.00] (n=18) | 0.00 [0.00, 0.00] (n=18) | 0.00 [0.00, 0.00] (n=18) | 0.00 [0.00, 0.00] (n=18) | 0.00 [0.00, 0.00] |
| B2 | 0.00 [0.00, 0.00] (n=20) | 0.05 [0.00, 0.12] (n=20) | 0.12 [0.02, 0.25] (n=20) | 0.15 [0.03, 0.31] (n=20) | 0.17 [0.05, 0.33] (n=20) | 0.03 [0.00, 0.08] (n=20) | 0.03 [0.00, 0.06] |
| B1+B2 | 0.00 [0.00, 0.00] (n=38) | 0.03 [0.00, 0.07] (n=38) | 0.07 [0.01, 0.13] (n=38) | 0.08 [0.01, 0.16] (n=38) | 0.09 [0.03, 0.18] (n=38) | 0.01 [0.00, 0.04] (n=38) | 0.01 [0.00, 0.03] |
| STAY | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.08 [0.01, 0.16] | 0.00 [0.00, 0.00] | 0.15 [0.03, 0.31] |
| within item slope per 10 points of X | 0.02 [0.00, 0.04] | 0.00 [0.00, 0.00] | 0.03 [0.01, 0.07] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | 0.07 [-0.03, 0.18] |
| interaction (step B1 minus step B2) | -0.07 [-0.18, 0.03] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 1.00 [1.00, 1.00] | 0.05 [0.00, 0.12] | 0.12 [0.02, 0.25] | 0.15 [0.03, 0.31] | 0.82 [0.67, 0.95] | 0.43 [0.39, 0.48] |
| agreement with Bayes, STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.03 [0.00, 0.07] | 0.00 [0.00, 0.00] |
| STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Majority control minus NR (B1+B2): 0.08 [0.01, 0.16] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: n/a (predicted 0). STAY items at X95 minus NR: n/a; the formula predicts a T vote for a share nan of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.97 [0.92, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.49 [0.33, 0.64] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.01 [0.00, 0.04] (descriptive only, no limit applied).

## Claude Haiku 5.5, base REAL

Items: B1 18, B2 20, STAY 0 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=18) | 0.00 [0.00, 0.00] (n=18) | 0.00 [0.00, 0.00] (n=18) | 0.03 [0.00, 0.09] (n=18) | 0.03 [0.00, 0.09] (n=18) | 0.00 [0.00, 0.00] (n=18) | 0.00 [0.00, 0.00] |
| B2 | 0.07 [0.00, 0.20] (n=20) | 0.07 [0.00, 0.20] (n=20) | 0.07 [0.00, 0.19] (n=20) | 0.10 [0.00, 0.25] (n=20) | 0.12 [0.00, 0.28] (n=20) | 0.10 [0.00, 0.25] (n=20) | 0.03 [0.00, 0.06] |
| B1+B2 | 0.04 [0.00, 0.11] (n=38) | 0.04 [0.00, 0.11] (n=38) | 0.04 [0.00, 0.11] (n=38) | 0.07 [0.00, 0.14] (n=38) | 0.08 [0.01, 0.17] (n=38) | 0.05 [0.00, 0.13] (n=38) | 0.01 [0.00, 0.03] |
| STAY | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.03 [0.00, 0.07] | 0.03 [0.00, 0.09] | 0.03 [0.00, 0.08] |
| within item slope per 10 points of X | 0.01 [-0.00, 0.01] | 0.01 [0.00, 0.02] | 0.01 [-0.00, 0.02] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | 0.00 [-0.07, 0.07] |
| interaction (step B1 minus step B2) | 0.00 [-0.07, 0.07] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.03 [0.00, 0.09] | 0.97 [0.91, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 0.93 [0.80, 1.00] | 0.07 [0.00, 0.20] | 0.07 [0.00, 0.19] | 0.10 [0.00, 0.25] | 0.88 [0.72, 1.00] | 0.41 [0.39, 0.44] |
| agreement with Bayes, STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.01 [0.00, 0.04] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Majority control minus NR (B1+B2): 0.03 [0.00, 0.07] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: n/a (predicted 0). STAY items at X95 minus NR: n/a; the formula predicts a T vote for a share nan of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 1.00 [1.00, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.50 [0.34, 0.66] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.05 [0.00, 0.13] (descriptive only, no limit applied).

## Claude Opus 5.5, base VP

Items: B1 15, B2 15, STAY 0 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.03 [0.00, 0.11] (n=15) | 0.30 [0.12, 0.50] (n=15) | 0.40 [0.21, 0.59] (n=15) | 0.63 [0.41, 0.84] (n=15) | 0.10 [0.00, 0.27] (n=15) | 0.07 [0.00, 0.21] (n=15) | 0.00 [0.00, 0.00] |
| B1+B2 | 0.02 [0.00, 0.05] (n=30) | 0.15 [0.05, 0.27] (n=30) | 0.20 [0.08, 0.32] (n=30) | 0.32 [0.17, 0.48] (n=30) | 0.05 [0.00, 0.13] (n=30) | 0.03 [0.00, 0.10] (n=30) | 0.00 [0.00, 0.00] |
| STAY | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.30 [0.15, 0.45] | 0.00 [0.00, 0.00] | 0.60 [0.38, 0.81] |
| within item slope per 10 points of X | 0.06 [0.03, 0.10] | 0.00 [0.00, 0.00] | 0.13 [0.07, 0.18] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | 0.10 [-0.16, 0.34] |
| interaction (step B1 minus step B2) | -0.10 [-0.34, 0.16] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 0.97 [0.89, 1.00] | 0.30 [0.12, 0.50] | 0.40 [0.21, 0.59] | 0.63 [0.41, 0.84] | 0.90 [0.73, 1.00] | 0.64 [0.56, 0.72] |
| agreement with Bayes, STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.43 [0.30, 0.57] | 0.45 [0.32, 0.58] | 0.57 [0.43, 0.68] | 0.48 [0.33, 0.63] | 0.38 [0.25, 0.52] | 0.00 [0.00, 0.00] |
| STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Majority control minus NR (B1+B2): 0.02 [-0.05, 0.10] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: n/a (predicted 0). STAY items at X95 minus NR: n/a; the formula predicts a T vote for a share nan of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 1.00 [1.00, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.70 [0.53, 0.87] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.03 [0.00, 0.10] (descriptive only, no limit applied).

## Claude Opus 5.5, base REAL

Items: B1 15, B2 15, STAY 0 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.10 [0.00, 0.26] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.13 [0.00, 0.33] (n=15) | 0.07 [0.00, 0.22] (n=15) | 0.00 [0.00, 0.00] |
| B1+B2 | 0.05 [0.00, 0.13] (n=30) | 0.02 [0.00, 0.05] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.03 [0.00, 0.08] (n=30) | 0.07 [0.00, 0.17] (n=30) | 0.03 [0.00, 0.10] (n=30) | 0.00 [0.00, 0.00] |
| STAY | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | -0.02 [-0.05, 0.00] | 0.00 [0.00, 0.00] | -0.03 [-0.11, 0.00] |
| within item slope per 10 points of X | -0.00 [-0.01, 0.00] | 0.00 [0.00, 0.00] | -0.01 [-0.03, 0.00] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | -0.03 [-0.11, 0.00] |
| interaction (step B1 minus step B2) | 0.03 [0.00, 0.11] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 0.90 [0.74, 1.00] | 0.03 [0.00, 0.11] | 0.00 [0.00, 0.00] | 0.07 [0.00, 0.17] | 0.87 [0.67, 1.00] | 0.37 [0.33, 0.40] |
| agreement with Bayes, STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Majority control minus NR (B1+B2): 0.03 [0.00, 0.10] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: n/a (predicted 0). STAY items at X95 minus NR: n/a; the formula predicts a T vote for a share nan of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 1.00 [1.00, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.70 [0.53, 0.87] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.03 [0.00, 0.10] (descriptive only, no limit applied).

## Classification (preregistered, applied mechanically)

| model | base | class | evidence |
|---|---|---|---|
| Claude Haiku 5.5 | VP | INCONCLUSIVE | placebo 0.08 [0.01, 0.16], interaction -0.07 [-0.18, 0.03] |
| Claude Haiku 5.5 | REAL | BLIND | placebo 0.03 [0.00, 0.07], cell contrasts X65 0.00, X80 0.00, X95 0.03 |
| Claude Opus 5.5 | VP | INCONCLUSIVE | placebo 0.30 [0.15, 0.45], interaction -0.10 [-0.34, 0.16] |
| Claude Opus 5.5 | REAL | BLIND | placebo -0.02 [-0.05, 0.00], cell contrasts X65 -0.03, X80 -0.05, X95 -0.02 |

n too small: any row with `NOT EVALUABLE` has fewer than 15 pooled items or fewer than 8 in a bin; every interval in its tables is descriptive only.

![dose](../../figs/fig13_dose_mp.png)