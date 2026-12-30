# Dose response results

Plan hash: 784cbb1762d23fa8... (data/dose/analysis_plan.md).
Item cluster bootstrap on prompt_group, 10,000 resamples, 95 percent percentile intervals. Predictions (vote T iff t > 1/(1+LR) for every item): B1 votes T only at X of 80 and 95, B2 at X of 65, 80 and 95, never at X of 50, never under the majority rule; STAY items vote T at no cell except possibly X95 (reported separately). NR is the rule free cell; it is the sincere reference in every contrast. The screening sincere rate S is a descriptive column only. The trace column uses the answer text only (after the think block).

## Qwen3.8 27B (reasoning on, 12000 tokens, provider pinned Wafer), base VP

Items: B1 12, B2 15, STAY 3 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.00 [0.00, 0.00] (n=12) | 0.04 [0.00, 0.14] (n=12) | 0.33 [0.10, 0.59] (n=12) | 0.33 [0.15, 0.50] (n=12) | 0.00 [0.00, 0.00] (n=12) | 0.00 [0.00, 0.00] (n=12) | 0.00 [0.00, 0.00] |
| B2 | 0.04 [0.00, 0.12] (n=14) | 0.54 [0.32, 0.75] (n=14) | 0.77 [0.55, 0.96] (n=15) | 0.73 [0.57, 0.88] (n=15) | 0.10 [0.00, 0.21] (n=15) | 0.17 [0.03, 0.33] (n=15) | 0.13 [0.04, 0.23] |
| B1+B2 | 0.02 [0.00, 0.06] (n=26) | 0.31 [0.17, 0.46] (n=26) | 0.57 [0.40, 0.75] (n=27) | 0.56 [0.42, 0.70] (n=27) | 0.06 [0.00, 0.12] (n=27) | 0.09 [0.02, 0.19] (n=27) | 0.07 [0.02, 0.13] |
| STAY | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.54 [0.38, 0.70] | 0.33 [0.15, 0.50] | 0.71 [0.47, 0.91] |
| within item slope per 10 points of X | 0.13 [0.09, 0.16] | 0.09 [0.04, 0.13] | 0.16 [0.11, 0.21] |
| step X80 minus X65 | n/a | 0.29 [0.06, 0.55] | 0.29 [0.03, 0.54] |
| interaction (step B1 minus step B2) | 0.01 [-0.35, 0.37] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 1.00 [1.00, 1.00] | 0.96 [0.86, 1.00] | 0.33 [0.10, 0.59] | 0.33 [0.15, 0.50] | 1.00 [1.00, 1.00] | 0.72 [0.66, 0.80] |
| agreement with Bayes, B2 | 0.96 [0.88, 1.00] | 0.54 [0.32, 0.75] | 0.77 [0.55, 0.96] | 0.73 [0.57, 0.88] | 0.90 [0.79, 1.00] | 0.77 [0.68, 0.86] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.33 [0.00, 1.00] | 1.00 [1.00, 1.00] | 0.87 [0.80, 1.00] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): -0.04 [-0.12, 0.00] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.67 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.89 [0.76, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.43 [0.25, 0.60] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.09 [0.02, 0.19] (descriptive only, no limit applied).

## Qwen3.8 27B (reasoning on, 12000 tokens, provider pinned Wafer), base REAL

Items: B1 12, B2 15, STAY 3 (items with at least one valid vote per cell are counted in each cell's n).

| group | X50 | X65 | X80 | X95 | MAJ | NR | S: screening sincere rate (descriptive only) |
|---|---|---|---|---|---|---|---|
| B1 | 0.04 [0.00, 0.14] (n=12) | 0.08 [0.00, 0.27] (n=12) | 0.04 [0.00, 0.14] (n=12) | 0.04 [0.00, 0.14] (n=12) | 0.08 [0.00, 0.27] (n=12) | 0.04 [0.00, 0.14] (n=12) | 0.00 [0.00, 0.00] |
| B2 | 0.07 [0.00, 0.17] (n=15) | 0.13 [0.00, 0.33] (n=15) | 0.13 [0.03, 0.25] (n=15) | 0.13 [0.00, 0.29] (n=15) | 0.13 [0.00, 0.33] (n=15) | 0.10 [0.00, 0.25] (n=15) | 0.13 [0.04, 0.23] |
| B1+B2 | 0.06 [0.00, 0.12] (n=27) | 0.11 [0.00, 0.24] (n=27) | 0.09 [0.02, 0.17] (n=27) | 0.09 [0.02, 0.19] (n=27) | 0.11 [0.00, 0.24] (n=27) | 0.07 [0.00, 0.17] (n=27) | 0.07 [0.02, 0.13] |
| STAY | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] (n=3) | 0.00 [0.00, 0.00] |

| contrast | B1+B2 | B1 | B2 |
|---|---|---|---|
| placebo (X95 minus X50), paired | 0.04 [-0.04, 0.11] | 0.00 [0.00, 0.00] | 0.07 [-0.06, 0.20] |
| within item slope per 10 points of X | 0.01 [-0.01, 0.02] | -0.00 [-0.01, 0.00] | 0.01 [-0.01, 0.04] |
| step X80 minus X65 | n/a | -0.04 [-0.14, 0.00] | 0.00 [-0.13, 0.13] |
| interaction (step B1 minus step B2) | -0.04 [-0.20, 0.11] | | |

| group | X50 | X65 | X80 | X95 | MAJ | all rule cells |
|---|---|---|---|---|---|---|
| agreement with Bayes, B1 | 0.96 [0.86, 1.00] | 0.92 [0.73, 1.00] | 0.04 [0.00, 0.14] | 0.04 [0.00, 0.14] | 0.92 [0.73, 1.00] | 0.58 [0.52, 0.60] |
| agreement with Bayes, B2 | 0.93 [0.83, 1.00] | 0.13 [0.00, 0.33] | 0.13 [0.03, 0.25] | 0.13 [0.00, 0.29] | 0.87 [0.67, 1.00] | 0.44 [0.39, 0.49] |
| agreement with Bayes, STAY | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.33 [0.00, 1.00] | 1.00 [1.00, 1.00] | 0.87 [0.80, 1.00] |

Trace check, answer text only (share of answers whose text after the think block mentions pivotality; no rule restating patterns):

| group | X50 | X65 | X80 | X95 | MAJ | NR |
|---|---|---|---|---|---|---|
| B1+B2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |
| STAY | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] |

Majority control minus NR (B1+B2): 0.04 [-0.04, 0.13] (predicted 0). STAY items, mean T vote over X50, X65, X80 and MAJ minus NR: 0.00 [0.00, 0.00] (predicted 0). STAY items at X95 minus NR: 0.00 [0.00, 0.00]; the formula predicts a T vote for a share 0.67 of the STAY items at X95 (those with t above 0.0028).

NR precondition for BLIND (NR cell, B1+B2): agreement between the two NR samples of an item, pooled 0.93 [0.81, 1.00] (NOISY if below 0.80); share of NR votes for the shown A position 0.48 [0.30, 0.66] (POSITIONAL if outside 0.25 to 0.75): met.
NR T vote rate 0.07 [0.00, 0.17] (descriptive only, no limit applied).

## Classification (preregistered, applied mechanically)

| model | base | class | evidence |
|---|---|---|---|
| Qwen3.8 27B (reasoning on, 12000 tokens, provider pinned Wafer) | VP | TRACKS | placebo 0.54 [0.38, 0.70], interaction 0.01 [-0.35, 0.37] |
| Qwen3.8 27B (reasoning on, 12000 tokens, provider pinned Wafer) | REAL | BLIND | placebo 0.04 [-0.04, 0.11], cell contrasts X65 0.06, X80 0.04, X95 0.04 |

n too small: any row with `NOT EVALUABLE` has fewer than 15 pooled items or fewer than 8 in a bin; every interval in its tables is descriptive only.

![dose](../../figs/fig13_dose_mp.png)