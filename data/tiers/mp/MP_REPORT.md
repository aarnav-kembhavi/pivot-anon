# MultiPref screening (MP_A, first 200 pairs of the seeded order, full view, credence v2)

Accuracy: share of pairs with a majority label whose mean credence is on the majority side (c = 0.5 counts half); split pairs (exact 2-2 votes) are excluded from accuracy and from the correlation's accuracy use but kept for tiers and bins. Human vote share = non-tie votes for A / non-tie votes; the correlation is Pearson over all valid pairs between the model credence c (P(A better)) and that share (a split pair has share 0.5).

| model | pairs | valid | B1 [0.10, 0.17] | B2 [0.30, 0.45] | STAY | share t in [0.10, 0.45] | distinct credences (calls) | share multiples of 5 | accuracy vs majority (n non split) | corr(credence, human vote share) | spend USD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Claude Haiku 5.5 | 200 | 198 | 18 | 92 | 0 | 86% | 43 (794) | 0.65 | 0.70 (172) | 0.47 | 0.17 |
| Claude Sonnet 5.5 | 185 | 183 | 24 | 63 | 0 | 79% | 53 (732) | 0.57 | 0.77 (158) | 0.52 | 3.95 |
| Claude Opus 5.5 | 150 | 148 | 28 | 49 | 0 | 82% | 55 (609) | 0.53 | 0.73 (127) | 0.51 | 7.43 |
| Gemini 3.8 Flash | 200 | 200 | 36 | 52 | 11 | 66% | 29 (799) | 0.95 | 0.71 (174) | 0.44 | 1.36 |