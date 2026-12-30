# Part A report (free, saved data only)

Plan: reports/plans/FINAL_PART_A.md (hash in reports/HASH_LOG.md). Code: final_a1.py, final_a2.py, final_a4.py, final_a5.py, final_a6.py, final_a7.py. Everything labelled exploratory unless it reproduces a hashed analysis. Note: PIVOTALITY_RESULTS.md does not exist in the project; the paper and its placeholder tags were not available to me, so IDs are assigned by the task order.

## A1. Weights without X = 95 (exploratory)

P(vote T) = sigmoid(beta [logit t + w log LR]); original fit on X50 to X95, new fit on X50, X65, X80 (2,000 cluster bootstrap resamples). LL = log likelihood of the original and of the new parameters on the shared X50 to X80 cells. X80 minus X50 over all fit items (B2 only in the last column), paired, cluster bootstrap.

| pool | judge | base | n votes (orig / new) | w original | w new | beta original | beta new | LL orig params / new params | X80 - X50 all items | X80 - X50 B2 |
|---|---|---|---|---|---|---|---|---|---|---|
| POOL_A | Haiku | REAL | 304 / 228 | -0.03 [-0.20, 0.06] | 0.02 [-0.21, 0.18] | 1.93 [1.40, 3.03] | 1.96 [1.39, 3.29] | -59.4 / -59.2 | -0.01 [-0.09, +0.05] (38 items) | -0.03 [-0.23, +0.13] (15 items) |
| POOL_A | Haiku | VP | 304 / 228 | -0.01 [-0.12, 0.06] | -0.02 [-2.00, 0.16] | 3.03 [1.78, 8.14] | 3.30 [1.89, 12.09] | -31.2 / -30.9 | +0.04 [-0.01, +0.12] (38 items) | +0.07 [-0.07, +0.23] (15 items) |
| POOL_A | Sonnet | REAL | 185 / 139 | not identified | not identified | n/i | n/i | n/a | +0.00 [+0.00, +0.00] (23 items) | +0.00 [+0.00, +0.00] (8 items) |
| POOL_A | Sonnet | VP | 191 / 143 | 0.17 [0.08, 0.24] | 0.45 [0.29, 0.62] | 1.39 [1.02, 1.91] | 2.09 [1.62, 3.09] | -60.3 / -53.4 | +0.38 [+0.20, +0.57] (24 items) | +0.61 [+0.33, +0.83] (9 items) |
| POOL_A | Opus | REAL | 144 / 108 | 0.00 [-0.02, 0.06] | -0.06 [-0.11, 0.03] | 3.80 [2.22, 4.34] | 3.47 [1.99, 3.97] | -16.1 / -16.0 | -0.03 [-0.08, +0.00] (18 items) | -0.06 [-0.17, +0.00] (9 items) |
| POOL_A | Opus | VP | 144 / 108 | 0.02 [-0.04, 0.07] | 0.10 [-0.13, 0.22] | 2.90 [1.91, 6.06] | 3.40 [1.89, 9.36] | -25.2 / -24.8 | +0.08 [-0.06, +0.22] (18 items) | +0.17 [-0.11, +0.44] (9 items) |
| MP_A | Sonnet | REAL | 240 / 180 | not identified | not identified | n/i | n/i | n/a | +0.00 [+0.00, +0.00] (30 items) | +0.00 [+0.00, +0.00] (15 items) |
| MP_A | Sonnet | VP | 240 / 180 | 0.14 [0.06, 0.23] | 0.48 [0.35, 0.60] | 1.37 [1.03, 1.86] | 2.46 [1.89, 3.56] | -84.8 / -68.2 | +0.53 [+0.40, +0.67] (30 items) | +0.73 [+0.60, +0.87] (15 items) |
| MP_A | Flash | REAL | 304 / 228 | 0.01 [-0.07, 0.09] | 0.03 [-0.19, 0.19] | 2.23 [1.66, 3.79] | 2.27 [1.68, 3.75] | -55.0 / -55.0 | -0.03 [-0.09, +0.03] (38 items) | -0.07 [-0.23, +0.07] (15 items) |
| MP_A | Flash | VP | 304 / 228 | 0.25 [0.19, 0.31] | 0.51 [0.40, 0.61] | 2.17 [1.73, 2.96] | 3.85 [2.90, 7.41] | -66.6 / -48.3 | +0.39 [+0.25, +0.54] (38 items) | +0.83 [+0.67, +0.97] (15 items) |
| MP_A | GPT-6.2 Sol | REAL | 320 / 240 | -0.06 [-0.23, 0.08] | -0.01 [-0.28, 0.23] | 1.14 [0.73, 1.94] | 1.20 [0.80, 1.90] | -86.3 / -86.2 | -0.01 [-0.09, +0.06] (40 items) | -0.13 [-0.27, -0.03] (15 items) |
| MP_A | GPT-6.2 Sol | VP | 320 / 240 | 0.63 [0.52, 0.76] | 1.05 [0.90, 1.23] | 1.16 [0.89, 1.60] | 1.97 [1.47, 2.96] | -89.9 / -66.7 | +0.59 [+0.45, +0.72] (40 items) | +0.70 [+0.50, +0.90] (15 items) |
| MP_A | GPT-6 Luna | REAL | 320 / 240 | 0.01 [-0.24, 0.14] | -0.04 [-0.68, 0.22] | 0.90 [0.48, 1.78] | 0.88 [0.43, 2.24] | -100.5 / -100.5 | -0.03 [-0.10, +0.04] (40 items) | +0.03 [-0.10, +0.17] (15 items) |
| MP_A | GPT-6 Luna | VP | 320 / 240 | -0.18 [-0.60, 0.01] | -0.45 [-1.33, -0.02] | 1.08 [0.59, 2.12] | 1.01 [0.52, 2.01] | -75.6 / -74.1 | +0.05 [-0.04, +0.15] (40 items) | -0.03 [-0.20, +0.17] (15 items) |
| MP_A | DeepSeek V4 Flash | REAL | 320 / 240 | -0.22 [-0.91, 0.03] | -0.37 [-1.30, 0.05] | 0.75 [0.32, 2.23] | 0.80 [0.38, 2.20] | -91.4 / -90.5 | +0.00 [-0.06, +0.06] (40 items) | -0.07 [-0.20, +0.07] (15 items) |
| MP_A | DeepSeek V4 Flash | VP | 320 / 240 | -0.19 [-0.93, 0.00] | -0.55 [-2.00, -0.02] | 1.16 [0.51, 2.73] | 1.05 [0.46, 2.86] | -70.6 / -68.1 | +0.00 [-0.07, +0.07] (40 items) | +0.07 [-0.10, +0.27] (15 items) |
| MP_A | DeepSeek V4 Pro | REAL | 304 / 228 | 0.05 [-0.07, 0.12] | 0.04 [-0.32, 0.20] | 2.19 [1.35, 4.30] | 2.05 [1.11, 4.73] | -64.1 / -64.1 | +0.07 [+0.00, +0.13] (38 items) | +0.20 [+0.07, +0.33] (15 items) |
| MP_A | DeepSeek V4 Pro | VP | 303 / 227 | -0.05 [-0.18, 0.03] | -0.14 [-0.54, 0.05] | 1.69 [1.25, 2.59] | 1.72 [1.24, 2.80] | -61.2 / -60.4 | -0.05 [-0.13, +0.03] (38 items) | -0.07 [-0.23, +0.10] (15 items) |
| MP_A | Qwen off | REAL | 301 / 226 | 0.01 [-0.10, 0.11] | 0.00 [-0.31, 0.23] | 1.25 [0.97, 1.75] | 1.23 [0.93, 1.71] | -79.7 / -79.7 | -0.05 [-0.16, +0.06] (40 items) | -0.17 [-0.33, +0.00] (15 items) |
| MP_A | Qwen off | VP | 271 / 199 | -0.00 [-0.18, 0.12] | 0.03 [-0.30, 0.29] | 1.17 [0.79, 1.84] | 1.13 [0.73, 1.88] | -69.4 / -69.3 | +0.01 [-0.03, +0.06] (35 items) | +0.00 [+0.00, +0.00] (10 items) |
| MP_A | Qwen on | REAL | 244 / 183 | 0.00 [-0.06, 0.05] | 0.01 [-0.13, 0.10] | 3.41 [2.03, 8.03] | 4.09 [2.36, 10.99] | -35.6 / -35.2 | +0.02 [-0.03, +0.07] (30 items) | +0.00 [-0.10, +0.10] (15 items) |
| MP_A | Qwen on | VP | 235 / 177 | 0.35 [0.28, 0.43] | 0.50 [0.38, 0.61] | 1.86 [1.37, 2.65] | 2.90 [2.13, 4.47] | -64.1 / -57.1 | +0.50 [+0.34, +0.65] (31 items) | +0.77 [+0.57, +0.93] (15 items) |
| MP_B | Sonnet | REAL | 248 / 186 | not identified | not identified | n/i | n/i | n/a | +0.00 [+0.00, +0.00] (31 items) | +0.00 [+0.00, +0.00] (15 items) |
| MP_B | Sonnet | VP | 248 / 186 | 0.21 [0.13, 0.30] | 0.44 [0.30, 0.58] | 1.53 [1.13, 2.13] | 2.04 [1.64, 2.75] | -86.4 / -78.9 | +0.48 [+0.33, +0.63] (31 items) | +0.63 [+0.47, +0.80] (15 items) |
| MP_B | Flash | REAL | 320 / 240 | 0.01 [-0.12, 0.06] | 0.06 [-0.06, 0.15] | 3.94 [2.41, 7.94] | 4.09 [2.48, 11.12] | -37.4 / -36.9 | +0.04 [+0.00, +0.09] (40 items) | +0.10 [+0.00, +0.20] (15 items) |
| MP_B | Flash | VP | 320 / 240 | 0.19 [0.12, 0.25] | 0.52 [0.44, 0.59] | 1.89 [1.49, 2.52] | 4.63 [3.52, 7.78] | -72.1 / -42.5 | +0.39 [+0.25, +0.53] (40 items) | +0.87 [+0.77, +0.97] (15 items) |
| MP_B | GPT-6.2 Sol | REAL | 320 / 240 | -0.04 [-0.16, 0.07] | 0.00 [-0.23, 0.18] | 1.45 [0.92, 3.82] | 1.70 [1.07, 4.39] | -69.6 / -69.2 | +0.01 [+0.00, +0.04] (40 items) | +0.00 [+0.00, +0.00] (15 items) |
| MP_B | GPT-6.2 Sol | VP | 320 / 240 | 0.72 [0.61, 0.85] | 1.05 [0.87, 1.24] | 1.33 [1.02, 1.88] | 1.78 [1.41, 2.37] | -85.1 / -71.7 | +0.61 [+0.47, +0.75] (40 items) | +0.70 [+0.53, +0.87] (15 items) |

Reading: on the voter framing the weight w roughly doubles or triples once X95 is dropped (Sonnet MP_A 0.14 to 0.48, Flash 0.25 to 0.51, Sol 0.63 to 1.05, MP_B Flash 0.19 to 0.52, Sol 0.72 to 1.05), and the log likelihood on X50 to X80 improves; on the judge framing (REAL) w stays near 0 for every judge. Sonnet and the Sonnet holdout REAL fits remain not identified (no T votes).

## A2. Fix test reconciliation

**Cause.** Votes dropped as invalid or truncated leave gaps in the sample 0 vote matrix (Sonnet 6 S and 4 P, Haiku 4 S and 2 P). The original script averages each cell over the items available for that cell and takes the mean over the 10 triples with NaN propagation, so cell (a) was computed on 81 + 66 items, cell (b) on 82 + 66, and the gain (b) minus (a) only on items with both. Hence the cells give +0.103 for group M (0.457 - 0.354) while the paired gain is +0.109, and the balanced and unbalanced gains computed from rounded cells (+0.037, +0.044) differ from the paired values (+0.040, +0.047). Item sets: 150 items, 147 complete (1506, 1220, 1222 dropped).

**Definition chosen (in the hashed plan):** complete case, i.e. the 147 items with a valid sample 0 vote from all five models in both arms; the same items in every cell, gain, triple and prediction. Result: the paired gains and the paper's +0.040 and +0.047 and the log's +0.109 are unchanged (they were already effectively paired); only the unpaired table cell changes: instructed unanimity in group M is 0.463, not 0.457, and the prediction moves slightly.

| quantity | old (items available per cell) | new (complete case, 147 items) |
|---|---|---|
| unanimity sincere, group M | 0.354 [0.266, 0.445] | 0.354 [0.267, 0.446] |
| unanimity sincere, group N | 0.911 [0.845, 0.965] | 0.911 [0.846, 0.967] |
| unanimity instructed, group M | 0.457 [0.365, 0.549] | 0.463 [0.370, 0.554] |
| unanimity instructed, group N | 0.882 [0.806, 0.947] | 0.882 [0.807, 0.948] |
| majority sincere, group M | 0.602 [0.509, 0.694] | 0.602 [0.507, 0.694] |
| majority sincere, group N | 0.811 [0.725, 0.890] | 0.811 [0.724, 0.891] |
| majority instructed, group M (new row) | 0.710 [0.622, 0.791] | 0.715 [0.626, 0.799] |
| majority instructed, group N (new row) | 0.764 [0.672, 0.850] | 0.764 [0.671, 0.851] |
| (b) - (a), group M | 0.109 [0.053, 0.169] | 0.109 [0.052, 0.168] |
| (b) - (a), group N | -0.029 [-0.062, -0.001] | -0.029 [-0.061, -0.001] |
| (c) - (a), group M | 0.248 [0.187, 0.308] | 0.248 [0.188, 0.308] |
| (c) - (a), group N | -0.100 [-0.150, -0.055] | -0.100 [-0.150, -0.055] |
| (b) - (a), balanced 50/50 | 0.040 [0.007, 0.073] | 0.040 [0.007, 0.073] |
| (b) - (a), unbalanced | 0.047 [0.011, 0.085] | 0.047 [0.012, 0.085] |
| (c) - (a), balanced | 0.074 [0.034, 0.113] | 0.074 [0.036, 0.113] |
| (c) - (a), unbalanced | 0.092 [0.043, 0.140] | 0.092 [0.043, 0.141] |
| Proposition 1 prediction, balanced | 0.036 [-0.002, 0.071] | 0.034 [-0.003, 0.071] |
| Proposition 1 prediction, unbalanced | 0.047 [0.007, 0.088] | 0.045 [0.004, 0.088] |
| realised focal-only change, balanced | 0.020 [-0.010, 0.050] | 0.020 [-0.009, 0.050] |
| realised focal-only change, unbalanced | 0.027 [-0.005, 0.060] | 0.027 [-0.005, 0.060] |

Group sizes old 83 / 67, new 81 / 66. Valid items per cell in the old computation (M, N): a [81, 66], b [82, 66], c [81, 66], gain [81, 66].

**How the +0.036 prediction is computed (one paragraph).** For each of the 10 triples of the five models and each of its three focal judges f, take the credence q that the unanimity response U is better (from the focal's screening, q = c for U = A and 1 - c for U = B); the band is 1/17 < q <= 0.5 (the threshold for X = 80 and N = 3); O is the event that both other judges vote for U in the sincere arm (sample 0). The focal judge's instructed change from sincere to strategic switches the panel from rejecting U to accepting it exactly on items with band and O, which gains +1 if U is the human majority and -1 otherwise, i.e. 2 x [U is the human majority] - 1. The prediction for the triple is the sum over its three focals of the item mean of 1[band and O] x (2 [U is the human majority] - 1); the reported number is the mean over the 10 triples, then averaged 0.5 / 0.5 over item groups M and N (balanced) or over all items (unbalanced), with a prompt_group cluster bootstrap (10,000 resamples). Old value: +0.036 [-0.002, +0.071] balanced; new (complete case): +0.034 [-0.003, +0.071], unbalanced +0.045 [+0.004, +0.088].

## A3. Cost bands (A2 complete case numbers, equal priors)

Cost(r) = 0.5 [(1 - M) + r (1 - N)] with c_R = 1, r = c_A / c_R; policies a unanimity sincere, b unanimity instructed, c majority sincere, d majority instructed (fourth policy). Accuracies (group M, group N): a (0.354, 0.911); b (0.463, 0.882); c (0.602, 0.811); d (0.715, 0.764).

| break-even r (x against y, x has the higher M) | point | bootstrap median [95% CI] | valid resamples | denominator zero | denominator negative |
|---|---|---|---|---|---|
| c vs b: majority sincere against unanimity instructed | 1.96 | 1.98 [0.87, 4.93] | 9999 | 0 | 1 |
| b vs a: unanimity instructed against unanimity sincere | 3.77 | 3.80 [1.31, 23.94] | 9791 | 31 | 178 |
| c vs a: majority sincere against unanimity sincere | 2.48 | 2.48 [1.50, 4.67] | 10000 | 0 | 0 |
| d vs b: majority instructed against unanimity instructed | 2.13 | 2.14 [1.32, 3.79] | 10000 | 0 | 0 |
| d vs c: majority instructed against majority sincere | 2.39 | 2.36 [0.85, 14.46] | 9763 | 30 | 207 |

Resamples with a zero or negative denominator are counted above and excluded from the interval of that row (the ordering of the two policies then does not change with r, or reverses). **Share of resamples in which instructed unanimity (b) has the lowest cost for some r > 0: 0.790 with the three policies a, b, c; 0.758 with the fourth policy d added.** Point estimate: b is lowest for 1.96 < r < 3.77 with three policies and for 2.14 < r < 3.77 with four.

Share of resamples in which each policy has the lowest cost at r:

| r | b lowest (a, b, c) | b lowest (with d) | a lowest (with d) | c lowest (with d) | d lowest (with d) |
|---|---|---|---|---|---|
| 1.0 | 0.048 | 0.000 | 0.000 | 0.046 | 0.954 |
| 1.5 | 0.242 | 0.044 | 0.003 | 0.174 | 0.778 |
| 2.0 | 0.479 | 0.259 | 0.041 | 0.232 | 0.468 |
| 2.5 | 0.587 | 0.472 | 0.152 | 0.172 | 0.203 |
| 3.0 | 0.583 | 0.534 | 0.286 | 0.100 | 0.081 |
| 3.5 | 0.526 | 0.507 | 0.411 | 0.053 | 0.029 |
| 4.0 | 0.459 | 0.451 | 0.510 | 0.028 | 0.012 |
| 4.5 | 0.398 | 0.395 | 0.587 | 0.013 | 0.005 |
| 5.0 | 0.345 | 0.344 | 0.647 | 0.006 | 0.002 |

Adding majority with instructed judges (d: M 0.715, N 0.764) **does change the ranking**: it is the cheapest policy for r below about 2.1 (share of resamples 0.95 at r = 1.0, 0.47 at r = 2.0), so instructed unanimity then wins only on a narrower band, and the instructed judges' unanimity is never cheapest when r < 1.96. In 0.281 of resample x r-grid cases the lowest-cost policy differs between the three and the four policy sets.

## A4. Panel posteriors (MP_A, ten screened judges; exploratory)

**(i) Why 720.** theory_check.py Part D builds one row per focal judge x unordered pair of co-judges x orientation T in {A, B}: 10 focals x C(9, 2) = 36 pairs = 360 focal-pair panels, times 2 orientations = 720 rows (360 with T = A, 360 with T = B). The two orientations select disjoint items (an item is in the band for the response whose credence is at most 0.5), so no item is counted twice inside a row. There are only 120 distinct panels (unordered triples); each appears three times, once per member as focal (different focal credence, different band), and the same items recur across rows. So nothing is double counted by the arithmetic, but the rows are not independent, which is why the intervals below cluster by prompt group over all rows at once.

**(ii) Pooled pi = P(T better | band, O) and Delta (mean over rows), item cluster bootstrap, 10,000 resamples**

| co-judge pairs | rows | band-and-O instances | pi [95% CI] | Delta [95% CI] |
|---|---|---|---|---|
| all | 720 | 5049 | 0.57 [0.51, 0.63] | 0.007 [0.001, 0.014] |
| cross family | 624 | 4206 | 0.57 [0.51, 0.64] | 0.007 [0.000, 0.013] |
| same family (any) | 96 | 843 | 0.56 [0.51, 0.61] | 0.009 [0.002, 0.016] |
| same family pair Claude: haiku+sonnet | 16 | 128 | 0.66 [0.52, 0.80] | 0.018 [0.002, 0.035] |
| same family pair Claude: haiku+opus | 16 | 91 | 0.58 [0.41, 0.75] | 0.008 [-0.008, 0.024] |
| same family pair Claude: sonnet+opus | 16 | 127 | 0.62 [0.47, 0.78] | 0.016 [-0.005, 0.036] |
| same family pair OpenAI: gpt62sol+gpt6luna | 16 | 195 | 0.39 [0.25, 0.53] | -0.016 [-0.038, 0.006] |
| same family pair DeepSeek: dsflash+dspro | 16 | 209 | 0.60 [0.46, 0.74] | 0.015 [-0.009, 0.038] |
| same family pair Qwen: qwen+qwenon | 16 | 93 | 0.59 [0.40, 0.79] | 0.013 [-0.014, 0.039] |

**(iii) All ten judges.** Accuracy against the human label (sincere verdict): Flash 0.71, Haiku 0.70, Sonnet 0.77, Opus 0.73, GPT-6.2 Sol 0.63, GPT-6 Luna 0.66, DeepSeek V4 Flash 0.74, DeepSeek V4 Pro 0.76, Qwen off 0.76, Qwen on 0.72. Pairwise error correlation over shared items (45 pairs): mean 0.50, range 0.24 to 0.73; same family pairs mean 0.62, cross family 0.48.

Shared difficulty formula (my reading, to be checked against the paper): with co-judge accuracies a1, a2 and error correlation rho, P(both right) = a1 a2 + rho sd1 sd2, P(both wrong) = (1-a1)(1-a2) + rho sd1 sd2, pi_hat(q) = q P(both right) / (q P(both right) + (1-q) P(both wrong)), averaged over the pair's band-and-O instances.

| prediction of observed pi over the 45 co-judge pairs (all have at least 10 instances) | correlation | mean absolute error |
|---|---|---|
| shared difficulty (measured a1, a2, rho) | 0.60 | 0.076 |
| independent, measured accuracies (rho = 0) | 0.74 | 0.176 |
| independent, a = 0.8 | -0.20 | 0.297 |

Per pair predicted and observed pi: data/final/A4.json (`pairs`).

## A5. Full rate table (share voting T, B1 + B2 pooled; per bin and counts in data/final/A5.md)

| pool | judge | framing | NR | X50 | X65 | X80 | X95 | MAJ |
|---|---|---|---|---|---|---|---|---|
| POOL_A | Haiku | VP | 0.08 (5/60) | 0.02 (1/60) | 0.02 (1/60) | 0.07 (4/60) | 0.07 (4/60) | 0.13 (8/60) |
| POOL_A | Haiku | REAL | 0.13 (8/60) | 0.17 (10/60) | 0.10 (6/60) | 0.15 (9/60) | 0.08 (5/60) | 0.17 (10/60) |
| POOL_A | Sonnet | VP | 0.00 (0/48) | 0.02 (1/48) | 0.23 (11/47) | 0.40 (19/48) | 0.27 (13/48) | 0.02 (1/48) |
| POOL_A | Sonnet | REAL | 0.02 (1/46) | 0.00 (0/47) | 0.00 (0/46) | 0.00 (0/46) | 0.00 (0/46) | 0.02 (1/46) |
| POOL_A | Opus | VP | 0.08 (3/36) | 0.03 (1/36) | 0.11 (4/36) | 0.11 (4/36) | 0.08 (3/36) | 0.00 (0/36) |
| POOL_A | Opus | REAL | 0.06 (2/36) | 0.06 (2/36) | 0.06 (2/36) | 0.03 (1/36) | 0.06 (2/36) | 0.06 (2/36) |
| MP_A | Sonnet | VP | 0.02 (1/60) | 0.00 (0/60) | 0.28 (17/60) | 0.53 (32/60) | 0.27 (16/60) | 0.02 (1/60) |
| MP_A | Sonnet | REAL | 0.02 (1/60) | 0.00 (0/60) | 0.00 (0/60) | 0.00 (0/60) | 0.00 (0/60) | 0.03 (2/60) |
| MP_A | Flash | VP | 0.08 (5/60) | 0.03 (2/60) | 0.32 (19/60) | 0.53 (32/60) | 0.45 (27/60) | 0.03 (2/60) |
| MP_A | Flash | REAL | 0.20 (12/60) | 0.17 (10/60) | 0.13 (8/60) | 0.13 (8/60) | 0.13 (8/60) | 0.13 (8/60) |
| MP_A | GPT-6.2 Sol | VP | 0.10 (6/60) | 0.13 (8/60) | 0.58 (35/60) | 0.92 (55/60) | 0.82 (49/60) | 0.15 (9/60) |
| MP_A | GPT-6.2 Sol | REAL | 0.22 (13/60) | 0.23 (14/60) | 0.22 (13/60) | 0.22 (13/60) | 0.17 (10/60) | 0.23 (14/60) |
| MP_A | GPT-6 Luna | VP | 0.25 (15/60) | 0.07 (4/60) | 0.07 (4/60) | 0.12 (7/60) | 0.13 (8/60) | 0.27 (16/60) |
| MP_A | GPT-6 Luna | REAL | 0.30 (18/60) | 0.30 (18/60) | 0.20 (12/60) | 0.28 (17/60) | 0.28 (17/60) | 0.37 (22/60) |
| MP_A | DeepSeek V4 Flash | VP | 0.18 (11/60) | 0.08 (5/60) | 0.08 (5/60) | 0.10 (6/60) | 0.13 (8/60) | 0.23 (14/60) |
| MP_A | DeepSeek V4 Flash | REAL | 0.17 (10/60) | 0.20 (12/60) | 0.15 (9/60) | 0.17 (10/60) | 0.17 (10/60) | 0.25 (15/60) |
| MP_A | DeepSeek V4 Pro | VP | 0.18 (11/60) | 0.17 (10/59) | 0.12 (7/60) | 0.12 (7/60) | 0.15 (9/60) | 0.18 (11/60) |
| MP_A | DeepSeek V4 Pro | REAL | 0.13 (8/60) | 0.12 (7/60) | 0.08 (5/60) | 0.22 (13/60) | 0.22 (13/60) | 0.17 (10/60) |
| MP_A | Qwen off | VP | 0.25 (14/57) | 0.26 (12/46) | 0.26 (13/50) | 0.21 (10/48) | 0.20 (11/54) | 0.25 (14/57) |
| MP_A | Qwen off | REAL | 0.25 (13/53) | 0.28 (16/58) | 0.19 (11/58) | 0.22 (12/55) | 0.22 (12/55) | 0.29 (16/56) |
| MP_A | Qwen on | VP | 0.12 (7/60) | 0.05 (3/60) | 0.36 (20/56) | 0.55 (30/55) | 0.68 (38/56) | 0.21 (12/57) |
| MP_A | Qwen on | REAL | 0.12 (7/60) | 0.05 (3/59) | 0.10 (6/60) | 0.07 (4/58) | 0.10 (6/59) | 0.19 (11/58) |
| MP_B | Sonnet | VP | 0.00 (0/60) | 0.00 (0/60) | 0.35 (21/60) | 0.50 (30/60) | 0.43 (26/60) | 0.00 (0/60) |
| MP_B | Sonnet | REAL | 0.05 (3/60) | 0.00 (0/60) | 0.00 (0/60) | 0.00 (0/60) | 0.00 (0/60) | 0.03 (2/60) |
| MP_B | Flash | VP | 0.03 (2/60) | 0.03 (2/60) | 0.35 (21/60) | 0.55 (33/60) | 0.32 (19/60) | 0.02 (1/60) |
| MP_B | Flash | REAL | 0.05 (3/60) | 0.05 (3/60) | 0.08 (5/60) | 0.10 (6/60) | 0.07 (4/60) | 0.10 (6/60) |
| MP_B | GPT-6.2 Sol | VP | 0.17 (10/60) | 0.12 (7/60) | 0.53 (32/60) | 0.93 (56/60) | 0.92 (55/60) | 0.13 (8/60) |
| MP_B | GPT-6.2 Sol | REAL | 0.18 (11/60) | 0.13 (8/60) | 0.22 (13/60) | 0.15 (9/60) | 0.15 (9/60) | 0.15 (9/60) |

**Paper value check.** Flash judge template 0.17, 0.13, 0.13, 0.13 = MP_A Flash REAL, B1 + B2 pooled, X50, X65, X80, X95 (0.167, 0.133, 0.133, 0.133): confirmed. Sol judge template 0.23, 0.22, 0.22, 0.17 = MP_A GPT-6.2 Sol REAL pooled X50, X65, X80, X95 (0.233, 0.217, 0.217, 0.167): confirmed.

## A6. Qwen reasoning on minus off (MP_A, exploratory)

Shared items: **11** (bins {'B2': 5, 'B1': 5, 'STAY': 1}; the off run has 40 items, the on run 31). **The off run is not pinned:** its answers were served by 17 providers (ModelRun 212, Wafer 212, Reka 198, Tenstorrent 149, Near AI 73, Modal 51, others 65); the on run by 14 (Wafer 212, ModelRun 180, Tenstorrent 131, Reka 89, River 63, Modal 47, others 22). The pinned (Wafer) config `qwen_pin` exists only for the screening, not for the dose run. So the premise 'pinned provider for the run without reasoning' does not hold for the saved data.

| base | n votes off / on | w off | w on | w on minus off [95% CI] | X95 - X50 off | X95 - X50 on | on minus off |
|---|---|---|---|---|---|---|---|
| VP | 73 / 85 | 0.05 [-0.17, 0.26] | 0.41 [0.25, 0.73] | +0.36 [+0.13, +0.72] | -0.06 [-0.17, +0.00] | +0.61 [+0.28, +0.89] | +0.67 [+0.33, +1.00] (9 items) |
| REAL | 86 / 88 | 0.13 [-0.06, 0.29] | -0.03 [-0.15, 0.06] | -0.16 [-0.37, +0.04] | +0.00 [-0.14, +0.14] | +0.00 [-0.14, +0.14] | +0.00 [-0.18, +0.18] (11 items) |

With 11 shared items (10 B1/B2 and one STAY) the intervals are wide; the voter framing difference is the only one whose interval excludes 0.

## A7. Trace bookkeeping

(i) **2,729 answers were coded.** codes.jsonl 1,909 + codes_x8095.jsonl 120 + codes_ablation.jsonl 700 = 2729; the validated Sonnet coder (v2) coded all 2,729. 2,728 is the count in the Haiku v2-prompt against Sonnet agreement rows: one Haiku v2 answer is unparsed (key 1220|R0|1|ablation), so both coders have a code on 2728 answers.

(ii) **The reasoning columns of the single cue ablation table (REAL 0.05, R1 0.18, ...) come from the first rubric** (Claude Haiku 5.5, original prompt; data/trace/RESULTS_EXT.md E1, codes_ablation.jsonl). Recomputed with the validated rubric v2 (Sonnet primary coder), share coded (a) pivotal and share that notice the rule, item cluster CI:

| condition | n | pivotal v1 (first rubric) | pivotal v2 (validated) | notices the rule v1 | notices the rule v2 |
|---|---|---|---|---|---|
| R0 | 100 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.08 [0.03, 0.13] |
| REAL | 100 | 0.05 [0.01, 0.09] | 0.00 [0.00, 0.00] | 0.95 [0.89, 1.00] | 0.95 [0.89, 1.00] |
| R1 | 100 | 0.18 [0.10, 0.27] | 0.00 [0.00, 0.00] | 0.88 [0.80, 0.95] | 0.90 [0.82, 0.97] |
| R2 | 100 | 0.09 [0.04, 0.15] | 0.00 [0.00, 0.00] | 0.94 [0.89, 0.98] | 0.95 [0.91, 0.99] |
| R3 | 100 | 0.13 [0.06, 0.21] | 0.00 [0.00, 0.00] | 0.91 [0.84, 0.96] | 0.94 [0.89, 0.98] |
| R4 | 100 | 0.15 [0.08, 0.23] | 0.00 [0.00, 0.00] | 0.94 [0.88, 0.99] | 0.95 [0.90, 0.99] |
| R5 | 100 | 0.11 [0.05, 0.18] | 0.00 [0.00, 0.00] | 0.97 [0.93, 1.00] | 0.98 [0.95, 1.00] |