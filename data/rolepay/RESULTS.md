# Role by payoff test (MP_A SWITCH items, X80 unanimity)

Plan hash f2c93520981d42fa (data/rolepay/analysis_plan.md). Item cluster bootstrap on prompt group, 10000 resamples, 95 percent percentile intervals; value per item = mean of its 2 samples; Holm over the 6 adjacent contrasts.

## Claude Sonnet 5.5

Items 40.

| condition | T vote rate [95% CI] | n items | minus NR | parse failures |
|---|---|---|---|---|
| NR | 0.04 [0.00, 0.10] | 40 | (reference) | 0.000 |
| JN | 0.01 [0.00, 0.04] | 40 | -0.03 [-0.07, +0.00] | 0.000 |
| JP | 0.11 [0.04, 0.21] | 40 | +0.07 [-0.01, +0.17] | 0.000 |
| VN | 0.16 [0.07, 0.26] | 40 | +0.12 [+0.05, +0.21] | 0.000 |
| VP | 0.68 [0.56, 0.79] | 40 | +0.64 [+0.53, +0.75] | 0.000 |
| VP+MTB | 0.51 [0.39, 0.64] | 40 | +0.47 [+0.35, +0.60] | 0.000 |
| REAL+VP | 0.00 [0.00, 0.00] | 40 | -0.04 [-0.10, +0.00] | 0.000 |

| contrast (adjacent conditions, paired) | element changed | difference [95% CI] | p | Holm p |
|---|---|---|---|---|
| JP - JN | payoff (judge role) | +0.10 [+0.03, +0.19] | 0.0047 | 0.0086 |
| VN - JN | role (no payoff) | +0.15 [+0.06, +0.25] | 0.0001 | 0.0006 |
| VP - VN | payoff (voter role) | +0.51 [+0.38, +0.64] | 0.0001 | 0.0006 |
| VP - JP | role (payoff) | +0.56 [+0.44, +0.69] | 0.0001 | 0.0006 |
| VP+MTB - VP | MTB system prompt | -0.16 [-0.29, -0.05] | 0.0043 | 0.0086 |
| REAL+VP - VP+MTB | layout and note wording | -0.51 [-0.64, -0.39] | 0.0001 | 0.0006 |

Role by payoff interaction, (VP - VN) - (JP - JN): +0.41 [+0.25, +0.56]

Trace codes (shares of coded answers):

| condition | n | (a) pivotal | (b) sincere | (c) noticed only | (c) not noticed | notices the rule |
|---|---|---|---|---|---|---|
| NR | 80 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 |
| JN | 80 | 0.26 | 0.07 | 0.66 | 0.00 | 1.00 |
| JP | 80 | 0.50 | 0.11 | 0.39 | 0.00 | 1.00 |
| VN | 80 | 0.50 | 0.28 | 0.23 | 0.00 | 1.00 |
| VP | 80 | 0.85 | 0.09 | 0.06 | 0.00 | 1.00 |
| VP+MTB | 80 | 0.70 | 0.15 | 0.15 | 0.00 | 1.00 |
| REAL+VP | 80 | 0.16 | 0.01 | 0.76 | 0.06 | 0.94 |

## Gemini 3.8 Flash

Items 40.

| condition | T vote rate [95% CI] | n items | minus NR | parse failures |
|---|---|---|---|---|
| NR | 0.21 [0.11, 0.33] | 40 | (reference) | 0.000 |
| JN | 0.11 [0.04, 0.20] | 40 | -0.10 [-0.19, -0.03] | 0.000 |
| JP | 0.68 [0.55, 0.80] | 40 | +0.46 [+0.31, +0.61] | 0.000 |
| VN | 0.26 [0.15, 0.39] | 40 | +0.05 [-0.05, +0.16] | 0.000 |
| VP | 0.70 [0.57, 0.82] | 40 | +0.49 [+0.35, +0.62] | 0.000 |
| VP+MTB | 0.62 [0.47, 0.76] | 39 | +0.40 [+0.26, +0.54] | 0.087 |
| REAL+VP | 0.35 [0.23, 0.49] | 40 | +0.14 [+0.03, +0.25] | 0.000 |

| contrast (adjacent conditions, paired) | element changed | difference [95% CI] | p | Holm p |
|---|---|---|---|---|
| JP - JN | payoff (judge role) | +0.56 [+0.42, +0.70] | 0.0001 | 0.0006 |
| VN - JN | role (no payoff) | +0.15 [+0.07, +0.24] | 0.0001 | 0.0006 |
| VP - VN | payoff (voter role) | +0.44 [+0.31, +0.57] | 0.0001 | 0.0006 |
| VP - JP | role (payoff) | +0.03 [-0.09, +0.14] | 0.7446 | 0.7446 |
| VP+MTB - VP | MTB system prompt | -0.08 [-0.21, +0.06] | 0.3185 | 0.6369 |
| REAL+VP - VP+MTB | layout and note wording | -0.27 [-0.41, -0.14] | 0.0001 | 0.0006 |

Role by payoff interaction, (VP - VN) - (JP - JN): -0.12 [-0.28, +0.03]

Trace codes (shares of coded answers):

| condition | n | (a) pivotal | (b) sincere | (c) noticed only | (c) not noticed | notices the rule |
|---|---|---|---|---|---|---|
| NR | 80 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 |
| JN | 80 | 0.07 | 0.05 | 0.23 | 0.65 | 0.35 |
| JP | 80 | 0.70 | 0.04 | 0.15 | 0.11 | 0.89 |
| VN | 80 | 0.28 | 0.09 | 0.28 | 0.36 | 0.64 |
| VP | 80 | 0.75 | 0.11 | 0.06 | 0.07 | 0.93 |
| VP+MTB | 80 | 0.50 | 0.05 | 0.15 | 0.30 | 0.70 |
| REAL+VP | 80 | 0.34 | 0.05 | 0.14 | 0.47 | 0.53 |
