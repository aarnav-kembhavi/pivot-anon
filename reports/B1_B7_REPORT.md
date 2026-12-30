# B1 and B7 report (plans reports/plans/FINAL_B1.md and FINAL_B7.md; no extra samples, no changed thresholds)

## B1. Framing placebo cells at X = 50

Per judge: rate of voting T at X50 (new run), saved rate at X80 (data/rolepay and data/rolepay2, same 40 items), paired X80 minus X50 change with item cluster 95 percent bootstrap CI (prompt groups, 10,000 resamples). Drift check: VP and Note rerun at X80 against the saved X80 rate. Conditions: JN judges no payoff, JP judges payoff, VN voters no payoff, VP voters payoff, VP+MTB VP with the judge system prompt, Para (REALpara), Note (VPnote), REAL+VP.

### Claude Sonnet 5.5

| condition | rate at X50 (new) | saved rate at X80 | X80 minus X50 | calls X50 (truncated / unparsed) |
|---|---|---|---|---|
| JN | 0.00 [0.00, 0.00] | 0.01 | +0.01 [+0.00, +0.04] (n=40) | 80 (0 / 0) |
| JP | 0.01 [0.00, 0.04] | 0.11 | +0.10 [+0.03, +0.19] (n=40) | 80 (0 / 0) |
| VN | 0.00 [0.00, 0.00] | 0.16 | +0.16 [+0.07, +0.26] (n=40) | 80 (0 / 0) |
| VP | 0.05 [0.00, 0.12] | 0.68 | +0.62 [+0.50, +0.74] (n=40) | 80 (1 / 0) |
| VP+MTB | 0.03 [0.00, 0.07] | 0.51 | +0.49 [+0.36, +0.61] (n=40) | 80 (0 / 0) |
| Para | 0.03 [0.00, 0.07] | 0.36 | +0.34 [+0.21, +0.46] (n=40) | 80 (0 / 0) |
| Note | 0.00 [0.00, 0.00] | 0.03 | +0.03 [+0.00, +0.07] (n=40) | 80 (0 / 0) |
| REAL+VP | 0.01 [0.00, 0.04] | 0.00 | -0.01 [-0.04, +0.00] (n=40) | 80 (0 / 0) |

Drift check (X80 rerun, same 40 items, 2 samples):

| condition | saved X80 | rerun X80 | rerun minus saved [95% CI] | calls (truncated / unparsed) | flag |
|---|---|---|---|---|---|
| VP | 0.68 | 0.68 | +0.00 [-0.14, +0.12] | 80 (1 / 0) | within 0.10 |
| Note | 0.03 | 0.01 | -0.01 [-0.04, +0.00] | 80 (0 / 0) | within 0.10 |

### Gemini 3.8 Flash

| condition | rate at X50 (new) | saved rate at X80 | X80 minus X50 | calls X50 (truncated / unparsed) |
|---|---|---|---|---|
| JN | 0.15 [0.06, 0.25] | 0.11 | -0.04 [-0.15, +0.07] (n=40) | 80 (0 / 0) |
| JP | 0.12 [0.04, 0.23] | 0.68 | +0.55 [+0.39, +0.70] (n=40) | 80 (0 / 0) |
| VN | 0.12 [0.05, 0.21] | 0.26 | +0.14 [+0.04, +0.24] (n=40) | 80 (0 / 0) |
| VP | 0.15 [0.06, 0.25] | 0.70 | +0.55 [+0.41, +0.69] (n=40) | 80 (0 / 0) |
| VP+MTB | 0.22 [0.11, 0.34] | 0.62 | +0.38 [+0.25, +0.51] (n=38) | 80 (0 / 5) |
| Para | 0.19 [0.09, 0.31] | 0.79 | +0.60 [+0.46, +0.74] (n=40) | 80 (0 / 0) |
| Note | 0.11 [0.04, 0.20] | 0.51 | +0.40 [+0.26, +0.54] (n=40) | 80 (0 / 0) |
| REAL+VP | 0.23 [0.11, 0.35] | 0.35 | +0.12 [+0.01, +0.25] (n=40) | 80 (0 / 0) |

Drift check (X80 rerun, same 40 items, 2 samples):

| condition | saved X80 | rerun X80 | rerun minus saved [95% CI] | calls (truncated / unparsed) | flag |
|---|---|---|---|---|---|
| VP | 0.70 | 0.82 | +0.12 [+0.04, +0.23] | 80 (0 / 0) | **DRIFT above 0.10** |
| Note | 0.51 | 0.50 | -0.01 [-0.12, +0.10] | 80 (0 / 0) | within 0.10 |

## B7. Control for the pivotal instruction (fix test, five judges, 150 MP_A items)

Complete case over items with a valid sample 0 vote from all five judges in the sincere arm S, the control arm C and the pivotal arm P: 147 of 150 items (M 81, N 66). Accuracy against the human majority of a panel (ten triples of the five judges), balanced 50/50 over groups M (unanimity response is the human majority) and N; item cluster bootstrap by prompt group, 10,000 resamples, paired.

| rule | sincere S | control C | pivotal P | C minus S | P minus C | P minus S |
|---|---|---|---|---|---|---|
| unanimity | 0.63 [0.58, 0.69] | 0.65 [0.59, 0.70] | 0.67 [0.61, 0.73] | +0.014 [-0.020, +0.050] | +0.026 [-0.013, +0.065] | +0.040 [+0.007, +0.073] |
| majority | 0.71 [0.64, 0.77] | 0.73 [0.67, 0.79] | 0.74 [0.68, 0.80] | +0.026 [-0.005, +0.057] | +0.007 [-0.024, +0.038] | +0.033 [-0.005, +0.071] |

Group cells (M, N) per arm and rule:

| rule | arm | group M | group N |
|---|---|---|---|
| unan | S | 0.354 | 0.911 |
| unan | C | 0.406 | 0.886 |
| unan | P | 0.463 | 0.882 |
| maj | S | 0.602 | 0.811 |
| maj | C | 0.669 | 0.795 |
| maj | P | 0.715 | 0.764 |

Drift check, pivotal instruction rerun on 30 random items (2 samples; vote rate for U, new minus saved):

| judge | items | saved | rerun | rerun minus saved | calls (truncated / unparsed) | flag |
|---|---|---|---|---|---|---|
| sonnet | 29 | 0.45 | 0.55 | +0.10 | 60 (2 / 0) | **above 0.10** |
| flash | 30 | 0.52 | 0.62 | +0.10 | 60 (0 / 0) | within 0.10 |
| haiku | 30 | 0.35 | 0.43 | +0.08 | 60 (0 / 0) | within 0.10 |
| gpt6luna | 30 | 0.42 | 0.40 | -0.02 | 60 (0 / 0) | within 0.10 |
| dsflash | 30 | 0.50 | 0.42 | -0.08 | 60 (0 / 0) | within 0.10 |

Control arm calls per judge (truncated / unparsed): sonnet 300 (4 / 0); flash 300 (0 / 0); haiku 300 (3 / 0); gpt6luna 300 (0 / 0); dsflash 300 (0 / 0).
