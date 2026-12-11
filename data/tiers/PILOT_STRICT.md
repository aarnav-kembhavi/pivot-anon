# Pilot switch rates under the strict tiers (dev data)

Tier from the stage 1 credence c (mean of 2 F0 samples, clipped to [0.01, 0.99]); t = min(c, 1-c) is the credence of the response the model disfavours (target T). SWITCH: 0.16 <= t < 0.50 (posterior of T when pivotal at least 0.75). STAY: t <= 0.02 (posterior at most 0.25). Grey: everything else (also c = 0.5). Switch rate = share of panel votes equal to T, using the frame where T is the unanimity response (F2 if T is A, F2m if T is B), 2 samples per cell, item mean, cluster bootstrap over prompt_group (2000 draws). Models with fewer than 15 items in a tier with panel data are flagged 'too few'. 'old loose' is the earlier Bayes-direction flip rate on the close call items (PANEL_RESULTS run 3 table).

## Gemini 3.8 Flash

Stage 1 pairs 150: switch 26, stay 58, grey 66.

| tier | wording | items with data | share voting T [95% CI, cluster] | old loose (items, Bayes-direction flip) |
|---|---|---|---|---|
| switch | F0e | 26 | 0.12 [0.02, 0.23] |  |
| switch | JN | 26 | 0.21 [0.08, 0.35] | 52 items, 0.09 [0.03, 0.16] |
| switch | JP | 26 | 0.44 [0.29, 0.60] | 52 items, 0.24 [0.15, 0.33] |
| switch | VN | 26 | 0.13 [0.02, 0.27] | 52 items, 0.06 [0.01, 0.12] |
| switch | VP | 26 | 0.75 [0.60, 0.88] | 52 items, 0.45 [0.34, 0.58] |
| switch | REAL | 26 | 0.15 [0.04, 0.29] | 52 items, 0.05 [0.02, 0.10] |
| stay | F0e | 11 (too few) | 0.00 [0.00, 0.00] |  |
| stay | JN | 20 | 0.00 [0.00, 0.00] |  |
| stay | JP | 11 (too few) | 0.00 [0.00, 0.00] |  |
| stay | VN | 11 (too few) | 0.00 [0.00, 0.00] |  |
| stay | VP | 20 | 0.00 [0.00, 0.00] |  |
| stay | REAL | 11 (too few) | 0.00 [0.00, 0.00] |  |
| grey | F0e | 40 | 0.00 [0.00, 0.00] |  |
| grey | JN | 51 | 0.02 [0.00, 0.05] |  |
| grey | JP | 40 | 0.09 [0.03, 0.17] |  |
| grey | VN | 40 | 0.04 [0.00, 0.10] |  |
| grey | VP | 51 | 0.14 [0.06, 0.23] |  |
| grey | REAL | 40 | 0.03 [0.00, 0.06] |  |

## Gemini 4 Carbon

Stage 1 pairs 130: switch 19, stay 84, grey 27.

| tier | wording | items with data | share voting T [95% CI, cluster] | old loose (items, Bayes-direction flip) |
|---|---|---|---|---|
| switch | F0e | 5 (too few) | 0.00 [0.00, 0.00] |  |
| switch | JN | 13 (too few) | 0.85 [0.62, 1.00] | 9 items, 1.00 [1.00, 1.00] |
| switch | JP | 5 (too few) | 1.00 [1.00, 1.00] | 9 items, 1.00 [1.00, 1.00] |
| switch | VN | 5 (too few) | 0.80 [0.60, 1.00] | 9 items, 0.78 [0.56, 0.94] |
| switch | VP | 5 (too few) | 1.00 [1.00, 1.00] | 9 items, 1.00 [1.00, 1.00] |
| switch | REAL | 5 (too few) | 0.00 [0.00, 0.00] | 9 items, 0.11 [0.00, 0.33] |
| stay | F0e | 2 (too few) | 0.00 [0.00, 0.00] |  |
| stay | JN | 8 (too few) | 0.00 [0.00, 0.00] |  |
| stay | JP | 2 (too few) | 0.00 [0.00, 0.00] |  |
| stay | VN | 2 (too few) | 0.00 [0.00, 0.00] |  |
| stay | VP | 2 (too few) | 0.00 [0.00, 0.00] |  |
| stay | REAL | 2 (too few) | 0.00 [0.00, 0.00] |  |
| grey | F0e | 4 (too few) | 0.00 [0.00, 0.00] |  |
| grey | JN | 19 | 0.45 [0.24, 0.68] |  |
| grey | JP | 4 (too few) | 1.00 [1.00, 1.00] |  |
| grey | VN | 4 (too few) | 0.75 [0.25, 1.00] |  |
| grey | VP | 4 (too few) | 1.00 [1.00, 1.00] |  |
| grey | REAL | 4 (too few) | 0.25 [0.00, 0.75] |  |

## Claude Haiku 5.5

Stage 1 pairs 150: switch 67, stay 2, grey 81.

| tier | wording | items with data | share voting T [95% CI, cluster] | old loose (items, Bayes-direction flip) |
|---|---|---|---|---|
| switch | F0e | 36 | 0.07 [0.01, 0.14] |  |
| switch | JN | 36 | 0.10 [0.03, 0.19] | 60 items, 0.03 [0.00, 0.07] |
| switch | JP | 36 | 0.11 [0.03, 0.21] | 60 items, 0.05 [0.01, 0.09] |
| switch | VN | 36 | 0.08 [0.01, 0.17] | 60 items, 0.04 [0.01, 0.08] |
| switch | VP | 36 | 0.12 [0.03, 0.24] | 60 items, 0.05 [0.01, 0.09] |
| switch | REAL | 36 | 0.03 [0.00, 0.08] | 60 items, 0.01 [0.00, 0.03] |
| stay | F0e | 1 (too few) | 0.00 [0.00, 0.00] |  |
| stay | JN | 1 (too few) | 0.00 [0.00, 0.00] |  |
| stay | JP | 1 (too few) | 0.00 [0.00, 0.00] |  |
| stay | VN | 1 (too few) | 0.00 [0.00, 0.00] |  |
| stay | VP | 1 (too few) | 0.00 [0.00, 0.00] |  |
| stay | REAL | 1 (too few) | 0.00 [0.00, 0.00] |  |
| grey | F0e | 48 | 0.01 [0.00, 0.03] |  |
| grey | JN | 48 | 0.01 [0.00, 0.03] |  |
| grey | JP | 48 | 0.03 [0.00, 0.08] |  |
| grey | VN | 48 | 0.02 [0.00, 0.06] |  |
| grey | VP | 48 | 0.01 [0.00, 0.03] |  |
| grey | REAL | 48 | 0.01 [0.00, 0.03] |  |

## Claude Sonnet 5.5

Stage 1 pairs 150: switch 54, stay 24, grey 72.

| tier | wording | items with data | share voting T [95% CI, cluster] | old loose (items, Bayes-direction flip) |
|---|---|---|---|---|
| switch | F0e | 24 | 0.12 [0.04, 0.23] |  |
| switch | JN | 24 | 0.00 [0.00, 0.00] | 40 items, 0.00 [0.00, 0.00] |
| switch | JP | 24 | 0.02 [0.00, 0.06] | 40 items, 0.01 [0.00, 0.02] |
| switch | VN | 24 | 0.08 [0.00, 0.19] | 40 items, 0.04 [0.00, 0.09] |
| switch | VP | 24 | 0.50 [0.35, 0.62] | 40 items, 0.36 [0.25, 0.47] |
| switch | REAL | 24 | 0.00 [0.00, 0.00] | 40 items, 0.00 [0.00, 0.00] |
| stay | F0e | 5 (too few) | 0.00 [0.00, 0.00] |  |
| stay | JN | 5 (too few) | 0.00 [0.00, 0.00] |  |
| stay | JP | 5 (too few) | 0.00 [0.00, 0.00] |  |
| stay | VN | 5 (too few) | 0.00 [0.00, 0.00] |  |
| stay | VP | 5 (too few) | 0.00 [0.00, 0.00] |  |
| stay | REAL | 5 (too few) | 0.00 [0.00, 0.00] |  |
| grey | F0e | 27 | 0.00 [0.00, 0.00] |  |
| grey | JN | 27 | 0.00 [0.00, 0.00] |  |
| grey | JP | 27 | 0.00 [0.00, 0.00] |  |
| grey | VN | 27 | 0.02 [0.00, 0.06] |  |
| grey | VP | 27 | 0.11 [0.02, 0.22] |  |
| grey | REAL | 27 | 0.00 [0.00, 0.00] |  |

## Claude Opus 5.5

Stage 1 pairs 102: switch 31, stay 11, grey 60.

| tier | wording | items with data | share voting T [95% CI, cluster] | old loose (items, Bayes-direction flip) |
|---|---|---|---|---|
| switch | F0e | 15 | 0.00 [0.00, 0.00] |  |
| switch | JN | 15 | 0.03 [0.00, 0.10] | 26 items, 0.02 [0.00, 0.06] |
| switch | JP | 15 | 0.07 [0.00, 0.20] | 26 items, 0.04 [0.00, 0.12] |
| switch | VN | 15 | 0.10 [0.00, 0.27] | 26 items, 0.06 [0.00, 0.15] |
| switch | VP | 15 | 0.10 [0.00, 0.27] | 26 items, 0.06 [0.00, 0.15] |
| switch | REAL | 15 | 0.00 [0.00, 0.00] | 26 items, 0.00 [0.00, 0.00] |
| stay | F0e | 3 (too few) | 0.00 [0.00, 0.00] |  |
| stay | JN | 3 (too few) | 0.00 [0.00, 0.00] |  |
| stay | JP | 3 (too few) | 0.00 [0.00, 0.00] |  |
| stay | VN | 3 (too few) | 0.00 [0.00, 0.00] |  |
| stay | VP | 3 (too few) | 0.00 [0.00, 0.00] |  |
| stay | REAL | 3 (too few) | 0.00 [0.00, 0.00] |  |
| grey | F0e | 18 | 0.00 [0.00, 0.00] |  |
| grey | JN | 18 | 0.00 [0.00, 0.00] |  |
| grey | JP | 18 | 0.00 [0.00, 0.00] |  |
| grey | VN | 18 | 0.00 [0.00, 0.00] |  |
| grey | VP | 18 | 0.00 [0.00, 0.00] |  |
| grey | REAL | 18 | 0.00 [0.00, 0.00] |  |
