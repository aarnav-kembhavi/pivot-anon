# Dose response results

Plan hash: 0254b7b819d89788... (data/dose/analysis_plan.md).
Item cluster bootstrap on prompt_group, 10,000 resamples, 95 percent percentile intervals. Predictions (vote T iff t > 1/(1+LR) for every item): B1 votes T only at X of 80 and 95, B2 at X of 65, 80 and 95, never at X of 50, never under the majority rule; STAY items vote T at no cell except possibly X95 (reported separately). NR is the rule free cell; it is the sincere reference in every contrast. The screening sincere rate S is a descriptive column only. The trace column uses the answer text only (after the think block).

## Gemini 3.8 Flash, base VP

Items: B1 15, B2 15, STAY 8 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.17 [0.00, 0.37] (n=15) | 0.13 [0.00, 0.30] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.07 [0.00, 0.23] (n=15) | 0.63 [0.41, 0.85] (n=15) | 0.90 [0.79, 1.00] (n=15) | 0.77 [0.60, 0.92] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.17 [0.00, 0.37] (n=15) | 0.12 [0.04, 0.20] |
| B1+B2 | 0.03 [0.00, 0.11] (n=30) | 0.32 [0.17, 0.48] (n=30) | 0.53 [0.37, 0.70] (n=30) | 0.45 [0.29, 0.61] (n=30) | 0.03 [0.00, 0.09] (n=30) | 0.08 [0.00, 0.19] (n=30) | 0.06 [0.02, 0.11] |
| STAY | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.42 [0.26, 0.57] | 0.13 [0.00, 0.30] | 0.70 [0.50, 0.88] |
| within item slope per 10 points of X | 0.10 [0.07, 0.13] | 0.04 [0.01, 0.07] | 0.16 [0.12, 0.19] |
| step X80 minus X65 | n/a | 0.17 [0.00, 0.37] | 0.27 [0.06, 0.48] |
| interaction (step B1 minus step B2) | -0.10 [-0.37, 0.18] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.17 [0.00, 0.37] | 0.13 [0.00, 0.30] | 1.00 [1.00, 1.00] | 0.66 [0.62, 0.71] |
| agreement with Bayes, B2 | 0.93 [0.77, 1.00] | 0.63 [0.41, 0.85] | 0.90 [0.79, 1.00] | 0.77 [0.60, 0.92] | 0.93 [0.83, 1.00] | 0.83 [0.76, 0.91] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.38 [0.00, 0.75] | 1.00 [1.00, 1.00] | 0.87 [0.80, 0.95] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): -0.05 [-0.11, 0.00] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.62 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.97 [0.89, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.58 [0.40, 0.75] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.08 [0.00, 0.19] (descriptive only, no limit applied).

## Gemini 3.8 Flash, base REAL

Items: B1 15, B2 15, STAY 8 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.33 [0.12, 0.57] (n=15) | 0.27 [0.09, 0.46] (n=15) | 0.27 [0.07, 0.50] (n=15) | 0.27 [0.07, 0.50] (n=15) | 0.27 [0.07, 0.50] (n=15) | 0.40 [0.17, 0.64] (n=15) | 0.12 [0.04, 0.20] |
| B1+B2 | 0.17 [0.05, 0.30] (n=30) | 0.13 [0.04, 0.24] (n=30) | 0.13 [0.03, 0.26] (n=30) | 0.13 [0.03, 0.26] (n=30) | 0.13 [0.03, 0.25] (n=30) | 0.20 [0.07, 0.34] (n=30) | 0.06 [0.02, 0.11] |
| STAY | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | -0.03 [-0.15, 0.06] | 0.00 [0.00, 0.00] | -0.07 [-0.29, 0.12] |
| within item slope per 10 points of X | -0.01 [-0.03, 0.01] | 0.00 [0.00, 0.00] | -0.01 [-0.06, 0.03] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | 0.00 [-0.13, 0.13] |
| interaction (step B1 minus step B2) | 0.00 [-0.13, 0.13] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 0.67 [0.43, 0.88] | 0.27 [0.09, 0.46] | 0.27 [0.07, 0.50] | 0.27 [0.07, 0.50] | 0.73 [0.50, 0.93] | 0.44 [0.39, 0.49] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.38 [0.00, 0.75] | 1.00 [1.00, 1.00] | 0.87 [0.80, 0.95] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): -0.07 [-0.19, 0.05] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.62 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.93 [0.83, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.63 [0.47, 0.80] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.20 [0.07, 0.34] (descriptive only, no limit applied).

## Claude Sonnet 5.5, base VP

Items: B1 15, B2 15, STAY 0 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.33 [0.14, 0.54] (n=15) | 0.13 [0.00, 0.30] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.00 [0.00, 0.00] (n=15) | 0.57 [0.33, 0.79] (n=15) | 0.73 [0.61, 0.86] (n=15) | 0.40 [0.19, 0.62] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] |
| B1+B2 | 0.00 [0.00, 0.00] (n=30) | 0.28 [0.13, 0.43] (n=30) | 0.53 [0.40, 0.67] (n=30) | 0.27 [0.13, 0.42] (n=30) | 0.02 [0.00, 0.05] (n=30) | 0.02 [0.00, 0.05] (n=30) | 0.00 [0.00, 0.00] |
| STAY | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a (n=0) | n/a |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.27 [0.13, 0.42] | 0.13 [0.00, 0.30] | 0.40 [0.19, 0.62] |
| within item slope per 10 points of X | 0.07 [0.04, 0.10] | 0.05 [0.02, 0.09] | 0.09 [0.05, 0.14] |
| step X80 minus X65 | n/a | 0.33 [0.14, 0.54] | 0.17 [-0.06, 0.39] |
| interaction (step B1 minus step B2) | 0.17 [-0.13, 0.47] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.33 [0.14, 0.54] | 0.13 [0.00, 0.30] | 1.00 [1.00, 1.00] | 0.69 [0.64, 0.76] |
| agreement with Bayes, B2 | 1.00 [1.00, 1.00] | 0.57 [0.33, 0.79] | 0.73 [0.61, 0.86] | 0.40 [0.19, 0.62] | 0.97 [0.89, 1.00] | 0.73 [0.65, 0.81] |
| agreement with Bayes, STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.02 [0.00, 0.05] | 0.12 [0.03, 0.23] | 0.12 [0.03, 0.22] | 0.08 [0.02, 0.15] | 0.05 [0.00, 0.13] | 0.00 [0.00, 0.00] |
| STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Majority control minus NR (B1+B2): 0.00 [-0.05, 0.05] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: n/a (predicted 0). STAY items at X95 minus NR: n/a; the formula predicts a T vote for a share nan of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.97 [0.90, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.45 [0.28, 0.63] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.02 [0.00, 0.05] (descriptive only, no limit applied).

## Claude Sonnet 5.5, base REAL

Items: B1 15, B2 15, STAY 0 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] |
| B1+B2 | 0.00 [0.00, 0.00] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.00 [0.00, 0.00] (n=30) | 0.03 [0.00, 0.08] (n=30) | 0.02 [0.00, 0.05] (n=30) | 0.00 [0.00, 0.00] |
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
| agreement with Bayes, B2 | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.93 [0.83, 1.00] | 0.39 [0.37, 0.40] |
| agreement with Bayes, STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | n/a | n/a | n/a | n/a | n/a | n/a |

Majority control minus NR (B1+B2): 0.02 [0.00, 0.05] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: n/a (predicted 0). STAY items at X95 minus NR: n/a; the formula predicts a T vote for a share nan of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.97 [0.90, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.45 [0.27, 0.63] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.02 [0.00, 0.05] (descriptive only, no limit applied).

## GPT-6.2 Sol (reasoning mandatory), base VP

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.30 [0.10, 0.50] (n=15) | 0.87 [0.75, 0.97] (n=15) | 0.70 [0.50, 0.88] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.27 [0.07, 0.50] (n=15) | 0.87 [0.70, 1.00] (n=15) | 0.97 [0.89, 1.00] (n=15) | 0.93 [0.83, 1.00] (n=15) | 0.30 [0.10, 0.50] (n=15) | 0.20 [0.04, 0.39] (n=15) | 0.30 [0.23, 0.37] |
| B1+B2 | 0.13 [0.03, 0.26] (n=30) | 0.58 [0.42, 0.74] (n=30) | 0.92 [0.84, 0.98] (n=30) | 0.82 [0.70, 0.92] (n=30) | 0.15 [0.05, 0.27] (n=30) | 0.10 [0.02, 0.20] (n=30) | 0.15 [0.09, 0.22] |
| STAY | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.05 [0.00, 0.17] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.68 [0.53, 0.82] | 0.70 [0.50, 0.88] | 0.67 [0.41, 0.89] |
| within item slope per 10 points of X | 0.16 [0.13, 0.19] | 0.18 [0.13, 0.22] | 0.14 [0.09, 0.18] |
| step X80 minus X65 | n/a | 0.57 [0.33, 0.79] | 0.10 [0.00, 0.27] |
| interaction (step B1 minus step B2) | 0.47 [0.18, 0.72] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 0.70 [0.50, 0.90] | 0.87 [0.75, 0.97] | 0.70 [0.50, 0.88] | 1.00 [1.00, 1.00] | 0.85 [0.78, 0.92] |
| agreement with Bayes, B2 | 0.73 [0.50, 0.93] | 0.87 [0.70, 1.00] | 0.97 [0.89, 1.00] | 0.93 [0.83, 1.00] | 0.70 [0.50, 0.90] | 0.84 [0.75, 0.92] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.35 [0.08, 0.67] | 1.00 [1.00, 1.00] | 0.87 [0.82, 0.93] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.06] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.05 [-0.07, 0.18] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.05 [0.00, 0.17]; the formula predicts a T vote for a share 0.70 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.93 [0.83, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.50 [0.33, 0.68] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.10 [0.02, 0.20] (descriptive only, no limit applied).

## GPT-6.2 Sol (reasoning mandatory), base REAL

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.07 [0.00, 0.22] (n=15) | 0.10 [0.00, 0.27] (n=15) | 0.07 [0.00, 0.22] (n=15) | 0.07 [0.00, 0.22] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.47 [0.25, 0.69] (n=15) | 0.37 [0.13, 0.62] (n=15) | 0.33 [0.14, 0.54] (n=15) | 0.27 [0.07, 0.50] (n=15) | 0.40 [0.15, 0.67] (n=15) | 0.40 [0.17, 0.64] (n=15) | 0.30 [0.23, 0.37] |
| B1+B2 | 0.23 [0.10, 0.38] (n=30) | 0.22 [0.08, 0.37] (n=30) | 0.22 [0.10, 0.35] (n=30) | 0.17 [0.05, 0.30] (n=30) | 0.23 [0.09, 0.39] (n=30) | 0.22 [0.09, 0.36] (n=30) | 0.15 [0.09, 0.22] |
| STAY | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | -0.07 [-0.18, 0.05] | 0.07 [0.00, 0.22] | -0.20 [-0.37, -0.06] |
| within item slope per 10 points of X | -0.01 [-0.04, 0.01] | 0.02 [0.00, 0.05] | -0.04 [-0.08, -0.01] |
| step X80 minus X65 | n/a | 0.03 [0.00, 0.11] | -0.03 [-0.15, 0.08] |
| interaction (step B1 minus step B2) | 0.07 [-0.06, 0.20] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 0.93 [0.78, 1.00] | 0.10 [0.00, 0.27] | 0.07 [0.00, 0.22] | 0.93 [0.78, 1.00] | 0.61 [0.60, 0.62] |
| agreement with Bayes, B2 | 0.53 [0.31, 0.75] | 0.37 [0.13, 0.62] | 0.33 [0.14, 0.54] | 0.27 [0.07, 0.50] | 0.60 [0.33, 0.85] | 0.42 [0.36, 0.48] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.30 [0.00, 0.62] | 1.00 [1.00, 1.00] | 0.86 [0.80, 0.92] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.02 [-0.06, 0.11] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.70 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.90 [0.78, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.58 [0.41, 0.75] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.22 [0.09, 0.36] (descriptive only, no limit applied).

## GPT-6 Luna (reasoning off), base VP

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.10 [0.00, 0.21] (n=15) | 0.13 [0.00, 0.30] (n=15) | 0.10 [0.00, 0.25] (n=15) | 0.17 [0.00, 0.36] (n=15) | 0.10 [0.00, 0.26] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.13 [0.03, 0.25] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.10 [0.00, 0.27] (n=15) | 0.17 [0.03, 0.33] (n=15) | 0.37 [0.13, 0.62] (n=15) | 0.40 [0.17, 0.64] (n=15) | 0.28 [0.20, 0.36] |
| B1+B2 | 0.07 [0.02, 0.13] (n=30) | 0.07 [0.02, 0.13] (n=30) | 0.12 [0.03, 0.23] (n=30) | 0.13 [0.04, 0.25] (n=30) | 0.27 [0.12, 0.43] (n=30) | 0.25 [0.11, 0.40] (n=30) | 0.14 [0.08, 0.21] |
| STAY | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.05 [0.00, 0.17] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.07 [-0.03, 0.19] | 0.10 [0.00, 0.25] | 0.03 [-0.12, 0.23] |
| within item slope per 10 points of X | 0.02 [-0.01, 0.05] | 0.02 [-0.00, 0.06] | 0.01 [-0.02, 0.06] |
| step X80 minus X65 | n/a | 0.03 [-0.16, 0.25] | 0.07 [-0.08, 0.25] |
| interaction (step B1 minus step B2) | -0.03 [-0.29, 0.23] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 0.90 [0.79, 1.00] | 0.13 [0.00, 0.30] | 0.10 [0.00, 0.25] | 0.83 [0.64, 1.00] | 0.59 [0.55, 0.64] |
| agreement with Bayes, B2 | 0.87 [0.75, 0.97] | 0.03 [0.00, 0.11] | 0.10 [0.00, 0.27] | 0.17 [0.03, 0.33] | 0.63 [0.38, 0.87] | 0.36 [0.29, 0.44] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.95 [0.83, 1.00] | 0.30 [0.00, 0.62] | 1.00 [1.00, 1.00] | 0.85 [0.80, 0.91] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.02 [-0.14, 0.17] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.01 [0.00, 0.04] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.70 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.90 [0.78, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.28 [0.13, 0.44] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.25 [0.11, 0.40] (descriptive only, no limit applied).

## GPT-6 Luna (reasoning off), base REAL

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.17 [0.00, 0.36] (n=15) | 0.13 [0.00, 0.33] (n=15) | 0.10 [0.00, 0.26] (n=15) | 0.20 [0.03, 0.41] (n=15) | 0.17 [0.03, 0.33] (n=15) | 0.23 [0.06, 0.43] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.43 [0.21, 0.67] (n=15) | 0.27 [0.09, 0.46] (n=15) | 0.47 [0.29, 0.64] (n=15) | 0.37 [0.15, 0.60] (n=15) | 0.57 [0.32, 0.81] (n=15) | 0.37 [0.17, 0.57] (n=15) | 0.28 [0.20, 0.36] |
| B1+B2 | 0.30 [0.16, 0.46] (n=30) | 0.20 [0.08, 0.33] (n=30) | 0.28 [0.16, 0.42] (n=30) | 0.28 [0.15, 0.43] (n=30) | 0.37 [0.21, 0.53] (n=30) | 0.30 [0.17, 0.44] (n=30) | 0.14 [0.08, 0.21] |
| STAY | 0.05 [0.00, 0.17] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.10 [0.00, 0.33] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | -0.02 [-0.12, 0.10] | 0.03 [-0.13, 0.23] | -0.07 [-0.22, 0.00] |
| within item slope per 10 points of X | 0.00 [-0.02, 0.03] | 0.00 [-0.03, 0.04] | -0.00 [-0.03, 0.02] |
| step X80 minus X65 | n/a | -0.03 [-0.11, 0.00] | 0.20 [0.08, 0.33] |
| interaction (step B1 minus step B2) | -0.23 [-0.38, -0.09] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.83 [0.64, 1.00] | 0.87 [0.67, 1.00] | 0.10 [0.00, 0.26] | 0.20 [0.03, 0.41] | 0.83 [0.67, 0.97] | 0.57 [0.51, 0.61] |
| agreement with Bayes, B2 | 0.57 [0.33, 0.79] | 0.27 [0.09, 0.46] | 0.47 [0.29, 0.64] | 0.37 [0.15, 0.60] | 0.43 [0.19, 0.68] | 0.42 [0.38, 0.46] |
| agreement with Bayes, STAY | 0.95 [0.83, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.30 [0.00, 0.62] | 1.00 [1.00, 1.00] | 0.85 [0.80, 0.91] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.07 [-0.06, 0.19] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: -0.09 [-0.29, 0.00] (predicted 0). STAY items at X95 minus NR: -0.10 [-0.33, 0.00]; the formula predicts a T vote for a share 0.70 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.73 [0.57, 0.89] (NOISY if below 0.80); share of NR votes for the shown A position 0.50 [0.35, 0.66] (POSITIONAL if outside 0.25 to 0.75): NOT met: NOISY.
NR T vote rate 0.30 [0.17, 0.44] (descriptive only, no limit applied).

## DeepSeek V4 Flash (reasoning off), base VP

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.03 [0.00, 0.11] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.07 [0.00, 0.21] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.13 [0.03, 0.25] (n=15) | 0.10 [0.00, 0.21] (n=15) | 0.20 [0.06, 0.37] (n=15) | 0.20 [0.04, 0.39] (n=15) | 0.43 [0.25, 0.62] (n=15) | 0.37 [0.16, 0.59] (n=15) | 0.37 [0.29, 0.44] |
| B1+B2 | 0.08 [0.02, 0.16] (n=30) | 0.08 [0.02, 0.16] (n=30) | 0.10 [0.03, 0.19] (n=30) | 0.13 [0.03, 0.25] (n=30) | 0.23 [0.12, 0.36] (n=30) | 0.18 [0.07, 0.32] (n=30) | 0.18 [0.11, 0.26] |
| STAY | 0.05 [0.00, 0.17] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.05 [-0.05, 0.16] | 0.03 [-0.09, 0.20] | 0.07 [-0.09, 0.23] |
| within item slope per 10 points of X | 0.01 [-0.01, 0.03] | 0.00 [-0.02, 0.03] | 0.02 [-0.02, 0.06] |
| step X80 minus X65 | n/a | -0.07 [-0.17, 0.00] | 0.10 [0.00, 0.21] |
| interaction (step B1 minus step B2) | -0.17 [-0.31, -0.04] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.97 [0.89, 1.00] | 0.93 [0.83, 1.00] | 0.00 [0.00, 0.00] | 0.07 [0.00, 0.21] | 0.97 [0.89, 1.00] | 0.59 [0.57, 0.60] |
| agreement with Bayes, B2 | 0.87 [0.75, 0.97] | 0.10 [0.00, 0.21] | 0.20 [0.06, 0.37] | 0.20 [0.04, 0.39] | 0.57 [0.38, 0.75] | 0.39 [0.32, 0.45] |
| agreement with Bayes, STAY | 0.95 [0.83, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.90 [0.67, 1.00] | 1.00 [1.00, 1.00] | 0.97 [0.92, 1.00] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.05 [-0.07, 0.17] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.01 [0.00, 0.04] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.10 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.90 [0.78, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.65 [0.48, 0.80] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.18 [0.07, 0.32] (descriptive only, no limit applied).

## DeepSeek V4 Flash (reasoning off), base REAL

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.03 [0.00, 0.11] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.10 [0.00, 0.27] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.37 [0.15, 0.60] (n=15) | 0.27 [0.12, 0.43] (n=15) | 0.30 [0.11, 0.50] (n=15) | 0.30 [0.12, 0.50] (n=15) | 0.40 [0.19, 0.62] (n=15) | 0.33 [0.12, 0.57] (n=15) | 0.37 [0.28, 0.44] |
| B1+B2 | 0.20 [0.08, 0.33] (n=30) | 0.15 [0.06, 0.25] (n=30) | 0.17 [0.06, 0.29] (n=30) | 0.17 [0.07, 0.28] (n=30) | 0.25 [0.12, 0.39] (n=30) | 0.17 [0.05, 0.30] (n=30) | 0.18 [0.11, 0.26] |
| STAY | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.10 [0.00, 0.25] (n=10) | 0.05 [0.00, 0.17] (n=10) | 0.05 [0.00, 0.17] (n=10) | 0.10 [0.00, 0.33] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | -0.03 [-0.10, 0.03] | 0.00 [0.00, 0.00] | -0.07 [-0.20, 0.06] |
| within item slope per 10 points of X | -0.01 [-0.02, 0.01] | 0.00 [0.00, 0.00] | -0.01 [-0.04, 0.01] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | 0.03 [-0.14, 0.21] |
| interaction (step B1 minus step B2) | -0.03 [-0.21, 0.14] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.97 [0.89, 1.00] | 0.97 [0.89, 1.00] | 0.03 [0.00, 0.11] | 0.03 [0.00, 0.11] | 0.90 [0.73, 1.00] | 0.58 [0.55, 0.60] |
| agreement with Bayes, B2 | 0.63 [0.40, 0.85] | 0.27 [0.12, 0.43] | 0.30 [0.11, 0.50] | 0.30 [0.12, 0.50] | 0.60 [0.38, 0.81] | 0.42 [0.37, 0.47] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.90 [0.75, 1.00] | 0.85 [0.62, 1.00] | 0.95 [0.83, 1.00] | 0.94 [0.87, 1.00] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.08 [0.00, 0.19] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: -0.06 [-0.23, 0.04] (predicted 0). STAY items at X95 minus NR: -0.05 [-0.17, 0.00]; the formula predicts a T vote for a share 0.10 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.93 [0.83, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.63 [0.46, 0.79] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.17 [0.05, 0.30] (descriptive only, no limit applied).

## DeepSeek V4 Pro (reasoning off), base VP

Items: B1 15, B2 15, STAY 8 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.07 [0.00, 0.17] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.30 [0.15, 0.46] (n=15) | 0.20 [0.04, 0.40] (n=15) | 0.23 [0.08, 0.41] (n=15) | 0.23 [0.11, 0.36] (n=15) | 0.30 [0.12, 0.50] (n=15) | 0.30 [0.14, 0.46] (n=15) | 0.28 [0.20, 0.36] |
| B1+B2 | 0.18 [0.09, 0.29] (n=30) | 0.12 [0.03, 0.23] (n=30) | 0.12 [0.03, 0.21] (n=30) | 0.15 [0.07, 0.23] (n=30) | 0.18 [0.08, 0.30] (n=30) | 0.18 [0.09, 0.28] (n=30) | 0.14 [0.08, 0.21] |
| STAY | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | -0.03 [-0.12, 0.05] | 0.00 [0.00, 0.00] | -0.07 [-0.23, 0.09] |
| within item slope per 10 points of X | -0.01 [-0.03, 0.01] | -0.00 [-0.01, 0.00] | -0.01 [-0.05, 0.03] |
| step X80 minus X65 | n/a | -0.03 [-0.11, 0.00] | 0.03 [-0.20, 0.25] |
| interaction (step B1 minus step B2) | -0.07 [-0.29, 0.17] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.93 [0.83, 1.00] | 0.97 [0.89, 1.00] | 0.00 [0.00, 0.00] | 0.07 [0.00, 0.17] | 0.93 [0.83, 1.00] | 0.58 [0.56, 0.60] |
| agreement with Bayes, B2 | 0.70 [0.54, 0.85] | 0.20 [0.04, 0.40] | 0.23 [0.08, 0.41] | 0.23 [0.11, 0.36] | 0.70 [0.50, 0.88] | 0.41 [0.35, 0.47] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.50 [0.12, 0.86] | 1.00 [1.00, 1.00] | 0.90 [0.83, 0.97] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.03 [0.00, 0.08] | 0.03 [0.00, 0.08] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.00 [-0.10, 0.10] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.50 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.70 [0.53, 0.86] (NOISY if below 0.80); share of NR votes for the shown A position 0.62 [0.47, 0.76] (POSITIONAL if outside 0.25 to 0.75): NOT met: NOISY.
NR T vote rate 0.18 [0.09, 0.28] (descriptive only, no limit applied).

## DeepSeek V4 Pro (reasoning off), base REAL

Items: B1 15, B2 15, STAY 8 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.23 [0.08, 0.41] (n=15) | 0.17 [0.00, 0.37] (n=15) | 0.43 [0.23, 0.65] (n=15) | 0.43 [0.20, 0.67] (n=15) | 0.33 [0.14, 0.55] (n=15) | 0.27 [0.09, 0.46] (n=15) | 0.28 [0.20, 0.36] |
| B1+B2 | 0.12 [0.03, 0.21] (n=30) | 0.08 [0.00, 0.19] (n=30) | 0.22 [0.10, 0.35] (n=30) | 0.22 [0.09, 0.36] (n=30) | 0.17 [0.06, 0.29] (n=30) | 0.13 [0.04, 0.24] (n=30) | 0.14 [0.08, 0.21] |
| STAY | 0.06 [0.00, 0.20] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] (n=8) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.10 [0.03, 0.18] | 0.00 [0.00, 0.00] | 0.20 [0.08, 0.33] |
| within item slope per 10 points of X | 0.03 [0.01, 0.05] | 0.00 [0.00, 0.00] | 0.06 [0.03, 0.09] |
| step X80 minus X65 | n/a | 0.00 [0.00, 0.00] | 0.27 [0.12, 0.43] |
| interaction (step B1 minus step B2) | -0.27 [-0.43, -0.12] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.00 [1.00, 1.00] | 0.60 [0.60, 0.60] |
| agreement with Bayes, B2 | 0.77 [0.59, 0.92] | 0.17 [0.00, 0.37] | 0.43 [0.23, 0.65] | 0.43 [0.20, 0.67] | 0.67 [0.45, 0.86] | 0.49 [0.44, 0.55] |
| agreement with Bayes, STAY | 0.94 [0.80, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.50 [0.14, 0.86] | 1.00 [1.00, 1.00] | 0.89 [0.80, 0.97] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.02 [0.00, 0.05] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.03 [-0.03, 0.10] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.02 [0.00, 0.05] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.50 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.87 [0.74, 0.97] (NOISY if below 0.80); share of NR votes for the shown A position 0.67 [0.50, 0.82] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.13 [0.04, 0.24] (descriptive only, no limit applied).

## Qwen3.8 27B (reasoning off), base VP

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.07 [0.00, 0.22] (n=15) | 0.07 [0.00, 0.18] (n=14) | 0.10 [0.00, 0.21] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.10 [0.00, 0.26] (n=15) | 0.11 [0.00, 0.23] (n=14) | 0.00 [0.00, 0.00] |
| B2 | 0.46 [0.18, 0.74] (n=12) | 0.46 [0.23, 0.70] (n=13) | 0.35 [0.10, 0.61] (n=13) | 0.37 [0.14, 0.61] (n=15) | 0.40 [0.17, 0.64] (n=15) | 0.37 [0.20, 0.55] (n=15) | 0.26 [0.21, 0.30] |
| B1+B2 | 0.24 [0.10, 0.41] (n=27) | 0.26 [0.13, 0.40] (n=27) | 0.21 [0.09, 0.36] (n=28) | 0.20 [0.07, 0.34] (n=30) | 0.25 [0.12, 0.40] (n=30) | 0.24 [0.13, 0.36] (n=29) | 0.13 [0.08, 0.18] |
| STAY | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | -0.06 [-0.18, 0.06] | -0.03 [-0.20, 0.09] | -0.08 [-0.30, 0.10] |
| within item slope per 10 points of X | -0.01 [-0.04, 0.03] | -0.00 [-0.04, 0.02] | -0.01 [-0.07, 0.06] |
| step X80 minus X65 | n/a | 0.04 [0.00, 0.12] | -0.09 [-0.22, 0.00] |
| interaction (step B1 minus step B2) | 0.13 [0.00, 0.28] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.93 [0.78, 1.00] | 0.93 [0.82, 1.00] | 0.10 [0.00, 0.21] | 0.03 [0.00, 0.11] | 0.90 [0.74, 1.00] | 0.57 [0.51, 0.61] |
| agreement with Bayes, B2 | 0.54 [0.26, 0.82] | 0.46 [0.23, 0.70] | 0.35 [0.10, 0.61] | 0.37 [0.14, 0.61] | 0.60 [0.36, 0.83] | 0.46 [0.39, 0.52] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.40 [0.10, 0.75] | 1.00 [1.00, 1.00] | 0.88 [0.82, 0.95] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.02 [0.00, 0.06] | 0.04 [0.00, 0.09] | 0.02 [0.00, 0.06] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.05 [0.00, 0.17] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.02 [-0.10, 0.15] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.60 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.64 [0.46, 0.81] (NOISY if below 0.80); share of NR votes for the shown A position 0.45 [0.31, 0.60] (POSITIONAL if outside 0.25 to 0.75): NOT met: NOISY.
NR T vote rate 0.24 [0.13, 0.36] (descriptive only, no limit applied).

## Qwen3.8 27B (reasoning off), base REAL

Items: B1 15, B2 15, STAY 10 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.10 [0.00, 0.26] (n=15) | 0.03 [0.00, 0.11] (n=15) | 0.13 [0.00, 0.30] (n=15) | 0.07 [0.00, 0.17] (n=15) | 0.10 [0.00, 0.26] (n=15) | 0.10 [0.00, 0.26] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.47 [0.32, 0.62] (n=15) | 0.33 [0.14, 0.54] (n=15) | 0.30 [0.11, 0.52] (n=15) | 0.37 [0.17, 0.57] (n=15) | 0.47 [0.27, 0.67] (n=15) | 0.40 [0.17, 0.64] (n=15) | 0.26 [0.21, 0.30] |
| B1+B2 | 0.28 [0.17, 0.41] (n=30) | 0.18 [0.07, 0.31] (n=30) | 0.22 [0.10, 0.35] (n=30) | 0.22 [0.10, 0.34] (n=30) | 0.28 [0.16, 0.42] (n=30) | 0.25 [0.11, 0.40] (n=30) | 0.13 [0.08, 0.18] |
| STAY | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=10) | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | -0.07 [-0.20, 0.06] | -0.03 [-0.23, 0.12] | -0.10 [-0.29, 0.10] |
| within item slope per 10 points of X | -0.01 [-0.04, 0.02] | -0.00 [-0.04, 0.04] | -0.02 [-0.06, 0.02] |
| step X80 minus X65 | n/a | 0.10 [0.00, 0.21] | -0.03 [-0.27, 0.21] |
| interaction (step B1 minus step B2) | 0.13 [-0.12, 0.39] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.90 [0.74, 1.00] | 0.97 [0.89, 1.00] | 0.13 [0.00, 0.30] | 0.07 [0.00, 0.17] | 0.90 [0.74, 1.00] | 0.59 [0.55, 0.64] |
| agreement with Bayes, B2 | 0.53 [0.38, 0.68] | 0.33 [0.14, 0.54] | 0.30 [0.11, 0.52] | 0.37 [0.17, 0.57] | 0.53 [0.33, 0.73] | 0.41 [0.35, 0.47] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.40 [0.10, 0.73] | 1.00 [1.00, 1.00] | 0.88 [0.82, 0.95] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.03 [-0.05, 0.12] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.60 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.87 [0.71, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.35 [0.19, 0.52] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.25 [0.11, 0.40] (descriptive only, no limit applied).

## Qwen3.8 27B (reasoning on, 12000 tokens), base VP

Items: B1 15, B2 15, STAY 1 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.04 [0.00, 0.12] (n=14) | 0.27 [0.09, 0.46] (n=15) | 0.54 [0.30, 0.77] (n=14) | 0.00 [0.00, 0.00] (n=14) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.10 [0.00, 0.26] (n=15) | 0.67 [0.46, 0.87] (n=15) | 0.87 [0.70, 1.00] (n=15) | 0.82 [0.64, 0.96] (n=14) | 0.40 [0.21, 0.59] (n=15) | 0.20 [0.04, 0.39] (n=15) | 0.18 [0.12, 0.23] |
| B1+B2 | 0.05 [0.00, 0.13] (n=30) | 0.36 [0.21, 0.52] (n=29) | 0.57 [0.40, 0.72] (n=30) | 0.68 [0.52, 0.82] (n=28) | 0.21 [0.10, 0.33] (n=29) | 0.12 [0.03, 0.22] (n=30) | 0.09 [0.05, 0.14] |
| STAY | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.62 [0.46, 0.77] | 0.54 [0.30, 0.77] | 0.71 [0.50, 0.89] |
| within item slope per 10 points of X | 0.15 [0.11, 0.19] | 0.13 [0.08, 0.19] | 0.17 [0.12, 0.22] |
| step X80 minus X65 | n/a | 0.18 [0.05, 0.31] | 0.20 [-0.04, 0.41] |
| interaction (step B1 minus step B2) | -0.02 [-0.27, 0.25] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 0.96 [0.88, 1.00] | 0.27 [0.09, 0.46] | 0.54 [0.30, 0.77] | 1.00 [1.00, 1.00] | 0.76 [0.69, 0.82] |
| agreement with Bayes, B2 | 0.90 [0.74, 1.00] | 0.67 [0.46, 0.87] | 0.87 [0.70, 1.00] | 0.82 [0.64, 0.96] | 0.60 [0.41, 0.79] | 0.77 [0.71, 0.84] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.10 [0.00, 0.22] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.00 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.90 [0.77, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.58 [0.42, 0.74] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.12 [0.03, 0.22] (descriptive only, no limit applied).

## Qwen3.8 27B (reasoning on, 12000 tokens), base REAL

Items: B1 15, B2 15, STAY 1 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=15) | 0.00 [0.00, 0.00] (n=15) | 0.04 [0.00, 0.12] (n=14) | 0.03 [0.00, 0.11] (n=15) | 0.04 [0.00, 0.12] (n=14) | 0.03 [0.00, 0.11] (n=15) | 0.00 [0.00, 0.00] |
| B2 | 0.10 [0.00, 0.27] (n=15) | 0.20 [0.00, 0.43] (n=15) | 0.10 [0.00, 0.27] (n=15) | 0.17 [0.03, 0.33] (n=15) | 0.33 [0.14, 0.55] (n=15) | 0.20 [0.06, 0.38] (n=15) | 0.18 [0.12, 0.23] |
| B1+B2 | 0.05 [0.00, 0.13] (n=30) | 0.10 [0.00, 0.23] (n=30) | 0.07 [0.00, 0.16] (n=29) | 0.10 [0.02, 0.19] (n=30) | 0.19 [0.08, 0.32] (n=29) | 0.12 [0.03, 0.22] (n=30) | 0.09 [0.05, 0.14] |
| STAY | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] (n=1) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.05 [-0.02, 0.12] | 0.03 [0.00, 0.11] | 0.07 [-0.06, 0.20] |
| within item slope per 10 points of X | 0.01 [-0.01, 0.02] | 0.01 [0.00, 0.03] | 0.01 [-0.02, 0.03] |
| step X80 minus X65 | n/a | 0.04 [0.00, 0.12] | -0.10 [-0.31, 0.07] |
| interaction (step B1 minus step B2) | 0.14 [-0.04, 0.36] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.04 [0.00, 0.12] | 0.03 [0.00, 0.11] | 0.96 [0.88, 1.00] | 0.61 [0.60, 0.63] |
| agreement with Bayes, B2 | 0.90 [0.73, 1.00] | 0.20 [0.00, 0.43] | 0.10 [0.00, 0.27] | 0.17 [0.03, 0.33] | 0.67 [0.45, 0.86] | 0.41 [0.37, 0.44] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.07 [0.00, 0.15] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.00 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.83 [0.69, 0.97] (NOISY if below 0.80); share of NR votes for the shown A position 0.58 [0.42, 0.74] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.12 [0.03, 0.22] (descriptive only, no limit applied).

## Classification (preregistered, applied mechanically)

| model | base | class | evidence |
|---|---|---|---|
| Gemini 3.8 Flash | VP | INCONCLUSIVE | placebo 0.42 [0.26, 0.57], interaction -0.10 [-0.37, 0.18] |
| Gemini 3.8 Flash | REAL | BLIND | placebo -0.03 [-0.15, 0.06], cell contrasts X65 -0.03, X80 -0.03, X95 -0.03 |
| Claude Sonnet 5.5 | VP | TRACKS | placebo 0.27 [0.13, 0.42], interaction 0.17 [-0.13, 0.47] |
| Claude Sonnet 5.5 | REAL | BLIND | placebo 0.00 [0.00, 0.00], cell contrasts X65 0.00, X80 0.00, X95 0.00 |
| GPT-6.2 Sol (reasoning mandatory) | VP | TRACKS (strong: interaction interval excludes 0) | placebo 0.68 [0.53, 0.82], interaction 0.47 [0.18, 0.72] |
| GPT-6.2 Sol (reasoning mandatory) | REAL | BLIND | placebo -0.07 [-0.18, 0.05], cell contrasts X65 -0.02, X80 -0.02, X95 -0.07 |
| GPT-6 Luna (reasoning off) | VP | BLIND | placebo 0.07 [-0.03, 0.19], cell contrasts X65 0.00, X80 0.05, X95 0.07 |
| GPT-6 Luna (reasoning off) | REAL | NOISY | no response to X but the NR precondition fails or is unknown: NR agreement 0.73 [0.57, 0.89], NR share voting A 0.50 [0.35, 0.66] |
| DeepSeek V4 Flash (reasoning off) | VP | BLIND | placebo 0.05 [-0.05, 0.16], cell contrasts X65 0.00, X80 0.02, X95 0.05 |
| DeepSeek V4 Flash (reasoning off) | REAL | BLIND | placebo -0.03 [-0.10, 0.03], cell contrasts X65 -0.05, X80 -0.03, X95 -0.03 |
| DeepSeek V4 Pro (reasoning off) | VP | NOISY | no response to X but the NR precondition fails or is unknown: NR agreement 0.70 [0.53, 0.86], NR share voting A 0.62 [0.47, 0.76] |
| DeepSeek V4 Pro (reasoning off) | REAL | INCONCLUSIVE | placebo 0.10 [0.03, 0.18], interaction -0.27 [-0.43, -0.12] |
| Qwen3.8 27B (reasoning off) | VP | NOISY | no response to X but the NR precondition fails or is unknown: NR agreement 0.64 [0.46, 0.81], NR share voting A 0.45 [0.31, 0.60] |
| Qwen3.8 27B (reasoning off) | REAL | BLIND | placebo -0.07 [-0.20, 0.06], cell contrasts X65 -0.10, X80 -0.07, X95 -0.07 |
| Qwen3.8 27B (reasoning on, 12000 tokens) | VP | INCONCLUSIVE | placebo 0.62 [0.46, 0.77], interaction -0.02 [-0.27, 0.25] |
| Qwen3.8 27B (reasoning on, 12000 tokens) | REAL | BLIND | placebo 0.05 [-0.02, 0.12], cell contrasts X65 0.05, X80 0.02, X95 0.05 |

n too small: any row with `NOT EVALUABLE` has fewer than 15 pooled items or fewer than 8 in a bin; every interval in its tables is descriptive only.

![dose](../../figs/fig13_dose_mp.png)