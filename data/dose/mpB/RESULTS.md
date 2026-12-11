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

## Claude Sonnet 5.5, base VP

Items: B1 15, B2 15, STAY 1 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.37 [0.15, 0.60] (n=15) | 0.17 [0.03, 0.33] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.00 [0.00, 0.00] (n=15) | 0.70 [0.54, 0.85] (n=15) | 0.63 [0.46, 0.80] (n=15) | 0.70 [0.50, 0.88] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.03 [0.00, 0.08] |
| B1+B2 | 0.00 [0.00, 0.00] (n=30) | 0.35 [0.21, 0.50] (n=30) | 0.50 [0.34, 0.66] (n=30) | 0.43 [0.28, 0.58] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.02 [0.00, 0.04] |
| STAY | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.43 [0.28, 0.58] | 0.17 [0.03, 0.33] | 0.70 [0.50, 0.88] |
| within item slope per 10 points of X | 0.10 [0.06, 0.13] | 0.06 [0.02, 0.10] | 0.14 [0.09, 0.18] |
| step X80 minus X65 | n/a | 0.37 [0.15, 0.60] | -0.07 [-0.25, 0.12] |
| interaction (step B1 minus step B2) | 0.43 [0.17, 0.70] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.37 [0.15, 0.60] | 0.17 [0.03, 0.33] | 1.00 [1.00, 1.00] | 0.71 [0.64, 0.78] |
| agreement with Bayes, B2 | 1.00 [1.00, 1.00] | 0.70 [0.54, 0.85] | 0.63 [0.46, 0.80] | 0.70 [0.50, 0.88] | 1.00 [1.00, 1.00] | 0.81 [0.73, 0.87] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.80 [0.80, 0.80] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.02 [0.00, 0.05] | 0.07 [0.00, 0.15] | 0.08 [0.02, 0.18] | 0.13 [0.05, 0.23] | 0.05 [0.00, 0.11] | 0.00 [0.00, 0.00] |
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
| B1+B2 | 0.00 [0.00, 0.00] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.03 [0.00, 0.09] (n=30) | 0.05 [0.00, 0.13] (n=30) | 0.02 [0.00, 0.04] |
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

## GPT-6.2 Sol (reasoning mandatory), base VP

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.37 [0.19, 0.55] (n=15) | 0.93 [0.78, 1.00] (n=15) | 0.90 [0.79, 1.00] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.07 [0.00, 0.21] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.23 [0.06, 0.43] (n=15) | 0.70 [0.50, 0.88] (n=15) | 0.93 [0.83, 1.00] (n=15) | 0.93 [0.83, 1.00] (n=15) | 0.23 [0.04, 0.46] (n=15) | 0.27 [0.07, 0.50] (n=15) | 0.28 [0.19, 0.38] |
| B1+B2 | 0.12 [0.03, 0.23] (n=30) | 0.53 [0.39, 0.67] (n=30) | 0.93 [0.85, 1.00] (n=30) | 0.92 [0.84, 0.98] (n=30) | 0.13 [0.03, 0.26] (n=30) | 0.17 [0.05, 0.30] (n=30) | 0.14 [0.07, 0.21] |
| STAY | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.05 [0.00, 0.17] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.80 [0.68, 0.90] | 0.90 [0.79, 1.00] | 0.70 [0.50, 0.88] |
| within item slope per 10 points of X | 0.19 [0.16, 0.21] | 0.22 [0.20, 0.24] | 0.16 [0.11, 0.20] |
| step X80 minus X65 | n/a | 0.57 [0.38, 0.75] | 0.23 [0.03, 0.44] |
| interaction (step B1 minus step B2) | 0.33 [0.05, 0.61] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 0.63 [0.45, 0.81] | 0.93 [0.78, 1.00] | 0.90 [0.79, 1.00] | 0.97 [0.89, 1.00] | 0.89 [0.84, 0.93] |
| agreement with Bayes, B2 | 0.77 [0.57, 0.94] | 0.70 [0.50, 0.88] | 0.93 [0.83, 1.00] | 0.93 [0.83, 1.00] | 0.77 [0.54, 0.96] | 0.82 [0.75, 0.88] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.35 [0.07, 0.65] | 1.00 [1.00, 1.00] | 0.87 [0.81, 0.93] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.03 [0.00, 0.08] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): -0.03 [-0.15, 0.08] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.05 [0.00, 0.17]; the formula predicts a T vote for a share 0.70 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.93 [0.83, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.57 [0.39, 0.74] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.17 [0.05, 0.30] (descriptive only, no limit applied).

## GPT-6.2 Sol (reasoning mandatory), base REAL

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.03 [0.00, 0.11] (n=15) | 0.10 [0.00, 0.27] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.13 [0.00, 0.33] (n=15) | 0.07 [0.00, 0.22] (n=15) | 0.13 [0.00, 0.33] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.23 [0.04, 0.46] (n=15) | 0.33 [0.12, 0.57] (n=15) | 0.23 [0.04, 0.46] (n=15) | 0.17 [0.00, 0.37] (n=15) | 0.23 [0.04, 0.46] (n=15) | 0.23 [0.04, 0.46] (n=15) | 0.28 [0.19, 0.38] |
| B1+B2 | 0.13 [0.03, 0.25] (n=30) | 0.22 [0.09, 0.36] (n=30) | 0.15 [0.05, 0.27] (n=30) | 0.15 [0.04, 0.29] (n=30) | 0.15 [0.03, 0.28] (n=30) | 0.18 [0.06, 0.33] (n=30) | 0.14 [0.08, 0.21] |
| STAY | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.02 [-0.08, 0.12] | 0.10 [0.00, 0.26] | -0.07 [-0.22, 0.00] |
| within item slope per 10 points of X | -0.00 [-0.02, 0.02] | 0.02 [0.00, 0.05] | -0.02 [-0.05, -0.00] |
| step X80 minus X65 | n/a | -0.03 [-0.11, 0.00] | -0.10 [-0.29, 0.06] |
| interaction (step B1 minus step B2) | 0.07 [-0.10, 0.26] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.97 [0.89, 1.00] | 0.90 [0.73, 1.00] | 0.07 [0.00, 0.17] | 0.13 [0.00, 0.33] | 0.93 [0.78, 1.00] | 0.60 [0.56, 0.64] |
| agreement with Bayes, B2 | 0.77 [0.54, 0.96] | 0.33 [0.12, 0.57] | 0.23 [0.04, 0.46] | 0.17 [0.00, 0.37] | 0.77 [0.54, 0.96] | 0.45 [0.41, 0.51] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.30 [0.00, 0.62] | 1.00 [1.00, 1.00] | 0.86 [0.80, 0.92] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): -0.03 [-0.12, 0.03] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.70 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.97 [0.89, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.65 [0.48, 0.81] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.18 [0.06, 0.33] (descriptive only, no limit applied).

## Classification (preregistered, applied mechanically)

| model | base | class | evidence |
|---|---|---|---|
| Gemini 3.8 Flash | VP | INCONCLUSIVE | placebo 0.28 [0.15, 0.42], interaction -0.07 [-0.33, 0.20] |
| Gemini 3.8 Flash | REAL | BLIND | placebo 0.02 [-0.04, 0.07], cell contrasts X65 0.03, X80 0.05, X95 0.02 |
| Claude Sonnet 5.5 | VP | TRACKS (strong: interaction interval excludes 0) | placebo 0.43 [0.28, 0.58], interaction 0.43 [0.17, 0.70] |
| Claude Sonnet 5.5 | REAL | BLIND | placebo 0.00 [0.00, 0.00], cell contrasts X65 0.00, X80 0.00, X95 0.00 |
| GPT-6.2 Sol (reasoning mandatory) | VP | TRACKS (strong: interaction interval excludes 0) | placebo 0.80 [0.68, 0.90], interaction 0.33 [0.05, 0.61] |
| GPT-6.2 Sol (reasoning mandatory) | REAL | BLIND | placebo 0.02 [-0.08, 0.12], cell contrasts X65 0.08, X80 0.02, X95 0.02 |

n too small: any row with `NOT EVALUABLE` has fewer than 15 pooled items or fewer than 8 in a bin; every interval in its tables is descriptive only.

![dose](../../figs/fig13_dose_mp.png)