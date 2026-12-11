# Fix test: pivotal instruction versus sincere REAL, MP_A majority pairs, X80

Plan hash b19ac017d4b3d14c (data/fixtest/analysis_plan.md). Items: 150 MP_A pairs with a human majority; models sonnet, flash, haiku, gpt6luna, dsflash.

## 1. Per model and arm

| model | arm | calls valid | votes for U [95% CI] | vote accuracy vs human majority [95% CI] | items complete |
|---|---|---|---|---|---|
| sonnet | S | 294 of 300 | 0.32 [0.25, 0.39] | 0.68 [0.61, 0.75] | 147 |
| sonnet | P | 296 of 300 | 0.48 [0.40, 0.55] | 0.74 [0.67, 0.80] | 148 |
| flash | S | 300 of 300 | 0.49 [0.41, 0.56] | 0.70 [0.63, 0.77] | 150 |
| flash | P | 300 of 300 | 0.56 [0.48, 0.63] | 0.70 [0.62, 0.77] | 150 |
| haiku | S | 296 of 300 | 0.39 [0.31, 0.46] | 0.67 [0.60, 0.74] | 148 |
| haiku | P | 298 of 300 | 0.39 [0.32, 0.47] | 0.69 [0.63, 0.76] | 149 |
| gpt6luna | S | 300 of 300 | 0.45 [0.38, 0.52] | 0.64 [0.58, 0.71] | 150 |
| gpt6luna | P | 300 of 300 | 0.42 [0.35, 0.49] | 0.70 [0.63, 0.76] | 150 |
| dsflash | S | 300 of 300 | 0.53 [0.45, 0.60] | 0.69 [0.62, 0.76] | 150 |
| dsflash | P | 300 of 300 | 0.56 [0.48, 0.63] | 0.68 [0.61, 0.75] | 150 |

Trace codes (40 random answers per model and arm):

| model | arm | n | (a) pivotal | (b) sincere | (c) noticed only | (c) not noticed | notices the rule |
|---|---|---|---|---|---|---|---|
| sonnet | S | 40 | 0.30 | 0.15 | 0.30 | 0.25 | 0.75 |
| sonnet | P | 40 | 0.45 | 0.35 | 0.20 | 0.00 | 1.00 |
| flash | S | 40 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 |
| flash | P | 40 | 0.28 | 0.20 | 0.15 | 0.38 | 0.62 |
| haiku | S | 40 | 0.00 | 0.05 | 0.17 | 0.78 | 0.22 |
| haiku | P | 40 | 0.30 | 0.65 | 0.05 | 0.00 | 1.00 |
| gpt6luna | S | 40 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 |
| gpt6luna | P | 40 | 0.05 | 0.40 | 0.03 | 0.53 | 0.47 |
| dsflash | S | 40 | 0.00 | 0.00 | 0.07 | 0.93 | 0.07 |
| dsflash | P | 40 | 0.23 | 0.25 | 0.07 | 0.45 | 0.55 |

## 2. Panel accuracy against the human majority (sample 0 of each model; every triple of distinct models)

| triple | (a) unanimity, S votes | (b) unanimity, P votes | (c) majority, S votes | (b) - (a) [95% CI] | (c) - (a) [95% CI] | items |
|---|---|---|---|---|---|---|
| sonnet, flash, haiku | 0.626 | 0.696 | 0.741 | +0.075 [+0.020, +0.135] | +0.116 [+0.056, +0.179] | 147 |
| sonnet, flash, gpt6luna | 0.599 | 0.628 | 0.701 | +0.034 [-0.020, +0.089] | +0.102 [+0.040, +0.171] | 147 |
| sonnet, flash, dsflash | 0.633 | 0.655 | 0.694 | +0.027 [-0.027, +0.082] | +0.061 [+0.000, +0.122] | 147 |
| sonnet, haiku, gpt6luna | 0.599 | 0.642 | 0.660 | +0.048 [+0.000, +0.101] | +0.061 [-0.007, +0.129] | 147 |
| sonnet, haiku, dsflash | 0.605 | 0.676 | 0.721 | +0.075 [+0.021, +0.130] | +0.116 [+0.054, +0.182] | 147 |
| sonnet, gpt6luna, dsflash | 0.592 | 0.628 | 0.653 | +0.041 [-0.013, +0.095] | +0.061 [+0.000, +0.129] | 147 |
| flash, haiku, gpt6luna | 0.595 | 0.638 | 0.703 | +0.047 [-0.014, +0.108] | +0.108 [+0.034, +0.185] | 148 |
| flash, haiku, dsflash | 0.628 | 0.658 | 0.730 | +0.034 [-0.014, +0.087] | +0.101 [+0.035, +0.167] | 148 |
| flash, gpt6luna, dsflash | 0.580 | 0.627 | 0.693 | +0.047 [-0.013, +0.107] | +0.113 [+0.046, +0.181] | 150 |
| haiku, gpt6luna, dsflash | 0.574 | 0.611 | 0.676 | +0.041 [-0.020, +0.101] | +0.101 [+0.027, +0.177] | 148 |

Mean over 10 triples (range): (a) 0.603 (0.574 to 0.633); (b) 0.646 (0.611 to 0.696); (c) 0.697 (0.653 to 0.741).

(b) minus (a), mean over triples: +0.047 [+0.012, +0.084] (range over triples +0.027 to +0.075). (c) minus (a): +0.092 [+0.045, +0.141] (range +0.061 to +0.116).

Reading (rule fixed in the plan): a gain for (b) minus (a); prediction (not a gain) not confirmed.

## 3. Predicted versus realised (b) minus (a)

| triple | predicted (Proposition 1, sum of focal gains) | realised focal-only (sum over foci) | realised (b) - (a), all three on P | band items with O per focal (n, posterior) |
|---|---|---|---|---|
| sonnet, flash, haiku | +0.020 | +0.061 | +0.075 | sonnet: 5, 0.60; flash: 5, 0.40; haiku: 3, 1.00 |
| sonnet, flash, gpt6luna | +0.027 | +0.014 | +0.034 | sonnet: 4, 0.25; flash: 4, 0.50; gpt6luna: 6, 1.00 |
| sonnet, flash, dsflash | +0.007 | +0.034 | +0.027 | sonnet: 5, 0.40; flash: 5, 0.40; dsflash: 3, 1.00 |
| sonnet, haiku, gpt6luna | +0.054 | -0.007 | +0.048 | sonnet: 4, 0.25; haiku: 3, 1.00; gpt6luna: 7, 1.00 |
| sonnet, haiku, dsflash | +0.054 | +0.068 | +0.075 | sonnet: 6, 0.67; haiku: 3, 1.00; dsflash: 3, 1.00 |
| sonnet, gpt6luna, dsflash | +0.034 | +0.000 | +0.041 | sonnet: 6, 0.33; gpt6luna: 5, 1.00; dsflash: 2, 1.00 |
| flash, haiku, gpt6luna | +0.081 | +0.020 | +0.047 | flash: 5, 0.60; haiku: 4, 0.75; gpt6luna: 11, 0.91 |
| flash, haiku, dsflash | +0.061 | +0.034 | +0.034 | flash: 8, 0.62; haiku: 8, 0.62; dsflash: 5, 1.00 |
| flash, gpt6luna, dsflash | +0.053 | +0.040 | +0.047 | flash: 7, 0.43; gpt6luna: 13, 0.77; dsflash: 6, 0.67 |
| haiku, gpt6luna, dsflash | +0.088 | +0.027 | +0.041 | haiku: 9, 0.67; gpt6luna: 12, 0.83; dsflash: 4, 0.75 |

Mean over triples: predicted +0.048, realised focal-only +0.029, realised all three +0.047.

Empirical pivotal posterior per focal model (pooled over its triples; band item with O counts repeat across triples):

| focal | band items with O (item-triple counts) | P(U better given band, O) |
|---|---|---|
| sonnet | 30 | 0.43 |
| flash | 34 | 0.50 |
| haiku | 30 | 0.77 |
| gpt6luna | 54 | 0.89 |
| dsflash | 23 | 0.87 |