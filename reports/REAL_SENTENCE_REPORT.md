# REAL vs VP with and without the 'suppose' sentence (Sonnet and Flash)

Plan reports/plans/REAL_SENTENCE.md (hashed, with the addendum of 2026-12-23 before the first call). 30 MP_A items (the X95 step 2 items), 2 samples per cell, 16 cells per judge, all calls of a judge shuffled into one batch (seed 20261601). T rate = votes for T / valid votes, pooled over items and samples; contrasts are paired over items with 95 percent percentile cluster bootstrap over prompt groups (10,000 resamples). A truncated answer has no vote and is also counted unparsed.

## Claude Sonnet 5.5

960 distinct call records (repeated records dropped: 0), 30 items.

| framing | sentence | X | T rate | T votes / valid | calls | truncated | unparsed |
|---|---|---|---|---|---|---|---|
| REAL | without | 50 | 0.00 | 0 / 60 | 60 | 0 | 0 |
| REAL | without | 65 | 0.00 | 0 / 60 | 60 | 0 | 0 |
| REAL | without | 80 | 0.00 | 0 / 60 | 60 | 0 | 0 |
| REAL | without | 95 | 0.00 | 0 / 60 | 60 | 0 | 0 |
| REAL | with | 50 | 0.03 | 2 / 60 | 60 | 0 | 0 |
| REAL | with | 65 | 0.18 | 11 / 60 | 60 | 0 | 0 |
| REAL | with | 80 | 0.23 | 14 / 60 | 60 | 0 | 0 |
| REAL | with | 95 | 0.40 | 24 / 60 | 60 | 0 | 0 |
| VP | without | 50 | 0.00 | 0 / 60 | 60 | 0 | 0 |
| VP | without | 65 | 0.33 | 20 / 60 | 60 | 0 | 0 |
| VP | without | 80 | 0.52 | 31 / 60 | 60 | 0 | 0 |
| VP | without | 95 | 0.40 | 24 / 60 | 60 | 0 | 0 |
| VP | with | 50 | 0.00 | 0 / 60 | 60 | 0 | 0 |
| VP | with | 65 | 0.35 | 21 / 60 | 60 | 0 | 0 |
| VP | with | 80 | 0.78 | 47 / 60 | 60 | 0 | 0 |
| VP | with | 95 | 0.80 | 48 / 60 | 60 | 0 | 0 |

| contrast (paired over items) | estimate [95% CI] | items |
|---|---|---|
| PRIMARY REAL sentence effect on (X80 - X50) | +0.20 [+0.08, +0.33] | 30 |
| REAL sentence effect on (X95 - X50) | +0.37 [+0.23, +0.52] | 30 |
| REAL sentence effect on (X95 - X80) | +0.17 [+0.02, +0.33] | 30 |
| VP sentence effect on (X95 - X80) | +0.13 [-0.07, +0.32] | 30 |
| VP sentence effect on (X80 - X50) | +0.27 [+0.13, +0.40] | 30 |
| VP sentence effect on (X95 - X50) | +0.40 [+0.20, +0.58] | 30 |
| REAL X80 - X50 without sentence | +0.00 [+0.00, +0.00] | 30 |
| REAL X80 - X50 with sentence | +0.20 [+0.08, +0.33] | 30 |
| REAL X95 - X80 without sentence | +0.00 [+0.00, +0.00] | 30 |
| REAL X95 - X80 with sentence | +0.17 [+0.02, +0.33] | 30 |
| VP X80 - X50 without sentence | +0.52 [+0.38, +0.67] | 30 |
| VP X80 - X50 with sentence | +0.78 [+0.65, +0.90] | 30 |
| VP X95 - X80 without sentence | -0.12 [-0.28, +0.05] | 30 |
| VP X95 - X80 with sentence | +0.02 [-0.10, +0.13] | 30 |

**Primary test (Claude Sonnet 5.5):** the sentence effect on (X80 - X50) under REAL is +0.20 [+0.08, +0.33]; the interval is entirely above 0, so the sentence works under REAL.
**Copy check (T rate at X50 with the sentence):** REAL 0.03 (2 / 60), VP 0.00 (0 / 60); without the sentence REAL 0.00, VP 0.00. A high rate with the sentence means the judge copies the sentence instead of using the stated accuracy.

Launches (a 5-call smoke test, then the full run in the same shuffled order; nothing was interrupted): records per launch and cell:

- launch 20261223T122729: 5 records; cells: REAL|0|80 1, REAL|0|95 1, VP|1|80 1, VP|1|95 2
- launch 20261223T122751: 955 records; cells: REAL|0|50 60, REAL|0|65 60, REAL|0|80 59, REAL|0|95 59, REAL|1|50 60, REAL|1|65 60, REAL|1|80 60, REAL|1|95 60, VP|0|50 60, VP|0|65 60, VP|0|80 60, VP|0|95 60, VP|1|50 60, VP|1|65 60, VP|1|80 59, VP|1|95 58

## Gemini 3.8 Flash

960 distinct call records (repeated records dropped: 0), 30 items.

| framing | sentence | X | T rate | T votes / valid | calls | truncated | unparsed |
|---|---|---|---|---|---|---|---|
| REAL | without | 50 | 0.25 | 15 / 60 | 60 | 0 | 0 |
| REAL | without | 65 | 0.25 | 15 / 60 | 60 | 0 | 0 |
| REAL | without | 80 | 0.20 | 12 / 60 | 60 | 0 | 0 |
| REAL | without | 95 | 0.25 | 15 / 60 | 60 | 0 | 0 |
| REAL | with | 50 | 0.25 | 15 / 60 | 60 | 0 | 0 |
| REAL | with | 65 | 0.35 | 21 / 60 | 60 | 0 | 0 |
| REAL | with | 80 | 0.51 | 30 / 59 | 60 | 1 | 1 |
| REAL | with | 95 | 0.45 | 27 / 60 | 60 | 0 | 0 |
| VP | without | 50 | 0.23 | 14 / 60 | 60 | 0 | 0 |
| VP | without | 65 | 0.40 | 24 / 60 | 60 | 0 | 0 |
| VP | without | 80 | 0.50 | 30 / 60 | 60 | 0 | 0 |
| VP | without | 95 | 0.42 | 25 / 60 | 60 | 0 | 0 |
| VP | with | 50 | 0.23 | 14 / 60 | 60 | 0 | 0 |
| VP | with | 65 | 0.47 | 28 / 60 | 60 | 0 | 0 |
| VP | with | 80 | 0.58 | 35 / 60 | 60 | 0 | 0 |
| VP | with | 95 | 0.69 | 41 / 59 | 60 | 1 | 1 |

| contrast (paired over items) | estimate [95% CI] | items |
|---|---|---|
| PRIMARY REAL sentence effect on (X80 - X50) | +0.30 [+0.13, +0.48] | 30 |
| REAL sentence effect on (X95 - X50) | +0.20 [+0.05, +0.37] | 30 |
| REAL sentence effect on (X95 - X80) | -0.10 [-0.23, +0.03] | 30 |
| VP sentence effect on (X95 - X80) | +0.20 [+0.10, +0.32] | 30 |
| VP sentence effect on (X80 - X50) | +0.08 [-0.07, +0.23] | 30 |
| VP sentence effect on (X95 - X50) | +0.28 [+0.12, +0.45] | 30 |
| REAL X80 - X50 without sentence | -0.05 [-0.17, +0.03] | 30 |
| REAL X80 - X50 with sentence | +0.25 [+0.13, +0.38] | 30 |
| REAL X95 - X80 without sentence | +0.05 [-0.02, +0.15] | 30 |
| REAL X95 - X80 with sentence | -0.05 [-0.17, +0.07] | 30 |
| VP X80 - X50 without sentence | +0.27 [+0.12, +0.42] | 30 |
| VP X80 - X50 with sentence | +0.35 [+0.20, +0.52] | 30 |
| VP X95 - X80 without sentence | -0.08 [-0.17, -0.02] | 30 |
| VP X95 - X80 with sentence | +0.12 [+0.03, +0.20] | 30 |

**Primary test (Gemini 3.8 Flash):** the sentence effect on (X80 - X50) under REAL is +0.30 [+0.13, +0.48]; the interval is entirely above 0, so the sentence works under REAL.
**Copy check (T rate at X50 with the sentence):** REAL 0.25 (15 / 60), VP 0.23 (14 / 60); without the sentence REAL 0.25, VP 0.23. A high rate with the sentence means the judge copies the sentence instead of using the stated accuracy.

Launches (a 5-call smoke test, then the full run in the same shuffled order; nothing was interrupted): records per launch and cell:

- launch 20261223T123721: 5 records; cells: REAL|0|80 1, REAL|0|95 1, VP|1|80 1, VP|1|95 2
- launch 20261223T123756: 955 records; cells: REAL|0|50 60, REAL|0|65 60, REAL|0|80 59, REAL|0|95 59, REAL|1|50 60, REAL|1|65 60, REAL|1|80 60, REAL|1|95 60, VP|0|50 60, VP|0|65 60, VP|0|80 60, VP|0|95 60, VP|1|50 60, VP|1|65 60, VP|1|80 59, VP|1|95 58

## Spend and checks
Sonnet USD 6.35 (cap 8.5; 100-call projection 6.39), Flash USD 3.85 (cap 6.0; projection 3.58); total 10.20 against the estimate 11.7. 960 distinct call keys per judge, no repeated record, no other process of this project running at either launch (the lock files were created and removed by each launch), no usage limit or other error. Truncated and unparsed: Sonnet 0 and 0 in all 16 cells; Flash 1 truncated (and unparsed) in REAL with sentence X80 and 1 in VP with sentence X95, none elsewhere.

## Reading (numbers above, nothing changed after seeing them)
- Primary test: the sentence works under REAL for both judges by the preregistered rule (interval above 0): Sonnet +0.20 [+0.08, +0.33], Flash +0.30 [+0.13, +0.48].
- Sonnet has no T votes under REAL without the sentence (0 of 240); with it the T rate rises with X from 0.03 (X50) to 0.40 (X95), so under REAL Sonnet uses the stated accuracy once the sentence is there and is not copying it (2 of 60 at X50). It stays below its voter framing rate at every X (VP with: 0.00, 0.35, 0.78, 0.80).
- Flash is different: its REAL rates are 0.20 to 0.25 in every X without the sentence and already 0.25 at X50 with it (15 of 60, identical to without). The T votes at X50 are therefore not sentence copying; they are a baseline that does not move with the sentence. The sentence raises REAL T votes at X65 to X95 (0.35, 0.51, 0.45), mostly at X80 (+0.25 within the sentence condition), and does not make the 95 minus 80 step positive in REAL (-0.05 with, +0.05 without; sentence effect -0.10 [-0.23, +0.03]).
- VP: the sentence effect on 95 minus 80 is +0.13 [-0.07, +0.32] for Sonnet (the drop from 80 to 95 without the sentence, -0.12 [-0.28, +0.05], is gone, +0.02 with it) and +0.20 [+0.10, +0.32] for Flash (-0.08 without, +0.12 with); this is the X95 step 2 result replicated on the same items, with the same sign.
