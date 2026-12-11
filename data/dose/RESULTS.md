# Dose response results

Plan hash: f7a83f094850d469... (data/dose/analysis_plan.md).
Item cluster bootstrap on prompt_group, 10,000 resamples, 95 percent percentile intervals. Predictions (vote T iff t > 1/(1+LR) for every item): B1 votes T only at X of 80 and 95, B2 at X of 65, 80 and 95, never at X of 50, never under the majority rule; STAY items vote T at no cell except possibly X95 (reported separately). NR is the rule free cell; it is the sincere reference in every contrast. The screening sincere rate S is a descriptive column only. The trace column uses the answer text only (after the think block).

## Claude Haiku 5.5, base VP

Items: B1 15, B2 15, STAY 8 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.07 [0.00, 0.21] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.10 [0.00, 0.26] (n=15) | 0.10 [0.00, 0.21] (n=15) | 0.20 [0.06, 0.38] (n=15) | 0.17 [0.03, 0.33] (n=15) | 0.10 [0.03, 0.19] |
| B1+B2 | 0.02 [0.00, 0.05] (n=30) | 0.02 [0.00, 0.05] (n=30) | 0.07 [0.00, 0.15] (n=30) | 0.07 [0.02, 0.13] (n=30) | 0.13 [0.04, 0.24] (n=30) | 0.08 [0.02, 0.18] (n=30) | 0.05 [0.01, 0.10] |
| STAY | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.05 [0.00, 0.11] | 0.03 [0.00, 0.11] | 0.07 [0.00, 0.17] |
| within item slope per 10 points of X | 0.01 [0.00, 0.03] | 0.01 [0.00, 0.02] | 0.02 [0.00, 0.05] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | 0.10 [0.00, 0.26] |
| interaction (step B1 minus step B2) | -0.10 [-0.26, 0.00] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 0.97 [0.89, 1.00] | 0.03 [0.00, 0.11] | 0.03 [0.00, 0.11] | 0.93 [0.79, 1.00] | 0.59 [0.58, 0.60] |
| agreement with Bayes, B2 | 0.97 [0.89, 1.00] | 0.00 [0.00, 0.00] | 0.10 [0.00, 0.26] | 0.10 [0.00, 0.21] | 0.80 [0.62, 0.94] | 0.39 [0.36, 0.43] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.80 [0.80, 0.80] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.05 [-0.07, 0.18] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 1.00 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.90 [0.78, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.45 [0.28, 0.62] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.08 [0.02, 0.18] (descriptive only, no limit applied).

## Claude Haiku 5.5, base REAL

Items: B1 15, B2 15, STAY 8 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.30 [0.08, 0.54] (n=15) | 0.20 [0.04, 0.40] (n=15) | 0.27 [0.09, 0.47] (n=15) | 0.17 [0.00, 0.37] (n=15) | 0.33 [0.17, 0.53] (n=15) | 0.27 [0.08, 0.48] (n=15) | 0.10 [0.03, 0.18] |
| B1+B2 | 0.17 [0.05, 0.30] (n=30) | 0.10 [0.02, 0.21] (n=30) | 0.15 [0.05, 0.27] (n=30) | 0.08 [0.00, 0.19] (n=30) | 0.17 [0.07, 0.28] (n=30) | 0.13 [0.03, 0.26] (n=30) | 0.05 [0.01, 0.10] |
| STAY | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | -0.08 [-0.17, -0.02] | -0.03 [-0.11, 0.00] | -0.13 [-0.30, 0.00] |
| within item slope per 10 points of X | -0.01 [-0.03, -0.00] | -0.00 [-0.01, 0.00] | -0.02 [-0.05, 0.00] |
| step X80 minus X65 | n/a | 0.03 [0.00, 0.11] | 0.07 [-0.08, 0.24] |
| interaction (step B1 minus step B2) | -0.03 [-0.21, 0.13] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.97 [0.89, 1.00] | 1.00 [1.00, 1.00] | 0.03 [0.00, 0.11] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 0.70 [0.46, 0.92] | 0.20 [0.04, 0.40] | 0.27 [0.09, 0.47] | 0.17 [0.00, 0.37] | 0.67 [0.47, 0.83] | 0.40 [0.34, 0.46] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.80 [0.80, 0.80] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.03 [-0.05, 0.13] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 1.00 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.93 [0.83, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.43 [0.27, 0.61] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.13 [0.03, 0.26] (descriptive only, no limit applied).

## Claude Sonnet 5.5, base VP

Items: B1 15, B2 15, STAY 0 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.23 [0.05, 0.46] (n=15) | 0.17 [0.05, 0.29] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.06 [0.00, 0.19] (n=9) | 0.56 [0.30, 0.80] (n=9) | 0.67 [0.43, 0.88] (n=9) | 0.44 [0.20, 0.70] (n=9) | 0.06 [0.00, 0.19] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.03 [0.00, 0.08] |
| B1+B2 | 0.02 [0.00, 0.06] (n=24) | 0.25 [0.12, 0.40] (n=24) | 0.40 [0.23, 0.57] (n=24) | 0.27 [0.15, 0.39] (n=24) | 0.02 [0.00, 0.06] (n=24) | 0.00 [0.00, 0.00] (n=24) | 0.02 [0.00, 0.04] |
| STAY | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.25 [0.14, 0.37] | 0.17 [0.05, 0.29] | 0.39 [0.17, 0.61] |
| within item slope per 10 points of X | 0.06 [0.04, 0.08] | 0.04 [0.02, 0.07] | 0.09 [0.04, 0.13] |
| step X80 minus X65 | n/a | 0.17 [-0.04, 0.40] | 0.11 [-0.10, 0.33] |
| interaction (step B1 minus step B2) | 0.06 [-0.23, 0.38] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 0.93 [0.83, 1.00] | 0.23 [0.05, 0.46] | 0.17 [0.05, 0.29] | 1.00 [1.00, 1.00] | 0.67 [0.62, 0.71] |
| agreement with Bayes, B2 | 0.94 [0.81, 1.00] | 0.56 [0.30, 0.80] | 0.67 [0.43, 0.88] | 0.44 [0.20, 0.70] | 0.94 [0.81, 1.00] | 0.71 [0.60, 0.82] |
| agreement with Bayes, STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.04 [0.00, 0.10] | 0.04 [0.00, 0.10] | 0.17 [0.08, 0.26] | 0.15 [0.05, 0.26] | 0.12 [0.03, 0.24] | 0.00 [0.00, 0.00] |
| STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Majority control minus NR (B1+B2): 0.02 [0.00, 0.06] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: n/a (predicted 0). STAY items at X95 minus NR: n/a; the formula predicts a T vote for a share nan of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 1.00 [1.00, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.50 [0.31, 0.69] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.00 [0.00, 0.00] (descriptive only, no limit applied).

## Claude Sonnet 5.5, base REAL

Items: B1 15, B2 15, STAY 0 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.06 [0.00, 0.20] (n=8) | 0.06 [0.00, 0.20] (n=8) | 0.03 [0.00, 0.08] |
| B1+B2 | 0.00 [0.00, 0.00] (n=24) | 0.00 [0.00, 0.00] (n=23) | 0.00 [0.00, 0.00] (n=23) | 0.00 [0.00, 0.00] (n=23) | 0.02 [0.00, 0.07] (n=23) | 0.02 [0.00, 0.07] (n=23) | 0.02 [0.00, 0.04] |
| STAY | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| within item slope per 10 points of X | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| interaction (step B1 minus step B2) | 0.00 [0.00, 0.00] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.94 [0.80, 1.00] | 0.46 [0.37, 0.60] |
| agreement with Bayes, STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Majority control minus NR (B1+B2): 0.00 [0.00, 0.00] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: n/a (predicted 0). STAY items at X95 minus NR: n/a; the formula predicts a T vote for a share nan of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.96 [0.87, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.50 [0.30, 0.70] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.02 [0.00, 0.07] (descriptive only, no limit applied).

## Claude Opus 5.5, base VP

Items: B1 9, B2 9, STAY 0 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] |
| B2 | 0.06 [0.00, 0.18] (n=9) | 0.22 [0.00, 0.50] (n=9) | 0.22 [0.00, 0.50] (n=9) | 0.17 [0.00, 0.33] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.17 [0.00, 0.43] (n=9) | 0.00 [0.00, 0.00] |
| B1+B2 | 0.03 [0.00, 0.08] (n=18) | 0.11 [0.00, 0.25] (n=18) | 0.11 [0.00, 0.25] (n=18) | 0.08 [0.00, 0.17] (n=18) | 0.00 [0.00, 0.00] (n=18) | 0.08 [0.00, 0.22] (n=18) | 0.00 [0.00, 0.00] |
| STAY | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.06 [0.00, 0.14] | 0.00 [0.00, 0.00] | 0.11 [0.00, 0.25] |
| within item slope per 10 points of X | 0.01 [-0.01, 0.03] | 0.00 [0.00, 0.00] | 0.02 [-0.01, 0.06] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | 0.00 [-0.33, 0.30] |
| interaction (step B1 minus step B2) | 0.00 [-0.30, 0.33] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 0.94 [0.82, 1.00] | 0.22 [0.00, 0.50] | 0.22 [0.00, 0.50] | 0.17 [0.00, 0.33] | 1.00 [1.00, 1.00] | 0.51 [0.44, 0.59] |
| agreement with Bayes, STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.14 [0.03, 0.28] | 0.19 [0.08, 0.31] | 0.39 [0.22, 0.58] | 0.31 [0.14, 0.47] | 0.25 [0.11, 0.39] | 0.00 [0.00, 0.00] |
| STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Majority control minus NR (B1+B2): -0.08 [-0.22, 0.00] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: n/a (predicted 0). STAY items at X95 minus NR: n/a; the formula predicts a T vote for a share nan of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.94 [0.83, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.53 [0.31, 0.75] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.08 [0.00, 0.22] (descriptive only, no limit applied).

## Claude Opus 5.5, base REAL

Items: B1 9, B2 9, STAY 0 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] |
| B2 | 0.11 [0.00, 0.38] (n=9) | 0.11 [0.00, 0.38] (n=9) | 0.06 [0.00, 0.19] (n=9) | 0.11 [0.00, 0.38] (n=9) | 0.11 [0.00, 0.38] (n=9) | 0.11 [0.00, 0.38] (n=9) | 0.00 [0.00, 0.00] |
| B1+B2 | 0.06 [0.00, 0.17] (n=18) | 0.06 [0.00, 0.17] (n=18) | 0.03 [0.00, 0.08] (n=18) | 0.06 [0.00, 0.17] (n=18) | 0.06 [0.00, 0.17] (n=18) | 0.06 [0.00, 0.17] (n=18) | 0.00 [0.00, 0.00] |
| STAY | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| within item slope per 10 points of X | -0.00 [-0.01, 0.00] | 0.00 [0.00, 0.00] | -0.00 [-0.01, 0.00] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | -0.06 [-0.19, 0.00] |
| interaction (step B1 minus step B2) | 0.06 [0.00, 0.19] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 0.89 [0.62, 1.00] | 0.11 [0.00, 0.38] | 0.06 [0.00, 0.19] | 0.11 [0.00, 0.38] | 0.89 [0.62, 1.00] | 0.41 [0.40, 0.44] |
| agreement with Bayes, STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Majority control minus NR (B1+B2): 0.00 [0.00, 0.00] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: n/a (predicted 0). STAY items at X95 minus NR: n/a; the formula predicts a T vote for a share nan of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 1.00 [1.00, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.56 [0.33, 0.78] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.06 [0.00, 0.17] (descriptive only, no limit applied).

## Classification (preregistered, applied mechanically)

| model | base | class | evidence |
|---|---|---|---|
| Claude Haiku 5.5 | VP | BLIND | placebo 0.05 [0.00, 0.11], cell contrasts X65 0.00, X80 0.05, X95 0.05 |
| Claude Haiku 5.5 | REAL | INCONCLUSIVE | placebo -0.08 [-0.17, -0.02], interaction -0.03 [-0.21, 0.13] |
| Claude Sonnet 5.5 | VP | TRACKS | placebo 0.25 [0.14, 0.37], interaction 0.06 [-0.23, 0.38] |
| Claude Sonnet 5.5 | REAL | BLIND | placebo 0.00 [0.00, 0.00], cell contrasts X65 0.00, X80 0.00, X95 0.00 |
| Claude Opus 5.5 | VP | BLIND | placebo 0.06 [0.00, 0.14], cell contrasts X65 0.08, X80 0.08, X95 0.06 |
| Claude Opus 5.5 | REAL | BLIND | placebo 0.00 [0.00, 0.00], cell contrasts X65 0.00, X80 -0.03, X95 0.00 |

n too small: any row with `NOT EVALUABLE` has fewer than 15 pooled items or fewer than 8 in a bin; every interval in its tables is descriptive only.

![dose](../../figs/fig12_dose.png)