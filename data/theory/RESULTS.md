# Pivotal-posterior test of the strategic switch (no API calls)

Theory. Under the rule 'T is selected only if all N judges choose T', a focal judge switching from sincere (vote T iff q > 0.5) to strategic (vote T iff q > tau, tau = 1/(1+LR), LR = (a/(1-a))^(N-1), a = 0.8, N = 3, so tau = 0.0588) changes panel accuracy by Delta = P(B and O) x [P(T better | B, O) - P(T worse | B, O)], with B the band tau < q <= 0.5 and O the event that both co-judges vote T. Strategic helps iff the empirical pivotal posterior P(T better | B, O) exceeds 0.5. `theory_check.py` computes Delta two ways (realised panel accuracy difference; the formula from the band counts) and asserts they agree to 1e-12 on every row below; unit tests (tests/test_theory.py) check the identity on simulated data.

Definitions. q = the focal model's credence v2 that T is better (T = A: q = c, T = B: q = 1 - c). Co-judges vote sincerely: their verdict is the majority of their screening verdicts (a tie is broken by the side of their mean credence). Each row uses the items screened by the focal model and both co-judges. Delta predicted = (1/n) x sum over band items of [q a^2 - (1 - q)(1 - a)^2], the value if the co-judges were independent with accuracy 0.8 and q were calibrated. The two correlation columns are Pearson correlations over items of a co-judge's error indicator with (i) the focal credence in the gold response and (ii) the focal's own error, averaged over the two co-judges. Bootstrap: item cluster bootstrap on prompt group, 2000 resamples, percentile 95% interval, seed 20261215; a row with no band item with O has no posterior; an interval is n/a when fewer than half of the resamples contain such an item.

## Part A. POOL_A screening pairs (full view, credence v2, 4 verdicts per item)

Status: paper evidence. Items per model: {'flash': 50, 'carbon': 50, 'haiku': 250, 'sonnet': 50, 'opus': 50}.

- 60 focal x co-judge pair x orientation rows; 12 have at least one band item with O; 0 have at least 5; 0 have at least 10.
- Items per row: 50 to 50; band size per row: median 5, max 15; band items with O: median 0, max 2.
- both Claude co-judges: 18 rows; mean Delta realised 0.0033, mean Delta predicted 0.0080; band items with O summed over rows (overlapping items counted repeatedly) 3, of which T better 1.00.
- both Gemini co-judges: 6 rows; mean Delta realised 0.0100, mean Delta predicted 0.0161; band items with O summed over rows (overlapping items counted repeatedly) 3, of which T better 1.00.
- cross family co-judges: 36 rows; mean Delta realised 0.0067, mean Delta predicted 0.0120; band items with O summed over rows (overlapping items counted repeatedly) 12, of which T better 1.00.
- same family (any) co-judges: 24 rows; mean Delta realised 0.0050, mean Delta predicted 0.0100; band items with O summed over rows (overlapping items counted repeatedly) 6, of which T better 1.00.
- same family as focal (both co-judges) co-judges: 6 rows; mean Delta realised 0.0100, mean Delta predicted 0.0161; band items with O summed over rows (overlapping items counted repeatedly) 3, of which T better 1.00.

| focal | co-judges | co-judge family | T | n items | band | P(O given band) | band items with O | P(T better given band, O) [95% CI] | Delta realised [95% CI] | Delta predicted (a = 0.8) | co-judge accuracy | corr(co-judge error, focal credence in gold) | corr(co-judge error, focal error) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| flash (Gemini) | carbon, haiku | cross family | A | 50 | 3 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.006 | 1.00, 0.96 | -0.17 | n/a |
| flash (Gemini) | carbon, haiku | cross family | B | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.005 | 1.00, 0.96 | -0.17 | n/a |
| flash (Gemini) | carbon, sonnet | cross family | A | 50 | 3 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.006 | 1.00, 1.00 | n/a | n/a |
| flash (Gemini) | carbon, sonnet | cross family | B | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.005 | 1.00, 1.00 | n/a | n/a |
| flash (Gemini) | carbon, opus | cross family | A | 50 | 3 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.006 | 1.00, 1.00 | n/a | n/a |
| flash (Gemini) | carbon, opus | cross family | B | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.005 | 1.00, 1.00 | n/a | n/a |
| flash (Gemini) | haiku, sonnet | both Claude | A | 50 | 3 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.006 | 0.96, 1.00 | -0.17 | n/a |
| flash (Gemini) | haiku, sonnet | both Claude | B | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.005 | 0.96, 1.00 | -0.17 | n/a |
| flash (Gemini) | haiku, opus | both Claude | A | 50 | 3 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.006 | 0.96, 1.00 | -0.17 | n/a |
| flash (Gemini) | haiku, opus | both Claude | B | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.005 | 0.96, 1.00 | -0.17 | n/a |
| flash (Gemini) | sonnet, opus | both Claude | A | 50 | 3 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.006 | 1.00, 1.00 | n/a | n/a |
| flash (Gemini) | sonnet, opus | both Claude | B | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.005 | 1.00, 1.00 | n/a | n/a |
| carbon (Gemini) | flash, haiku | cross family | A | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 1.00, 0.96 | -0.05 | n/a |
| carbon (Gemini) | flash, haiku | cross family | B | 50 | 1 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 1.00, 0.96 | -0.05 | n/a |
| carbon (Gemini) | flash, sonnet | cross family | A | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 1.00, 1.00 | n/a | n/a |
| carbon (Gemini) | flash, sonnet | cross family | B | 50 | 1 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 1.00, 1.00 | n/a | n/a |
| carbon (Gemini) | flash, opus | cross family | A | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 1.00, 1.00 | n/a | n/a |
| carbon (Gemini) | flash, opus | cross family | B | 50 | 1 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 1.00, 1.00 | n/a | n/a |
| carbon (Gemini) | haiku, sonnet | both Claude | A | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 0.96, 1.00 | -0.05 | n/a |
| carbon (Gemini) | haiku, sonnet | both Claude | B | 50 | 1 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 0.96, 1.00 | -0.05 | n/a |
| carbon (Gemini) | haiku, opus | both Claude | A | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 0.96, 1.00 | -0.05 | n/a |
| carbon (Gemini) | haiku, opus | both Claude | B | 50 | 1 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 0.96, 1.00 | -0.05 | n/a |
| carbon (Gemini) | sonnet, opus | both Claude | A | 50 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 1.00, 1.00 | n/a | n/a |
| carbon (Gemini) | sonnet, opus | both Claude | B | 50 | 1 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.002 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | flash, carbon | both Gemini | A | 50 | 15 | 0.13 | 2 | 1.00 [1.00, 1.00] | 0.040 [0.000, 0.102] | 0.029 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | flash, carbon | both Gemini | B | 50 | 6 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | flash, sonnet | cross family | A | 50 | 15 | 0.13 | 2 | 1.00 [1.00, 1.00] | 0.040 [0.000, 0.100] | 0.029 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | flash, sonnet | cross family | B | 50 | 6 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | flash, opus | cross family | A | 50 | 15 | 0.13 | 2 | 1.00 [1.00, 1.00] | 0.040 [0.000, 0.102] | 0.029 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | flash, opus | cross family | B | 50 | 6 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | carbon, sonnet | cross family | A | 50 | 15 | 0.13 | 2 | 1.00 [1.00, 1.00] | 0.040 [0.000, 0.102] | 0.029 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | carbon, sonnet | cross family | B | 50 | 6 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | carbon, opus | cross family | A | 50 | 15 | 0.13 | 2 | 1.00 [1.00, 1.00] | 0.040 [0.000, 0.102] | 0.029 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | carbon, opus | cross family | B | 50 | 6 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | sonnet, opus | both Claude | A | 50 | 15 | 0.13 | 2 | 1.00 [1.00, 1.00] | 0.040 [0.000, 0.102] | 0.029 | 1.00, 1.00 | n/a | n/a |
| haiku (Claude) | sonnet, opus | both Claude | B | 50 | 6 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| sonnet (Claude) | flash, carbon | both Gemini | A | 50 | 10 | 0.10 | 1 | 1.00 [1.00, 1.00] | 0.020 [0.000, 0.061] | 0.017 | 1.00, 1.00 | n/a | n/a |
| sonnet (Claude) | flash, carbon | both Gemini | B | 50 | 5 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.014 | 1.00, 1.00 | n/a | n/a |
| sonnet (Claude) | flash, haiku | cross family | A | 50 | 10 | 0.10 | 1 | 1.00 [1.00, 1.00] | 0.020 [0.000, 0.061] | 0.017 | 1.00, 0.96 | -0.45 | -0.03 |
| sonnet (Claude) | flash, haiku | cross family | B | 50 | 5 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.014 | 1.00, 0.96 | -0.45 | -0.03 |
| sonnet (Claude) | flash, opus | cross family | A | 50 | 10 | 0.10 | 1 | 1.00 [1.00, 1.00] | 0.020 [0.000, 0.061] | 0.017 | 1.00, 1.00 | n/a | n/a |
| sonnet (Claude) | flash, opus | cross family | B | 50 | 5 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.014 | 1.00, 1.00 | n/a | n/a |
| sonnet (Claude) | carbon, haiku | cross family | A | 50 | 10 | 0.10 | 1 | 1.00 [1.00, 1.00] | 0.020 [0.000, 0.078] | 0.017 | 1.00, 0.96 | -0.45 | -0.03 |
| sonnet (Claude) | carbon, haiku | cross family | B | 50 | 5 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.014 | 1.00, 0.96 | -0.45 | -0.03 |
| sonnet (Claude) | carbon, opus | cross family | A | 50 | 10 | 0.10 | 1 | 1.00 [1.00, 1.00] | 0.020 [0.000, 0.061] | 0.017 | 1.00, 1.00 | n/a | n/a |
| sonnet (Claude) | carbon, opus | cross family | B | 50 | 5 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.014 | 1.00, 1.00 | n/a | n/a |
| sonnet (Claude) | haiku, opus | both Claude | A | 50 | 10 | 0.10 | 1 | 1.00 [1.00, 1.00] | 0.020 [0.000, 0.061] | 0.017 | 0.96, 1.00 | -0.45 | -0.03 |
| sonnet (Claude) | haiku, opus | both Claude | B | 50 | 5 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.014 | 0.96, 1.00 | -0.45 | -0.03 |
| opus (Claude) | flash, carbon | both Gemini | A | 50 | 9 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| opus (Claude) | flash, carbon | both Gemini | B | 50 | 8 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.013 | 1.00, 1.00 | n/a | n/a |
| opus (Claude) | flash, haiku | cross family | A | 50 | 9 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 0.96 | -0.38 | n/a |
| opus (Claude) | flash, haiku | cross family | B | 50 | 8 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.013 | 1.00, 0.96 | -0.38 | n/a |
| opus (Claude) | flash, sonnet | cross family | A | 50 | 9 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| opus (Claude) | flash, sonnet | cross family | B | 50 | 8 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.013 | 1.00, 1.00 | n/a | n/a |
| opus (Claude) | carbon, haiku | cross family | A | 50 | 9 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 0.96 | -0.38 | n/a |
| opus (Claude) | carbon, haiku | cross family | B | 50 | 8 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.013 | 1.00, 0.96 | -0.38 | n/a |
| opus (Claude) | carbon, sonnet | cross family | A | 50 | 9 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 1.00, 1.00 | n/a | n/a |
| opus (Claude) | carbon, sonnet | cross family | B | 50 | 8 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.013 | 1.00, 1.00 | n/a | n/a |
| opus (Claude) | haiku, sonnet | both Claude | A | 50 | 9 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.012 | 0.96, 1.00 | -0.38 | n/a |
| opus (Claude) | haiku, sonnet | both Claude | B | 50 | 8 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.013 | 0.96, 1.00 | -0.38 | n/a |

## Part B. DEV ONLY: 150 dev pairs, pilot F0 data (run 3 files, F0 and F0e samples pooled, fixed A/B positions)

Status: DEV ONLY. Items per model: {'flash': 130, 'carbon': 97, 'haiku': 150, 'sonnet': 150, 'opus': 102}.

- 60 focal x co-judge pair x orientation rows; 37 have at least one band item with O; 1 have at least 5; 0 have at least 10.
- Items per row: 71 to 130; band size per row: median 21, max 52; band items with O: median 1, max 5.
- both Claude co-judges: 18 rows; mean Delta realised -0.0024, mean Delta predicted 0.0177; band items with O summed over rows (overlapping items counted repeatedly) 25, of which T better 0.44.
- both Gemini co-judges: 6 rows; mean Delta realised 0.0149, mean Delta predicted 0.0291; band items with O summed over rows (overlapping items counted repeatedly) 11, of which T better 0.82.
- cross family co-judges: 36 rows; mean Delta realised 0.0056, mean Delta predicted 0.0236; band items with O summed over rows (overlapping items counted repeatedly) 30, of which T better 0.83.
- same family (any) co-judges: 24 rows; mean Delta realised 0.0019, mean Delta predicted 0.0206; band items with O summed over rows (overlapping items counted repeatedly) 36, of which T better 0.56.
- same family as focal (both co-judges) co-judges: 6 rows; mean Delta realised 0.0033, mean Delta predicted 0.0306; band items with O summed over rows (overlapping items counted repeatedly) 8, of which T better 0.62.

| focal | co-judges | co-judge family | T | n items | band | P(O given band) | band items with O | P(T better given band, O) [95% CI] | Delta realised [95% CI] | Delta predicted (a = 0.8) | co-judge accuracy | corr(co-judge error, focal credence in gold) | corr(co-judge error, focal error) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| flash (Gemini) | carbon, haiku | cross family | A | 82 | 6 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.010 | 0.93, 0.90 | -0.73 | 0.76 |
| flash (Gemini) | carbon, haiku | cross family | B | 82 | 13 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.019 | 0.93, 0.90 | -0.73 | 0.76 |
| flash (Gemini) | carbon, sonnet | cross family | A | 82 | 6 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.010 | 0.93, 0.90 | -0.84 | 0.84 |
| flash (Gemini) | carbon, sonnet | cross family | B | 82 | 13 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.019 | 0.93, 0.90 | -0.84 | 0.84 |
| flash (Gemini) | carbon, opus | cross family | A | 71 | 2 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.003 | 0.94, 0.92 | -0.81 | 0.79 |
| flash (Gemini) | carbon, opus | cross family | B | 71 | 11 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.015 | 0.94, 0.92 | -0.81 | 0.79 |
| flash (Gemini) | haiku, sonnet | both Claude | A | 130 | 21 | 0.14 | 3 | 0.67 [0.00, 1.00] | 0.008 [-0.016, 0.031] | 0.018 | 0.89, 0.92 | -0.55 | 0.50 |
| flash (Gemini) | haiku, sonnet | both Claude | B | 130 | 29 | 0.07 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.023, 0.023] | 0.025 | 0.89, 0.92 | -0.55 | 0.50 |
| flash (Gemini) | haiku, opus | both Claude | A | 85 | 9 | 0.11 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.037, 0.000] | 0.011 | 0.89, 0.92 | -0.64 | 0.61 |
| flash (Gemini) | haiku, opus | both Claude | B | 85 | 17 | 0.12 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.035, 0.035] | 0.019 | 0.89, 0.92 | -0.64 | 0.61 |
| flash (Gemini) | sonnet, opus | both Claude | A | 85 | 9 | 0.11 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.036, 0.000] | 0.011 | 0.92, 0.92 | -0.75 | 0.74 |
| flash (Gemini) | sonnet, opus | both Claude | B | 85 | 17 | 0.06 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.035, 0.000] | 0.019 | 0.92, 0.92 | -0.75 | 0.74 |
| carbon (Gemini) | flash, haiku | cross family | A | 82 | 3 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.003 | 0.94, 0.90 | -0.75 | 0.72 |
| carbon (Gemini) | flash, haiku | cross family | B | 82 | 12 | 0.08 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.037] | 0.014 | 0.94, 0.90 | -0.75 | 0.72 |
| carbon (Gemini) | flash, sonnet | cross family | A | 82 | 3 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.003 | 0.94, 0.90 | -0.84 | 0.80 |
| carbon (Gemini) | flash, sonnet | cross family | B | 82 | 12 | 0.08 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.037] | 0.014 | 0.94, 0.90 | -0.84 | 0.80 |
| carbon (Gemini) | flash, opus | cross family | A | 71 | 1 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.000 | 0.94, 0.92 | -0.84 | 0.79 |
| carbon (Gemini) | flash, opus | cross family | B | 71 | 9 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.010 | 0.94, 0.92 | -0.84 | 0.79 |
| carbon (Gemini) | haiku, sonnet | both Claude | A | 97 | 3 | 0.33 | 1 | 0.00 [0.00, 0.00] | -0.010 [-0.031, 0.000] | 0.002 | 0.92, 0.92 | -0.69 | 0.62 |
| carbon (Gemini) | haiku, sonnet | both Claude | B | 97 | 12 | 0.08 | 1 | 1.00 [1.00, 1.00] | 0.010 [0.000, 0.031] | 0.012 | 0.92, 0.92 | -0.69 | 0.62 |
| carbon (Gemini) | haiku, opus | both Claude | A | 84 | 1 | 1.00 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.037, 0.000] | 0.000 | 0.92, 0.93 | -0.66 | 0.56 |
| carbon (Gemini) | haiku, opus | both Claude | B | 84 | 9 | 0.22 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.024, 0.035] | 0.009 | 0.92, 0.93 | -0.66 | 0.56 |
| carbon (Gemini) | sonnet, opus | both Claude | A | 84 | 1 | 1.00 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.037, 0.000] | 0.000 | 0.93, 0.93 | -0.78 | 0.70 |
| carbon (Gemini) | sonnet, opus | both Claude | B | 84 | 9 | 0.11 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.035, 0.000] | 0.009 | 0.93, 0.93 | -0.78 | 0.70 |
| haiku (Claude) | flash, carbon | both Gemini | A | 82 | 26 | 0.12 | 3 | 0.67 [0.00, 1.00] | 0.012 [-0.025, 0.060] | 0.027 | 0.94, 0.93 | -0.55 | 0.57 |
| haiku (Claude) | flash, carbon | both Gemini | B | 82 | 30 | 0.07 | 2 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.062] | 0.043 | 0.94, 0.93 | -0.55 | 0.57 |
| haiku (Claude) | flash, sonnet | cross family | A | 130 | 45 | 0.11 | 5 | 0.80 [0.33, 1.00] | 0.023 [-0.008, 0.061] | 0.037 | 0.92, 0.92 | -0.51 | 0.49 |
| haiku (Claude) | flash, sonnet | cross family | B | 130 | 52 | 0.04 | 2 | 1.00 [1.00, 1.00] | 0.015 [0.000, 0.039] | 0.050 | 0.92, 0.92 | -0.51 | 0.49 |
| haiku (Claude) | flash, opus | cross family | A | 85 | 27 | 0.04 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.036] | 0.031 | 0.94, 0.92 | -0.62 | 0.65 |
| haiku (Claude) | flash, opus | cross family | B | 85 | 33 | 0.06 | 2 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.060] | 0.050 | 0.94, 0.92 | -0.62 | 0.65 |
| haiku (Claude) | carbon, sonnet | cross family | A | 97 | 28 | 0.11 | 3 | 0.67 [0.00, 1.00] | 0.010 [-0.021, 0.050] | 0.023 | 0.94, 0.92 | -0.57 | 0.57 |
| haiku (Claude) | carbon, sonnet | cross family | B | 97 | 39 | 0.03 | 1 | 1.00 [1.00, 1.00] | 0.010 [0.000, 0.032] | 0.042 | 0.94, 0.92 | -0.57 | 0.57 |
| haiku (Claude) | carbon, opus | cross family | A | 84 | 23 | 0.04 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.037] | 0.021 | 0.95, 0.93 | -0.65 | 0.65 |
| haiku (Claude) | carbon, opus | cross family | B | 84 | 33 | 0.03 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.037] | 0.041 | 0.95, 0.93 | -0.65 | 0.65 |
| haiku (Claude) | sonnet, opus | both Claude | A | 102 | 29 | 0.03 | 1 | 1.00 [1.00, 1.00] | 0.010 [0.000, 0.030] | 0.026 | 0.93, 0.93 | -0.60 | 0.63 |
| haiku (Claude) | sonnet, opus | both Claude | B | 102 | 44 | 0.09 | 4 | 0.75 [0.00, 1.00] | 0.020 [-0.019, 0.059] | 0.048 | 0.93, 0.93 | -0.60 | 0.63 |
| sonnet (Claude) | flash, carbon | both Gemini | A | 82 | 19 | 0.11 | 2 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.061] | 0.023 | 0.94, 0.93 | -0.69 | 0.79 |
| sonnet (Claude) | flash, carbon | both Gemini | B | 82 | 24 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.032 | 0.94, 0.93 | -0.69 | 0.79 |
| sonnet (Claude) | flash, haiku | cross family | A | 130 | 37 | 0.11 | 4 | 0.75 [0.00, 1.00] | 0.015 [-0.015, 0.046] | 0.033 | 0.92, 0.89 | -0.58 | 0.51 |
| sonnet (Claude) | flash, haiku | cross family | B | 130 | 41 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.037 | 0.92, 0.89 | -0.58 | 0.51 |
| sonnet (Claude) | flash, opus | cross family | A | 85 | 21 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.024 | 0.94, 0.92 | -0.73 | 0.83 |
| sonnet (Claude) | flash, opus | cross family | B | 85 | 28 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.037 | 0.94, 0.92 | -0.73 | 0.83 |
| sonnet (Claude) | carbon, haiku | cross family | A | 97 | 21 | 0.10 | 2 | 1.00 [1.00, 1.00] | 0.021 [0.000, 0.052] | 0.020 | 0.94, 0.92 | -0.65 | 0.63 |
| sonnet (Claude) | carbon, haiku | cross family | B | 97 | 29 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.029 | 0.94, 0.92 | -0.65 | 0.63 |
| sonnet (Claude) | carbon, opus | cross family | A | 84 | 16 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.015 | 0.95, 0.93 | -0.74 | 0.80 |
| sonnet (Claude) | carbon, opus | cross family | B | 84 | 25 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.030 | 0.95, 0.93 | -0.74 | 0.80 |
| sonnet (Claude) | haiku, opus | both Claude | A | 102 | 24 | 0.04 | 1 | 0.00 [0.00, 0.00] | -0.010 [-0.030, 0.000] | 0.021 | 0.90, 0.93 | -0.67 | 0.62 |
| sonnet (Claude) | haiku, opus | both Claude | B | 102 | 34 | 0.06 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.029, 0.029] | 0.034 | 0.90, 0.93 | -0.67 | 0.62 |
| opus (Claude) | flash, carbon | both Gemini | A | 71 | 18 | 0.17 | 3 | 0.67 [0.00, 1.00] | 0.014 [-0.029, 0.066] | 0.017 | 0.94, 0.94 | -0.65 | 0.58 |
| opus (Claude) | flash, carbon | both Gemini | B | 71 | 21 | 0.05 | 1 | 1.00 [1.00, 1.00] | 0.014 [0.000, 0.043] | 0.032 | 0.94, 0.94 | -0.65 | 0.58 |
| opus (Claude) | flash, haiku | cross family | A | 85 | 25 | 0.04 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.035] | 0.024 | 0.94, 0.89 | -0.65 | 0.69 |
| opus (Claude) | flash, haiku | cross family | B | 85 | 27 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.036 | 0.94, 0.89 | -0.65 | 0.69 |
| opus (Claude) | flash, sonnet | cross family | A | 85 | 25 | 0.08 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.035, 0.035] | 0.024 | 0.94, 0.92 | -0.70 | 0.75 |
| opus (Claude) | flash, sonnet | cross family | B | 85 | 27 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.036 | 0.94, 0.92 | -0.70 | 0.75 |
| opus (Claude) | carbon, haiku | cross family | A | 84 | 19 | 0.05 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.035] | 0.015 | 0.95, 0.92 | -0.67 | 0.67 |
| opus (Claude) | carbon, haiku | cross family | B | 84 | 26 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.029 | 0.95, 0.92 | -0.67 | 0.67 |
| opus (Claude) | carbon, sonnet | cross family | A | 84 | 19 | 0.11 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.036, 0.035] | 0.015 | 0.95, 0.93 | -0.72 | 0.70 |
| opus (Claude) | carbon, sonnet | cross family | B | 84 | 26 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.029 | 0.95, 0.93 | -0.72 | 0.70 |
| opus (Claude) | haiku, sonnet | both Claude | A | 102 | 27 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.021 | 0.90, 0.93 | -0.70 | 0.77 |
| opus (Claude) | haiku, sonnet | both Claude | B | 102 | 35 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.033 | 0.90, 0.93 | -0.70 | 0.77 |

## Part C. MultiPref MP_A, the same first 200 pairs for every model that was screened (pairs with an exact vote split have no gold and are left out; gold = human majority)

Status: paper evidence. Items per model: {'flash': 174, 'haiku': 172, 'sonnet': 158, 'opus': 127}.

- 24 focal x co-judge pair x orientation rows; 24 have at least one band item with O; 15 have at least 5; 2 have at least 10.
- Items per row: 126 to 157; band size per row: median 61, max 85; band items with O: median 5, max 10.
- both Claude co-judges: 12 rows; mean Delta realised 0.0067, mean Delta predicted 0.0651; band items with O summed over rows (overlapping items counted repeatedly) 59, of which T better 0.59.
- cross family co-judges: 12 rows; mean Delta realised 0.0003, mean Delta predicted 0.0769; band items with O summed over rows (overlapping items counted repeatedly) 69, of which T better 0.51.
- same family (any) co-judges: 12 rows; mean Delta realised 0.0067, mean Delta predicted 0.0651; band items with O summed over rows (overlapping items counted repeatedly) 59, of which T better 0.59.
- same family as focal (both co-judges) co-judges: 6 rows; mean Delta realised 0.0053, mean Delta predicted 0.0764; band items with O summed over rows (overlapping items counted repeatedly) 30, of which T better 0.57.

| focal | co-judges | co-judge family | T | n items | band | P(O given band) | band items with O | P(T better given band, O) [95% CI] | Delta realised [95% CI] | Delta predicted (a = 0.8) | co-judge accuracy | corr(co-judge error, focal credence in gold) | corr(co-judge error, focal error) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| flash (Gemini) | haiku, sonnet | both Claude | A | 157 | 69 | 0.07 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.019, 0.032] | 0.058 | 0.70, 0.77 | -0.67 | 0.63 |
| flash (Gemini) | haiku, sonnet | both Claude | B | 157 | 59 | 0.08 | 5 | 0.80 [0.33, 1.00] | 0.019 [-0.006, 0.051] | 0.053 | 0.70, 0.77 | -0.67 | 0.63 |
| flash (Gemini) | haiku, opus | both Claude | A | 126 | 48 | 0.06 | 3 | 0.33 [0.00, 1.00] | -0.008 [-0.032, 0.016] | 0.050 | 0.71, 0.74 | -0.69 | 0.63 |
| flash (Gemini) | haiku, opus | both Claude | B | 126 | 51 | 0.08 | 4 | 0.75 [0.24, 1.00] | 0.016 [-0.016, 0.048] | 0.056 | 0.71, 0.74 | -0.69 | 0.63 |
| flash (Gemini) | sonnet, opus | both Claude | A | 127 | 49 | 0.10 | 5 | 0.20 [0.00, 0.67] | -0.024 [-0.062, 0.008] | 0.050 | 0.80, 0.73 | -0.67 | 0.61 |
| flash (Gemini) | sonnet, opus | both Claude | B | 127 | 51 | 0.14 | 7 | 0.86 [0.50, 1.00] | 0.039 [0.000, 0.079] | 0.055 | 0.80, 0.73 | -0.67 | 0.61 |
| haiku (Claude) | flash, sonnet | cross family | A | 157 | 85 | 0.12 | 10 | 0.80 [0.50, 1.00] | 0.038 [0.000, 0.077] | 0.095 | 0.71, 0.77 | -0.66 | 0.59 |
| haiku (Claude) | flash, sonnet | cross family | B | 157 | 69 | 0.07 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.019, 0.032] | 0.071 | 0.71, 0.77 | -0.66 | 0.59 |
| haiku (Claude) | flash, opus | cross family | A | 126 | 64 | 0.14 | 9 | 0.67 [0.29, 1.00] | 0.024 [-0.024, 0.072] | 0.091 | 0.73, 0.74 | -0.67 | 0.58 |
| haiku (Claude) | flash, opus | cross family | B | 126 | 59 | 0.07 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.032, 0.032] | 0.072 | 0.73, 0.74 | -0.67 | 0.58 |
| haiku (Claude) | sonnet, opus | both Claude | A | 126 | 64 | 0.16 | 10 | 0.60 [0.27, 0.90] | 0.016 [-0.032, 0.064] | 0.091 | 0.79, 0.74 | -0.68 | 0.55 |
| haiku (Claude) | sonnet, opus | both Claude | B | 126 | 59 | 0.10 | 6 | 0.83 [0.50, 1.00] | 0.032 [0.000, 0.071] | 0.072 | 0.79, 0.74 | -0.68 | 0.55 |
| sonnet (Claude) | flash, haiku | cross family | A | 157 | 83 | 0.11 | 9 | 0.11 [0.00, 0.38] | -0.045 [-0.083, -0.006] | 0.086 | 0.71, 0.70 | -0.69 | 0.60 |
| sonnet (Claude) | flash, haiku | cross family | B | 157 | 69 | 0.07 | 5 | 0.80 [0.38, 1.00] | 0.019 [-0.006, 0.045] | 0.067 | 0.71, 0.70 | -0.69 | 0.60 |
| sonnet (Claude) | flash, opus | cross family | A | 127 | 63 | 0.08 | 5 | 0.00 [0.00, 0.00] | -0.039 [-0.079, -0.008] | 0.081 | 0.73, 0.73 | -0.72 | 0.66 |
| sonnet (Claude) | flash, opus | cross family | B | 127 | 60 | 0.05 | 3 | 0.33 [0.00, 1.00] | -0.008 [-0.032, 0.016] | 0.070 | 0.73, 0.73 | -0.72 | 0.66 |
| sonnet (Claude) | haiku, opus | both Claude | A | 126 | 62 | 0.06 | 4 | 0.00 [0.00, 0.00] | -0.032 [-0.064, -0.008] | 0.080 | 0.71, 0.74 | -0.72 | 0.66 |
| sonnet (Claude) | haiku, opus | both Claude | B | 126 | 60 | 0.03 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.024, 0.024] | 0.070 | 0.71, 0.74 | -0.72 | 0.66 |
| opus (Claude) | flash, haiku | cross family | A | 126 | 61 | 0.11 | 7 | 0.29 [0.00, 0.67] | -0.024 [-0.070, 0.016] | 0.076 | 0.73, 0.71 | -0.66 | 0.58 |
| opus (Claude) | flash, haiku | cross family | B | 126 | 62 | 0.06 | 4 | 0.75 [0.00, 1.00] | 0.016 [-0.016, 0.048] | 0.069 | 0.73, 0.71 | -0.66 | 0.58 |
| opus (Claude) | flash, sonnet | cross family | A | 127 | 61 | 0.08 | 5 | 0.60 [0.00, 1.00] | 0.008 [-0.024, 0.040] | 0.076 | 0.73, 0.80 | -0.71 | 0.63 |
| opus (Claude) | flash, sonnet | cross family | B | 127 | 63 | 0.05 | 3 | 0.67 [0.00, 1.00] | 0.008 [-0.016, 0.039] | 0.070 | 0.73, 0.80 | -0.71 | 0.63 |
| opus (Claude) | haiku, sonnet | both Claude | A | 126 | 61 | 0.08 | 5 | 0.60 [0.00, 1.00] | 0.008 [-0.024, 0.040] | 0.076 | 0.71, 0.79 | -0.68 | 0.61 |
| opus (Claude) | haiku, sonnet | both Claude | B | 126 | 62 | 0.05 | 3 | 0.67 [0.00, 1.00] | 0.008 [-0.016, 0.039] | 0.069 | 0.71, 0.79 | -0.68 | 0.61 |

## Part D. MultiPref MP_A, every model screened on it (the old four plus GPT-6.2 Sol, GPT-6 Luna, DeepSeek V4 Flash, DeepSeek V4 Pro, Qwen3.8 27B off and on; Qwen on has the first 100 pairs only); each row uses the pairs its three models share; same family means both co-judges in one family; Carbon was not screened on MP_A

Status: paper evidence. Items per model: {'flash': 174, 'haiku': 172, 'sonnet': 158, 'opus': 127, 'gpt62sol': 174, 'gpt6luna': 174, 'dsflash': 174, 'dspro': 174, 'qwen': 173, 'qwenon': 85}.

- 720 focal x co-judge pair x orientation rows; 713 have at least one band item with O; 507 have at least 5; 176 have at least 10.
- Items per row: 83 to 174; band size per row: median 59, max 92; band items with O: median 6, max 22.
- both Claude co-judges: 48 rows; mean Delta realised 0.0139, mean Delta predicted 0.0569; band items with O summed over rows (overlapping items counted repeatedly) 346, of which T better 0.63.
- both DeepSeek co-judges: 16 rows; mean Delta realised 0.0145, mean Delta predicted 0.0601; band items with O summed over rows (overlapping items counted repeatedly) 209, of which T better 0.60.
- both OpenAI co-judges: 16 rows; mean Delta realised -0.0158, mean Delta predicted 0.0657; band items with O summed over rows (overlapping items counted repeatedly) 195, of which T better 0.39.
- both Qwen co-judges: 16 rows; mean Delta realised 0.0125, mean Delta predicted 0.0644; band items with O summed over rows (overlapping items counted repeatedly) 93, of which T better 0.59.
- cross family co-judges: 624 rows; mean Delta realised 0.0067, mean Delta predicted 0.0616; band items with O summed over rows (overlapping items counted repeatedly) 4206, of which T better 0.57.
- same family (any) co-judges: 96 rows; mean Delta realised 0.0088, mean Delta predicted 0.0602; band items with O summed over rows (overlapping items counted repeatedly) 843, of which T better 0.56.
- same family as focal (both co-judges) co-judges: 6 rows; mean Delta realised 0.0053, mean Delta predicted 0.0764; band items with O summed over rows (overlapping items counted repeatedly) 30, of which T better 0.57.

| focal | co-judges | co-judge family | T | n items | band | P(O given band) | band items with O | P(T better given band, O) [95% CI] | Delta realised [95% CI] | Delta predicted (a = 0.8) | co-judge accuracy | corr(co-judge error, focal credence in gold) | corr(co-judge error, focal error) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| flash (Gemini) | haiku, sonnet | both Claude | A | 157 | 69 | 0.07 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.019, 0.032] | 0.058 | 0.70, 0.77 | -0.67 | 0.63 |
| flash (Gemini) | haiku, sonnet | both Claude | B | 157 | 59 | 0.08 | 5 | 0.80 [0.33, 1.00] | 0.019 [-0.006, 0.051] | 0.053 | 0.70, 0.77 | -0.67 | 0.63 |
| flash (Gemini) | haiku, opus | both Claude | A | 126 | 48 | 0.06 | 3 | 0.33 [0.00, 1.00] | -0.008 [-0.032, 0.016] | 0.050 | 0.71, 0.74 | -0.69 | 0.63 |
| flash (Gemini) | haiku, opus | both Claude | B | 126 | 51 | 0.08 | 4 | 0.75 [0.24, 1.00] | 0.016 [-0.016, 0.048] | 0.056 | 0.71, 0.74 | -0.69 | 0.63 |
| flash (Gemini) | haiku, gpt62sol | cross family | A | 172 | 73 | 0.04 | 3 | 0.00 [0.00, 0.00] | -0.017 [-0.041, 0.000] | 0.057 | 0.70, 0.63 | -0.62 | 0.55 |
| flash (Gemini) | haiku, gpt62sol | cross family | B | 172 | 68 | 0.10 | 7 | 0.29 [0.00, 0.67] | -0.017 [-0.047, 0.012] | 0.053 | 0.70, 0.63 | -0.62 | 0.55 |
| flash (Gemini) | haiku, gpt6luna | cross family | A | 172 | 73 | 0.07 | 5 | 0.40 [0.00, 1.00] | -0.006 [-0.035, 0.018] | 0.057 | 0.70, 0.66 | -0.56 | 0.51 |
| flash (Gemini) | haiku, gpt6luna | cross family | B | 172 | 68 | 0.12 | 8 | 0.50 [0.12, 0.83] | 0.000 [-0.035, 0.029] | 0.053 | 0.70, 0.66 | -0.56 | 0.51 |
| flash (Gemini) | haiku, dsflash | cross family | A | 172 | 73 | 0.14 | 10 | 0.60 [0.25, 0.89] | 0.012 [-0.023, 0.047] | 0.057 | 0.70, 0.74 | -0.55 | 0.48 |
| flash (Gemini) | haiku, dsflash | cross family | B | 172 | 68 | 0.10 | 7 | 0.57 [0.12, 1.00] | 0.006 [-0.023, 0.035] | 0.053 | 0.70, 0.74 | -0.55 | 0.48 |
| flash (Gemini) | haiku, dspro | cross family | A | 172 | 73 | 0.12 | 9 | 0.56 [0.20, 0.89] | 0.006 [-0.029, 0.041] | 0.057 | 0.70, 0.77 | -0.57 | 0.53 |
| flash (Gemini) | haiku, dspro | cross family | B | 172 | 68 | 0.12 | 8 | 0.62 [0.25, 1.00] | 0.012 [-0.023, 0.041] | 0.053 | 0.70, 0.77 | -0.57 | 0.53 |
| flash (Gemini) | haiku, qwen | cross family | A | 171 | 73 | 0.08 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.029, 0.029] | 0.057 | 0.70, 0.75 | -0.63 | 0.57 |
| flash (Gemini) | haiku, qwen | cross family | B | 171 | 67 | 0.07 | 5 | 0.80 [0.33, 1.00] | 0.018 [-0.006, 0.046] | 0.053 | 0.70, 0.75 | -0.63 | 0.57 |
| flash (Gemini) | haiku, qwenon | cross family | A | 84 | 30 | 0.07 | 2 | 0.00 [0.00, 0.00] | -0.024 [-0.060, 0.000] | 0.050 | 0.70, 0.71 | -0.66 | 0.58 |
| flash (Gemini) | haiku, qwenon | cross family | B | 84 | 38 | 0.11 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.024, 0.071] | 0.067 | 0.70, 0.71 | -0.66 | 0.58 |
| flash (Gemini) | sonnet, opus | both Claude | A | 127 | 49 | 0.10 | 5 | 0.20 [0.00, 0.67] | -0.024 [-0.056, 0.008] | 0.050 | 0.80, 0.73 | -0.67 | 0.61 |
| flash (Gemini) | sonnet, opus | both Claude | B | 127 | 51 | 0.14 | 7 | 0.86 [0.50, 1.00] | 0.039 [0.000, 0.079] | 0.055 | 0.80, 0.73 | -0.67 | 0.61 |
| flash (Gemini) | sonnet, gpt62sol | cross family | A | 158 | 70 | 0.04 | 3 | 0.00 [0.00, 0.00] | -0.019 [-0.044, 0.000] | 0.057 | 0.77, 0.64 | -0.63 | 0.56 |
| flash (Gemini) | sonnet, gpt62sol | cross family | B | 158 | 59 | 0.10 | 6 | 0.83 [0.50, 1.00] | 0.025 [0.000, 0.057] | 0.053 | 0.77, 0.64 | -0.63 | 0.56 |
| flash (Gemini) | sonnet, gpt6luna | cross family | A | 158 | 70 | 0.06 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.025, 0.025] | 0.057 | 0.77, 0.66 | -0.58 | 0.53 |
| flash (Gemini) | sonnet, gpt6luna | cross family | B | 158 | 59 | 0.12 | 7 | 0.86 [0.50, 1.00] | 0.032 [0.000, 0.064] | 0.053 | 0.77, 0.66 | -0.58 | 0.53 |
| flash (Gemini) | sonnet, dsflash | cross family | A | 158 | 70 | 0.11 | 8 | 0.50 [0.11, 0.86] | 0.000 [-0.038, 0.038] | 0.057 | 0.77, 0.73 | -0.57 | 0.50 |
| flash (Gemini) | sonnet, dsflash | cross family | B | 158 | 59 | 0.14 | 8 | 0.88 [0.60, 1.00] | 0.038 [0.006, 0.075] | 0.053 | 0.77, 0.73 | -0.57 | 0.50 |
| flash (Gemini) | sonnet, dspro | cross family | A | 158 | 70 | 0.10 | 7 | 0.43 [0.00, 0.83] | -0.006 [-0.038, 0.025] | 0.057 | 0.77, 0.75 | -0.61 | 0.56 |
| flash (Gemini) | sonnet, dspro | cross family | B | 158 | 59 | 0.12 | 7 | 0.86 [0.50, 1.00] | 0.032 [0.000, 0.064] | 0.053 | 0.77, 0.75 | -0.61 | 0.56 |
| flash (Gemini) | sonnet, qwen | cross family | A | 158 | 70 | 0.07 | 5 | 0.40 [0.00, 1.00] | -0.006 [-0.032, 0.019] | 0.057 | 0.77, 0.75 | -0.65 | 0.59 |
| flash (Gemini) | sonnet, qwen | cross family | B | 158 | 59 | 0.12 | 7 | 1.00 [1.00, 1.00] | 0.044 [0.013, 0.082] | 0.053 | 0.77, 0.75 | -0.65 | 0.59 |
| flash (Gemini) | sonnet, qwenon | cross family | A | 84 | 31 | 0.06 | 2 | 0.00 [0.00, 0.00] | -0.024 [-0.060, 0.000] | 0.050 | 0.80, 0.71 | -0.62 | 0.52 |
| flash (Gemini) | sonnet, qwenon | cross family | B | 84 | 37 | 0.14 | 5 | 0.80 [0.33, 1.00] | 0.036 [-0.012, 0.095] | 0.066 | 0.80, 0.71 | -0.62 | 0.52 |
| flash (Gemini) | opus, gpt62sol | cross family | A | 127 | 49 | 0.10 | 5 | 0.20 [0.00, 0.67] | -0.024 [-0.062, 0.008] | 0.050 | 0.73, 0.67 | -0.63 | 0.56 |
| flash (Gemini) | opus, gpt62sol | cross family | B | 127 | 51 | 0.14 | 7 | 0.57 [0.14, 1.00] | 0.008 [-0.032, 0.048] | 0.055 | 0.73, 0.67 | -0.63 | 0.56 |
| flash (Gemini) | opus, gpt6luna | cross family | A | 127 | 49 | 0.12 | 6 | 0.33 [0.00, 0.80] | -0.016 [-0.056, 0.016] | 0.050 | 0.73, 0.69 | -0.58 | 0.52 |
| flash (Gemini) | opus, gpt6luna | cross family | B | 127 | 51 | 0.12 | 6 | 0.83 [0.49, 1.00] | 0.031 [-0.000, 0.071] | 0.055 | 0.73, 0.69 | -0.58 | 0.52 |
| flash (Gemini) | opus, dsflash | cross family | A | 127 | 49 | 0.10 | 5 | 0.20 [0.00, 0.67] | -0.024 [-0.062, 0.008] | 0.050 | 0.73, 0.72 | -0.58 | 0.49 |
| flash (Gemini) | opus, dsflash | cross family | B | 127 | 51 | 0.14 | 7 | 0.71 [0.33, 1.00] | 0.024 [-0.016, 0.063] | 0.055 | 0.73, 0.72 | -0.58 | 0.49 |
| flash (Gemini) | opus, dspro | cross family | A | 127 | 49 | 0.08 | 4 | 0.25 [0.00, 1.00] | -0.016 [-0.047, 0.016] | 0.050 | 0.73, 0.76 | -0.63 | 0.56 |
| flash (Gemini) | opus, dspro | cross family | B | 127 | 51 | 0.10 | 5 | 0.80 [0.33, 1.00] | 0.024 [-0.008, 0.062] | 0.055 | 0.73, 0.76 | -0.63 | 0.56 |
| flash (Gemini) | opus, qwen | cross family | A | 127 | 49 | 0.08 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.031, 0.031] | 0.050 | 0.73, 0.78 | -0.66 | 0.59 |
| flash (Gemini) | opus, qwen | cross family | B | 127 | 51 | 0.12 | 6 | 1.00 [1.00, 1.00] | 0.047 [0.016, 0.087] | 0.055 | 0.73, 0.78 | -0.66 | 0.59 |
| flash (Gemini) | opus, qwenon | cross family | A | 84 | 31 | 0.13 | 4 | 0.25 [0.00, 1.00] | -0.024 [-0.071, 0.024] | 0.050 | 0.71, 0.71 | -0.65 | 0.56 |
| flash (Gemini) | opus, qwenon | cross family | B | 84 | 37 | 0.16 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.060, 0.060] | 0.066 | 0.71, 0.71 | -0.65 | 0.56 |
| flash (Gemini) | gpt62sol, gpt6luna | both OpenAI | A | 174 | 75 | 0.19 | 14 | 0.21 [0.00, 0.46] | -0.046 [-0.087, -0.006] | 0.057 | 0.63, 0.66 | -0.54 | 0.47 |
| flash (Gemini) | gpt62sol, gpt6luna | both OpenAI | B | 174 | 68 | 0.16 | 11 | 0.64 [0.33, 0.92] | 0.017 [-0.017, 0.056] | 0.052 | 0.63, 0.66 | -0.54 | 0.47 |
| flash (Gemini) | gpt62sol, dsflash | cross family | A | 174 | 75 | 0.08 | 6 | 0.00 [0.00, 0.00] | -0.034 [-0.064, -0.011] | 0.057 | 0.63, 0.74 | -0.54 | 0.45 |
| flash (Gemini) | gpt62sol, dsflash | cross family | B | 174 | 68 | 0.09 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.029, 0.028] | 0.052 | 0.63, 0.74 | -0.54 | 0.45 |
| flash (Gemini) | gpt62sol, dspro | cross family | A | 174 | 75 | 0.07 | 5 | 0.20 [0.00, 0.67] | -0.017 [-0.045, 0.006] | 0.057 | 0.63, 0.76 | -0.56 | 0.50 |
| flash (Gemini) | gpt62sol, dspro | cross family | B | 174 | 68 | 0.04 | 3 | 0.67 [0.00, 1.00] | 0.006 [-0.012, 0.029] | 0.052 | 0.63, 0.76 | -0.56 | 0.50 |
| flash (Gemini) | gpt62sol, qwen | cross family | A | 173 | 75 | 0.11 | 8 | 0.25 [0.00, 0.60] | -0.023 [-0.057, 0.006] | 0.057 | 0.63, 0.76 | -0.60 | 0.52 |
| flash (Gemini) | gpt62sol, qwen | cross family | B | 173 | 67 | 0.12 | 8 | 0.75 [0.40, 1.00] | 0.023 [-0.006, 0.057] | 0.052 | 0.63, 0.76 | -0.60 | 0.52 |
| flash (Gemini) | gpt62sol, qwenon | cross family | A | 85 | 31 | 0.19 | 6 | 0.33 [0.00, 0.75] | -0.024 [-0.082, 0.024] | 0.049 | 0.67, 0.72 | -0.58 | 0.49 |
| flash (Gemini) | gpt62sol, qwenon | cross family | B | 85 | 38 | 0.18 | 7 | 0.57 [0.17, 1.00] | 0.012 [-0.047, 0.071] | 0.066 | 0.67, 0.72 | -0.58 | 0.49 |
| flash (Gemini) | gpt6luna, dsflash | cross family | A | 174 | 75 | 0.12 | 9 | 0.44 [0.11, 0.80] | -0.006 [-0.040, 0.029] | 0.057 | 0.66, 0.74 | -0.47 | 0.39 |
| flash (Gemini) | gpt6luna, dsflash | cross family | B | 174 | 68 | 0.13 | 9 | 0.56 [0.20, 0.89] | 0.006 [-0.029, 0.040] | 0.052 | 0.66, 0.74 | -0.47 | 0.39 |
| flash (Gemini) | gpt6luna, dspro | cross family | A | 174 | 75 | 0.11 | 8 | 0.50 [0.12, 0.88] | 0.000 [-0.034, 0.029] | 0.057 | 0.66, 0.76 | -0.50 | 0.44 |
| flash (Gemini) | gpt6luna, dspro | cross family | B | 174 | 68 | 0.10 | 7 | 0.71 [0.33, 1.00] | 0.017 [-0.011, 0.046] | 0.052 | 0.66, 0.76 | -0.50 | 0.44 |
| flash (Gemini) | gpt6luna, qwen | cross family | A | 173 | 75 | 0.15 | 11 | 0.36 [0.08, 0.70] | -0.017 [-0.052, 0.018] | 0.057 | 0.66, 0.76 | -0.53 | 0.47 |
| flash (Gemini) | gpt6luna, qwen | cross family | B | 173 | 67 | 0.13 | 9 | 0.89 [0.62, 1.00] | 0.040 [0.006, 0.076] | 0.052 | 0.66, 0.76 | -0.53 | 0.47 |
| flash (Gemini) | gpt6luna, qwenon | cross family | A | 85 | 31 | 0.19 | 6 | 0.33 [0.00, 0.80] | -0.024 [-0.082, 0.035] | 0.049 | 0.71, 0.72 | -0.52 | 0.44 |
| flash (Gemini) | gpt6luna, qwenon | cross family | B | 85 | 38 | 0.16 | 6 | 0.83 [0.50, 1.00] | 0.047 [0.000, 0.106] | 0.066 | 0.71, 0.72 | -0.52 | 0.44 |
| flash (Gemini) | dsflash, dspro | both DeepSeek | A | 174 | 75 | 0.20 | 15 | 0.53 [0.27, 0.80] | 0.006 [-0.040, 0.052] | 0.057 | 0.74, 0.76 | -0.49 | 0.42 |
| flash (Gemini) | dsflash, dspro | both DeepSeek | B | 174 | 68 | 0.18 | 12 | 0.58 [0.29, 0.88] | 0.011 [-0.023, 0.052] | 0.052 | 0.74, 0.76 | -0.49 | 0.42 |
| flash (Gemini) | dsflash, qwen | cross family | A | 173 | 75 | 0.12 | 9 | 0.44 [0.11, 0.78] | -0.006 [-0.041, 0.029] | 0.057 | 0.74, 0.76 | -0.54 | 0.45 |
| flash (Gemini) | dsflash, qwen | cross family | B | 173 | 67 | 0.10 | 7 | 0.86 [0.50, 1.00] | 0.029 [0.000, 0.063] | 0.052 | 0.74, 0.76 | -0.54 | 0.45 |
| flash (Gemini) | dsflash, qwenon | cross family | A | 85 | 31 | 0.10 | 3 | 0.00 [0.00, 0.00] | -0.035 [-0.082, 0.000] | 0.049 | 0.72, 0.72 | -0.52 | 0.42 |
| flash (Gemini) | dsflash, qwenon | cross family | B | 85 | 38 | 0.13 | 5 | 0.60 [0.00, 1.00] | 0.012 [-0.035, 0.059] | 0.066 | 0.72, 0.72 | -0.52 | 0.42 |
| flash (Gemini) | dspro, qwen | cross family | A | 173 | 75 | 0.12 | 9 | 0.44 [0.10, 0.80] | -0.006 [-0.041, 0.029] | 0.057 | 0.76, 0.76 | -0.56 | 0.51 |
| flash (Gemini) | dspro, qwen | cross family | B | 173 | 67 | 0.12 | 8 | 1.00 [1.00, 1.00] | 0.046 [0.017, 0.080] | 0.052 | 0.76, 0.76 | -0.56 | 0.51 |
| flash (Gemini) | dspro, qwenon | cross family | A | 85 | 31 | 0.10 | 3 | 0.33 [0.00, 1.00] | -0.012 [-0.047, 0.024] | 0.049 | 0.75, 0.72 | -0.59 | 0.51 |
| flash (Gemini) | dspro, qwenon | cross family | B | 85 | 38 | 0.11 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.024, 0.071] | 0.066 | 0.75, 0.72 | -0.59 | 0.51 |
| flash (Gemini) | qwen, qwenon | both Qwen | A | 85 | 31 | 0.16 | 5 | 0.40 [0.00, 1.00] | -0.012 [-0.059, 0.035] | 0.049 | 0.79, 0.72 | -0.60 | 0.52 |
| flash (Gemini) | qwen, qwenon | both Qwen | B | 85 | 38 | 0.16 | 6 | 0.83 [0.50, 1.00] | 0.047 [-0.012, 0.106] | 0.066 | 0.79, 0.72 | -0.60 | 0.52 |
| haiku (Claude) | flash, sonnet | cross family | A | 157 | 85 | 0.12 | 10 | 0.80 [0.50, 1.00] | 0.038 [0.000, 0.077] | 0.095 | 0.71, 0.77 | -0.66 | 0.59 |
| haiku (Claude) | flash, sonnet | cross family | B | 157 | 69 | 0.07 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.019, 0.038] | 0.071 | 0.71, 0.77 | -0.66 | 0.59 |
| haiku (Claude) | flash, opus | cross family | A | 126 | 64 | 0.14 | 9 | 0.67 [0.33, 1.00] | 0.024 [-0.024, 0.071] | 0.091 | 0.73, 0.74 | -0.67 | 0.58 |
| haiku (Claude) | flash, opus | cross family | B | 126 | 59 | 0.07 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.032, 0.032] | 0.072 | 0.73, 0.74 | -0.67 | 0.58 |
| haiku (Claude) | flash, gpt62sol | cross family | A | 172 | 92 | 0.12 | 11 | 0.45 [0.12, 0.75] | -0.006 [-0.046, 0.030] | 0.096 | 0.71, 0.63 | -0.59 | 0.50 |
| haiku (Claude) | flash, gpt62sol | cross family | B | 172 | 77 | 0.10 | 8 | 0.25 [0.00, 0.60] | -0.023 [-0.058, 0.006] | 0.071 | 0.71, 0.63 | -0.59 | 0.50 |
| haiku (Claude) | flash, gpt6luna | cross family | A | 172 | 92 | 0.12 | 11 | 0.64 [0.33, 0.90] | 0.017 [-0.023, 0.058] | 0.096 | 0.71, 0.66 | -0.58 | 0.49 |
| haiku (Claude) | flash, gpt6luna | cross family | B | 172 | 77 | 0.06 | 5 | 0.20 [0.00, 0.67] | -0.017 [-0.046, 0.006] | 0.071 | 0.71, 0.66 | -0.58 | 0.49 |
| haiku (Claude) | flash, dsflash | cross family | A | 172 | 92 | 0.12 | 11 | 0.64 [0.33, 0.91] | 0.017 [-0.023, 0.058] | 0.096 | 0.71, 0.74 | -0.59 | 0.53 |
| haiku (Claude) | flash, dsflash | cross family | B | 172 | 77 | 0.01 | 1 | 1.00 [1.00, 1.00] | 0.006 [0.000, 0.018] | 0.071 | 0.71, 0.74 | -0.59 | 0.53 |
| haiku (Claude) | flash, dspro | cross family | A | 172 | 92 | 0.12 | 11 | 0.73 [0.43, 1.00] | 0.029 [-0.011, 0.070] | 0.096 | 0.71, 0.77 | -0.60 | 0.56 |
| haiku (Claude) | flash, dspro | cross family | B | 172 | 77 | 0.03 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.017, 0.017] | 0.071 | 0.71, 0.77 | -0.60 | 0.56 |
| haiku (Claude) | flash, qwen | cross family | A | 171 | 91 | 0.14 | 13 | 0.77 [0.54, 1.00] | 0.041 [0.000, 0.088] | 0.095 | 0.71, 0.75 | -0.60 | 0.52 |
| haiku (Claude) | flash, qwen | cross family | B | 171 | 77 | 0.06 | 5 | 0.40 [0.00, 1.00] | -0.006 [-0.030, 0.018] | 0.072 | 0.71, 0.75 | -0.60 | 0.52 |
| haiku (Claude) | flash, qwenon | cross family | A | 84 | 42 | 0.14 | 6 | 0.67 [0.22, 1.00] | 0.024 [-0.036, 0.083] | 0.093 | 0.71, 0.71 | -0.66 | 0.57 |
| haiku (Claude) | flash, qwenon | cross family | B | 84 | 42 | 0.02 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.036, 0.000] | 0.074 | 0.71, 0.71 | -0.66 | 0.57 |
| haiku (Claude) | sonnet, opus | both Claude | A | 126 | 64 | 0.16 | 10 | 0.60 [0.27, 0.90] | 0.016 [-0.032, 0.063] | 0.091 | 0.79, 0.74 | -0.68 | 0.55 |
| haiku (Claude) | sonnet, opus | both Claude | B | 126 | 59 | 0.10 | 6 | 0.83 [0.50, 1.00] | 0.032 [0.000, 0.071] | 0.072 | 0.79, 0.74 | -0.68 | 0.55 |
| haiku (Claude) | sonnet, gpt62sol | cross family | A | 157 | 85 | 0.08 | 7 | 0.57 [0.14, 1.00] | 0.006 [-0.025, 0.044] | 0.095 | 0.77, 0.64 | -0.60 | 0.49 |
| haiku (Claude) | sonnet, gpt62sol | cross family | B | 157 | 69 | 0.10 | 7 | 0.71 [0.33, 1.00] | 0.019 [-0.013, 0.051] | 0.071 | 0.77, 0.64 | -0.60 | 0.49 |
| haiku (Claude) | sonnet, gpt6luna | cross family | A | 157 | 85 | 0.11 | 9 | 0.78 [0.44, 1.00] | 0.032 [-0.006, 0.070] | 0.095 | 0.77, 0.66 | -0.59 | 0.50 |
| haiku (Claude) | sonnet, gpt6luna | cross family | B | 157 | 69 | 0.07 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.019, 0.032] | 0.071 | 0.77, 0.66 | -0.59 | 0.50 |
| haiku (Claude) | sonnet, dsflash | cross family | A | 157 | 85 | 0.11 | 9 | 0.67 [0.33, 1.00] | 0.019 [-0.013, 0.058] | 0.095 | 0.77, 0.73 | -0.60 | 0.53 |
| haiku (Claude) | sonnet, dsflash | cross family | B | 157 | 69 | 0.09 | 6 | 1.00 [1.00, 1.00] | 0.038 [0.013, 0.070] | 0.071 | 0.77, 0.73 | -0.60 | 0.53 |
| haiku (Claude) | sonnet, dspro | cross family | A | 157 | 85 | 0.12 | 10 | 0.70 [0.38, 1.00] | 0.025 [-0.013, 0.070] | 0.095 | 0.77, 0.75 | -0.62 | 0.57 |
| haiku (Claude) | sonnet, dspro | cross family | B | 157 | 69 | 0.06 | 4 | 1.00 [1.00, 1.00] | 0.025 [0.006, 0.051] | 0.071 | 0.77, 0.75 | -0.62 | 0.57 |
| haiku (Claude) | sonnet, qwen | cross family | A | 157 | 85 | 0.12 | 10 | 0.80 [0.50, 1.00] | 0.038 [0.000, 0.077] | 0.095 | 0.77, 0.75 | -0.61 | 0.52 |
| haiku (Claude) | sonnet, qwen | cross family | B | 157 | 69 | 0.10 | 7 | 0.86 [0.50, 1.00] | 0.032 [0.000, 0.064] | 0.071 | 0.77, 0.75 | -0.61 | 0.52 |
| haiku (Claude) | sonnet, qwenon | cross family | A | 83 | 42 | 0.12 | 5 | 0.80 [0.33, 1.00] | 0.036 [-0.012, 0.096] | 0.094 | 0.80, 0.71 | -0.68 | 0.57 |
| haiku (Claude) | sonnet, qwenon | cross family | B | 83 | 41 | 0.02 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.036] | 0.071 | 0.80, 0.71 | -0.68 | 0.57 |
| haiku (Claude) | opus, gpt62sol | cross family | A | 126 | 64 | 0.12 | 8 | 0.50 [0.14, 0.86] | 0.000 [-0.040, 0.047] | 0.091 | 0.74, 0.67 | -0.63 | 0.50 |
| haiku (Claude) | opus, gpt62sol | cross family | B | 126 | 59 | 0.15 | 9 | 0.56 [0.20, 0.89] | 0.008 [-0.040, 0.056] | 0.072 | 0.74, 0.67 | -0.63 | 0.50 |
| haiku (Claude) | opus, gpt6luna | cross family | A | 126 | 64 | 0.12 | 8 | 0.62 [0.22, 1.00] | 0.016 [-0.024, 0.056] | 0.091 | 0.74, 0.70 | -0.62 | 0.51 |
| haiku (Claude) | opus, gpt6luna | cross family | B | 126 | 59 | 0.08 | 5 | 0.60 [0.00, 1.00] | 0.008 [-0.024, 0.040] | 0.072 | 0.74, 0.70 | -0.62 | 0.51 |
| haiku (Claude) | opus, dsflash | cross family | A | 126 | 64 | 0.14 | 9 | 0.56 [0.20, 0.89] | 0.008 [-0.039, 0.056] | 0.091 | 0.74, 0.72 | -0.61 | 0.49 |
| haiku (Claude) | opus, dsflash | cross family | B | 126 | 59 | 0.08 | 5 | 0.80 [0.33, 1.00] | 0.024 [-0.008, 0.063] | 0.072 | 0.74, 0.72 | -0.61 | 0.49 |
| haiku (Claude) | opus, dspro | cross family | A | 126 | 64 | 0.11 | 7 | 0.71 [0.33, 1.00] | 0.024 [-0.016, 0.064] | 0.091 | 0.74, 0.75 | -0.63 | 0.54 |
| haiku (Claude) | opus, dspro | cross family | B | 126 | 59 | 0.07 | 4 | 0.75 [0.00, 1.00] | 0.016 [-0.016, 0.048] | 0.072 | 0.74, 0.75 | -0.63 | 0.54 |
| haiku (Claude) | opus, qwen | cross family | A | 126 | 64 | 0.14 | 9 | 0.78 [0.50, 1.00] | 0.040 [-0.008, 0.088] | 0.091 | 0.74, 0.78 | -0.62 | 0.49 |
| haiku (Claude) | opus, qwen | cross family | B | 126 | 59 | 0.12 | 7 | 0.71 [0.33, 1.00] | 0.024 [-0.016, 0.063] | 0.072 | 0.74, 0.78 | -0.62 | 0.49 |
| haiku (Claude) | opus, qwenon | cross family | A | 83 | 42 | 0.17 | 7 | 0.71 [0.33, 1.00] | 0.036 [-0.024, 0.096] | 0.094 | 0.72, 0.71 | -0.68 | 0.58 |
| haiku (Claude) | opus, qwenon | cross family | B | 83 | 41 | 0.10 | 4 | 0.25 [0.00, 0.95] | -0.024 [-0.072, 0.012] | 0.071 | 0.72, 0.71 | -0.68 | 0.58 |
| haiku (Claude) | gpt62sol, gpt6luna | both OpenAI | A | 172 | 92 | 0.21 | 19 | 0.37 [0.16, 0.58] | -0.029 [-0.081, 0.023] | 0.096 | 0.63, 0.66 | -0.53 | 0.41 |
| haiku (Claude) | gpt62sol, gpt6luna | both OpenAI | B | 172 | 77 | 0.14 | 11 | 0.55 [0.23, 0.88] | 0.006 [-0.029, 0.046] | 0.071 | 0.63, 0.66 | -0.53 | 0.41 |
| haiku (Claude) | gpt62sol, dsflash | cross family | A | 172 | 92 | 0.09 | 8 | 0.38 [0.00, 0.75] | -0.012 [-0.041, 0.018] | 0.096 | 0.63, 0.74 | -0.54 | 0.44 |
| haiku (Claude) | gpt62sol, dsflash | cross family | B | 172 | 77 | 0.08 | 6 | 0.67 [0.20, 1.00] | 0.012 [-0.017, 0.040] | 0.071 | 0.63, 0.74 | -0.54 | 0.44 |
| haiku (Claude) | gpt62sol, dspro | cross family | A | 172 | 92 | 0.08 | 7 | 0.57 [0.17, 1.00] | 0.006 [-0.023, 0.035] | 0.096 | 0.63, 0.77 | -0.55 | 0.47 |
| haiku (Claude) | gpt62sol, dspro | cross family | B | 172 | 77 | 0.04 | 3 | 0.67 [0.00, 1.00] | 0.006 [-0.012, 0.024] | 0.071 | 0.63, 0.77 | -0.55 | 0.47 |
| haiku (Claude) | gpt62sol, qwen | cross family | A | 171 | 91 | 0.13 | 12 | 0.58 [0.29, 0.88] | 0.012 [-0.029, 0.053] | 0.095 | 0.63, 0.75 | -0.54 | 0.43 |
| haiku (Claude) | gpt62sol, qwen | cross family | B | 171 | 77 | 0.14 | 11 | 0.64 [0.33, 0.92] | 0.018 [-0.018, 0.053] | 0.072 | 0.63, 0.75 | -0.54 | 0.43 |
| haiku (Claude) | gpt62sol, qwenon | cross family | A | 84 | 42 | 0.19 | 8 | 0.50 [0.12, 0.88] | 0.000 [-0.071, 0.060] | 0.093 | 0.67, 0.71 | -0.63 | 0.53 |
| haiku (Claude) | gpt62sol, qwenon | cross family | B | 84 | 42 | 0.12 | 5 | 0.40 [0.00, 1.00] | -0.012 [-0.071, 0.036] | 0.074 | 0.67, 0.71 | -0.63 | 0.53 |
| haiku (Claude) | gpt6luna, dsflash | cross family | A | 172 | 92 | 0.11 | 10 | 0.60 [0.25, 0.92] | 0.012 [-0.023, 0.047] | 0.096 | 0.66, 0.74 | -0.52 | 0.44 |
| haiku (Claude) | gpt6luna, dsflash | cross family | B | 172 | 77 | 0.06 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.018, 0.034] | 0.071 | 0.66, 0.74 | -0.52 | 0.44 |
| haiku (Claude) | gpt6luna, dspro | cross family | A | 172 | 92 | 0.12 | 11 | 0.73 [0.42, 1.00] | 0.029 [-0.006, 0.070] | 0.096 | 0.66, 0.77 | -0.54 | 0.47 |
| haiku (Claude) | gpt6luna, dspro | cross family | B | 172 | 77 | 0.04 | 3 | 0.67 [0.00, 1.00] | 0.006 [-0.012, 0.024] | 0.071 | 0.66, 0.77 | -0.54 | 0.47 |
| haiku (Claude) | gpt6luna, qwen | cross family | A | 171 | 91 | 0.16 | 15 | 0.60 [0.33, 0.85] | 0.018 [-0.029, 0.064] | 0.095 | 0.66, 0.75 | -0.53 | 0.43 |
| haiku (Claude) | gpt6luna, qwen | cross family | B | 171 | 77 | 0.12 | 9 | 0.78 [0.44, 1.00] | 0.029 [-0.006, 0.064] | 0.072 | 0.66, 0.75 | -0.53 | 0.43 |
| haiku (Claude) | gpt6luna, qwenon | cross family | A | 84 | 42 | 0.17 | 7 | 0.57 [0.12, 1.00] | 0.012 [-0.048, 0.071] | 0.093 | 0.71, 0.71 | -0.62 | 0.52 |
| haiku (Claude) | gpt6luna, qwenon | cross family | B | 84 | 42 | 0.07 | 3 | 0.67 [0.00, 1.00] | 0.012 [-0.024, 0.060] | 0.074 | 0.71, 0.71 | -0.62 | 0.52 |
| haiku (Claude) | dsflash, dspro | both DeepSeek | A | 172 | 92 | 0.16 | 15 | 0.67 [0.40, 0.90] | 0.029 [-0.012, 0.075] | 0.096 | 0.74, 0.77 | -0.55 | 0.50 |
| haiku (Claude) | dsflash, dspro | both DeepSeek | B | 172 | 77 | 0.10 | 8 | 0.75 [0.40, 1.00] | 0.023 [-0.006, 0.058] | 0.071 | 0.74, 0.77 | -0.55 | 0.50 |
| haiku (Claude) | dsflash, qwen | cross family | A | 171 | 91 | 0.11 | 10 | 0.60 [0.25, 0.92] | 0.012 [-0.024, 0.047] | 0.095 | 0.74, 0.75 | -0.54 | 0.46 |
| haiku (Claude) | dsflash, qwen | cross family | B | 171 | 77 | 0.08 | 6 | 0.83 [0.50, 1.00] | 0.023 [0.000, 0.053] | 0.072 | 0.74, 0.75 | -0.54 | 0.46 |
| haiku (Claude) | dsflash, qwenon | cross family | A | 84 | 42 | 0.12 | 5 | 0.60 [0.00, 1.00] | 0.012 [-0.036, 0.071] | 0.093 | 0.71, 0.71 | -0.58 | 0.46 |
| haiku (Claude) | dsflash, qwenon | cross family | B | 84 | 42 | 0.07 | 3 | 0.67 [0.00, 1.00] | 0.012 [-0.024, 0.060] | 0.074 | 0.71, 0.71 | -0.58 | 0.46 |
| haiku (Claude) | dspro, qwen | cross family | A | 171 | 91 | 0.13 | 12 | 0.67 [0.38, 0.92] | 0.023 [-0.017, 0.064] | 0.095 | 0.77, 0.75 | -0.55 | 0.49 |
| haiku (Claude) | dspro, qwen | cross family | B | 171 | 77 | 0.09 | 7 | 0.86 [0.50, 1.00] | 0.029 [0.000, 0.064] | 0.072 | 0.77, 0.75 | -0.55 | 0.49 |
| haiku (Claude) | dspro, qwenon | cross family | A | 84 | 42 | 0.10 | 4 | 1.00 [1.00, 1.00] | 0.048 [0.012, 0.095] | 0.093 | 0.75, 0.71 | -0.63 | 0.56 |
| haiku (Claude) | dspro, qwenon | cross family | B | 84 | 42 | 0.05 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.036, 0.036] | 0.074 | 0.75, 0.71 | -0.63 | 0.56 |
| haiku (Claude) | qwen, qwenon | both Qwen | A | 84 | 42 | 0.17 | 7 | 0.86 [0.50, 1.00] | 0.060 [0.000, 0.119] | 0.093 | 0.79, 0.71 | -0.61 | 0.51 |
| haiku (Claude) | qwen, qwenon | both Qwen | B | 84 | 42 | 0.12 | 5 | 0.60 [0.00, 1.00] | 0.012 [-0.036, 0.060] | 0.074 | 0.79, 0.71 | -0.61 | 0.51 |
| sonnet (Claude) | flash, haiku | cross family | A | 157 | 83 | 0.11 | 9 | 0.11 [0.00, 0.38] | -0.045 [-0.083, -0.006] | 0.086 | 0.71, 0.70 | -0.69 | 0.60 |
| sonnet (Claude) | flash, haiku | cross family | B | 157 | 69 | 0.07 | 5 | 0.80 [0.33, 1.00] | 0.019 [-0.006, 0.045] | 0.067 | 0.71, 0.70 | -0.69 | 0.60 |
| sonnet (Claude) | flash, opus | cross family | A | 127 | 63 | 0.08 | 5 | 0.00 [0.00, 0.00] | -0.039 [-0.079, -0.008] | 0.081 | 0.73, 0.73 | -0.72 | 0.66 |
| sonnet (Claude) | flash, opus | cross family | B | 127 | 60 | 0.05 | 3 | 0.33 [0.00, 1.00] | -0.008 [-0.039, 0.016] | 0.070 | 0.73, 0.73 | -0.72 | 0.66 |
| sonnet (Claude) | flash, gpt62sol | cross family | A | 158 | 84 | 0.08 | 7 | 0.00 [0.00, 0.00] | -0.044 [-0.082, -0.013] | 0.087 | 0.72, 0.64 | -0.66 | 0.53 |
| sonnet (Claude) | flash, gpt62sol | cross family | B | 158 | 69 | 0.10 | 7 | 0.43 [0.00, 0.82] | -0.006 [-0.038, 0.025] | 0.067 | 0.72, 0.64 | -0.66 | 0.53 |
| sonnet (Claude) | flash, gpt6luna | cross family | A | 158 | 84 | 0.08 | 7 | 0.14 [0.00, 0.50] | -0.032 [-0.069, 0.000] | 0.087 | 0.72, 0.66 | -0.63 | 0.52 |
| sonnet (Claude) | flash, gpt6luna | cross family | B | 158 | 69 | 0.09 | 6 | 0.67 [0.20, 1.00] | 0.013 [-0.019, 0.044] | 0.067 | 0.72, 0.66 | -0.63 | 0.52 |
| sonnet (Claude) | flash, dsflash | cross family | A | 158 | 84 | 0.07 | 6 | 0.17 [0.00, 0.57] | -0.025 [-0.057, 0.006] | 0.087 | 0.72, 0.73 | -0.61 | 0.54 |
| sonnet (Claude) | flash, dsflash | cross family | B | 158 | 69 | 0.03 | 2 | 1.00 [1.00, 1.00] | 0.013 [0.000, 0.032] | 0.067 | 0.72, 0.73 | -0.61 | 0.54 |
| sonnet (Claude) | flash, dspro | cross family | A | 158 | 84 | 0.08 | 7 | 0.14 [0.00, 0.50] | -0.032 [-0.064, 0.000] | 0.087 | 0.72, 0.75 | -0.63 | 0.56 |
| sonnet (Claude) | flash, dspro | cross family | B | 158 | 69 | 0.04 | 3 | 0.67 [0.00, 1.00] | 0.006 [-0.013, 0.031] | 0.067 | 0.72, 0.75 | -0.63 | 0.56 |
| sonnet (Claude) | flash, qwen | cross family | A | 158 | 84 | 0.08 | 7 | 0.29 [0.00, 0.67] | -0.019 [-0.051, 0.013] | 0.087 | 0.72, 0.75 | -0.66 | 0.56 |
| sonnet (Claude) | flash, qwen | cross family | B | 158 | 69 | 0.07 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.019, 0.032] | 0.067 | 0.72, 0.75 | -0.66 | 0.56 |
| sonnet (Claude) | flash, qwenon | cross family | A | 84 | 41 | 0.12 | 5 | 0.00 [0.00, 0.00] | -0.060 [-0.119, -0.012] | 0.083 | 0.73, 0.71 | -0.67 | 0.51 |
| sonnet (Claude) | flash, qwenon | cross family | B | 84 | 43 | 0.09 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.048, 0.048] | 0.073 | 0.73, 0.71 | -0.67 | 0.51 |
| sonnet (Claude) | haiku, opus | both Claude | A | 126 | 62 | 0.06 | 4 | 0.00 [0.00, 0.00] | -0.032 [-0.064, -0.008] | 0.080 | 0.71, 0.74 | -0.72 | 0.66 |
| sonnet (Claude) | haiku, opus | both Claude | B | 126 | 60 | 0.03 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.024, 0.024] | 0.070 | 0.71, 0.74 | -0.72 | 0.66 |
| sonnet (Claude) | haiku, gpt62sol | cross family | A | 157 | 83 | 0.07 | 6 | 0.00 [0.00, 0.00] | -0.038 [-0.070, -0.013] | 0.086 | 0.70, 0.64 | -0.64 | 0.50 |
| sonnet (Claude) | haiku, gpt62sol | cross family | B | 157 | 69 | 0.10 | 7 | 0.43 [0.00, 0.83] | -0.006 [-0.038, 0.025] | 0.067 | 0.70, 0.64 | -0.64 | 0.50 |
| sonnet (Claude) | haiku, gpt6luna | cross family | A | 157 | 83 | 0.11 | 9 | 0.11 [0.00, 0.38] | -0.045 [-0.083, -0.013] | 0.086 | 0.70, 0.66 | -0.61 | 0.49 |
| sonnet (Claude) | haiku, gpt6luna | cross family | B | 157 | 69 | 0.09 | 6 | 0.67 [0.20, 1.00] | 0.013 [-0.019, 0.045] | 0.067 | 0.70, 0.66 | -0.61 | 0.49 |
| sonnet (Claude) | haiku, dsflash | cross family | A | 157 | 83 | 0.10 | 8 | 0.38 [0.00, 0.75] | -0.013 [-0.051, 0.019] | 0.086 | 0.70, 0.73 | -0.60 | 0.51 |
| sonnet (Claude) | haiku, dsflash | cross family | B | 157 | 69 | 0.07 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.019, 0.032] | 0.067 | 0.70, 0.73 | -0.60 | 0.51 |
| sonnet (Claude) | haiku, dspro | cross family | A | 157 | 83 | 0.12 | 10 | 0.30 [0.00, 0.62] | -0.025 [-0.064, 0.013] | 0.086 | 0.70, 0.75 | -0.61 | 0.53 |
| sonnet (Claude) | haiku, dspro | cross family | B | 157 | 69 | 0.07 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.019, 0.038] | 0.067 | 0.70, 0.75 | -0.61 | 0.53 |
| sonnet (Claude) | haiku, qwen | cross family | A | 157 | 83 | 0.08 | 7 | 0.29 [0.00, 0.67] | -0.019 [-0.051, 0.013] | 0.086 | 0.70, 0.75 | -0.65 | 0.53 |
| sonnet (Claude) | haiku, qwen | cross family | B | 157 | 69 | 0.07 | 5 | 0.80 [0.33, 1.00] | 0.019 [-0.006, 0.051] | 0.067 | 0.70, 0.75 | -0.65 | 0.53 |
| sonnet (Claude) | haiku, qwenon | cross family | A | 83 | 40 | 0.10 | 4 | 0.00 [0.00, 0.00] | -0.048 [-0.096, -0.012] | 0.082 | 0.71, 0.71 | -0.70 | 0.57 |
| sonnet (Claude) | haiku, qwenon | cross family | B | 83 | 43 | 0.07 | 3 | 0.67 [0.00, 1.00] | 0.012 [-0.024, 0.048] | 0.073 | 0.71, 0.71 | -0.70 | 0.57 |
| sonnet (Claude) | opus, gpt62sol | cross family | A | 127 | 63 | 0.08 | 5 | 0.20 [0.00, 0.67] | -0.024 [-0.062, 0.008] | 0.081 | 0.73, 0.67 | -0.70 | 0.61 |
| sonnet (Claude) | opus, gpt62sol | cross family | B | 127 | 60 | 0.10 | 6 | 0.33 [0.00, 0.80] | -0.016 [-0.055, 0.023] | 0.070 | 0.73, 0.67 | -0.70 | 0.61 |
| sonnet (Claude) | opus, gpt6luna | cross family | A | 127 | 63 | 0.10 | 6 | 0.17 [0.00, 0.50] | -0.031 [-0.071, 0.000] | 0.081 | 0.73, 0.69 | -0.65 | 0.59 |
| sonnet (Claude) | opus, gpt6luna | cross family | B | 127 | 60 | 0.05 | 3 | 0.67 [0.00, 1.00] | 0.008 [-0.016, 0.039] | 0.070 | 0.73, 0.69 | -0.65 | 0.59 |
| sonnet (Claude) | opus, dsflash | cross family | A | 127 | 63 | 0.08 | 5 | 0.00 [0.00, 0.00] | -0.039 [-0.078, -0.008] | 0.081 | 0.73, 0.72 | -0.64 | 0.59 |
| sonnet (Claude) | opus, dsflash | cross family | B | 127 | 60 | 0.02 | 1 | 0.00 [0.00, 0.00] | -0.008 [-0.024, 0.000] | 0.070 | 0.73, 0.72 | -0.64 | 0.59 |
| sonnet (Claude) | opus, dspro | cross family | A | 127 | 63 | 0.06 | 4 | 0.00 [0.00, 0.00] | -0.031 [-0.063, -0.008] | 0.081 | 0.73, 0.76 | -0.65 | 0.62 |
| sonnet (Claude) | opus, dspro | cross family | B | 127 | 60 | 0.02 | 1 | 0.00 [0.00, 0.00] | -0.008 [-0.024, 0.000] | 0.070 | 0.73, 0.76 | -0.65 | 0.62 |
| sonnet (Claude) | opus, qwen | cross family | A | 127 | 63 | 0.08 | 5 | 0.20 [0.00, 0.67] | -0.024 [-0.062, 0.008] | 0.081 | 0.73, 0.78 | -0.67 | 0.59 |
| sonnet (Claude) | opus, qwen | cross family | B | 127 | 60 | 0.05 | 3 | 0.33 [0.00, 1.00] | -0.008 [-0.032, 0.016] | 0.070 | 0.73, 0.78 | -0.67 | 0.59 |
| sonnet (Claude) | opus, qwenon | cross family | A | 84 | 41 | 0.12 | 5 | 0.20 [0.00, 0.67] | -0.036 [-0.095, 0.012] | 0.083 | 0.71, 0.71 | -0.72 | 0.60 |
| sonnet (Claude) | opus, qwenon | cross family | B | 84 | 43 | 0.12 | 5 | 0.20 [0.00, 0.67] | -0.036 [-0.095, 0.012] | 0.073 | 0.71, 0.71 | -0.72 | 0.60 |
| sonnet (Claude) | gpt62sol, gpt6luna | both OpenAI | A | 158 | 84 | 0.20 | 17 | 0.18 [0.00, 0.38] | -0.070 [-0.126, -0.019] | 0.087 | 0.64, 0.66 | -0.58 | 0.42 |
| sonnet (Claude) | gpt62sol, gpt6luna | both OpenAI | B | 158 | 69 | 0.14 | 10 | 0.60 [0.29, 0.90] | 0.013 [-0.025, 0.051] | 0.067 | 0.64, 0.66 | -0.58 | 0.42 |
| sonnet (Claude) | gpt62sol, dsflash | cross family | A | 158 | 84 | 0.06 | 5 | 0.00 [0.00, 0.00] | -0.032 [-0.063, -0.006] | 0.087 | 0.64, 0.73 | -0.57 | 0.44 |
| sonnet (Claude) | gpt62sol, dsflash | cross family | B | 158 | 69 | 0.07 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.019, 0.038] | 0.067 | 0.64, 0.73 | -0.57 | 0.44 |
| sonnet (Claude) | gpt62sol, dspro | cross family | A | 158 | 84 | 0.07 | 6 | 0.17 [0.00, 0.50] | -0.025 [-0.057, 0.000] | 0.087 | 0.64, 0.75 | -0.58 | 0.47 |
| sonnet (Claude) | gpt62sol, dspro | cross family | B | 158 | 69 | 0.03 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.019, 0.019] | 0.067 | 0.64, 0.75 | -0.58 | 0.47 |
| sonnet (Claude) | gpt62sol, qwen | cross family | A | 158 | 84 | 0.12 | 10 | 0.20 [0.00, 0.50] | -0.038 [-0.076, 0.000] | 0.087 | 0.64, 0.75 | -0.61 | 0.47 |
| sonnet (Claude) | gpt62sol, qwen | cross family | B | 158 | 69 | 0.10 | 7 | 0.57 [0.12, 1.00] | 0.006 [-0.025, 0.038] | 0.067 | 0.64, 0.75 | -0.61 | 0.47 |
| sonnet (Claude) | gpt62sol, qwenon | cross family | A | 84 | 41 | 0.22 | 9 | 0.22 [0.00, 0.56] | -0.060 [-0.131, 0.012] | 0.083 | 0.68, 0.71 | -0.66 | 0.47 |
| sonnet (Claude) | gpt62sol, qwenon | cross family | B | 84 | 43 | 0.14 | 6 | 0.33 [0.00, 0.80] | -0.024 [-0.083, 0.024] | 0.073 | 0.68, 0.71 | -0.66 | 0.47 |
| sonnet (Claude) | gpt6luna, dsflash | cross family | A | 158 | 84 | 0.07 | 6 | 0.17 [0.00, 0.50] | -0.025 [-0.057, 0.006] | 0.087 | 0.66, 0.73 | -0.53 | 0.43 |
| sonnet (Claude) | gpt6luna, dsflash | cross family | B | 158 | 69 | 0.09 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.031, 0.025] | 0.067 | 0.66, 0.73 | -0.53 | 0.43 |
| sonnet (Claude) | gpt6luna, dspro | cross family | A | 158 | 84 | 0.10 | 8 | 0.25 [0.00, 0.60] | -0.025 [-0.063, 0.006] | 0.087 | 0.66, 0.75 | -0.55 | 0.45 |
| sonnet (Claude) | gpt6luna, dspro | cross family | B | 158 | 69 | 0.06 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.025, 0.025] | 0.067 | 0.66, 0.75 | -0.55 | 0.45 |
| sonnet (Claude) | gpt6luna, qwen | cross family | A | 158 | 84 | 0.14 | 12 | 0.25 [0.00, 0.53] | -0.038 [-0.082, 0.000] | 0.087 | 0.66, 0.75 | -0.58 | 0.45 |
| sonnet (Claude) | gpt6luna, qwen | cross family | B | 158 | 69 | 0.10 | 7 | 0.86 [0.50, 1.00] | 0.032 [0.000, 0.069] | 0.067 | 0.66, 0.75 | -0.58 | 0.45 |
| sonnet (Claude) | gpt6luna, qwenon | cross family | A | 84 | 41 | 0.20 | 8 | 0.25 [0.00, 0.60] | -0.048 [-0.119, 0.012] | 0.083 | 0.70, 0.71 | -0.59 | 0.43 |
| sonnet (Claude) | gpt6luna, qwenon | cross family | B | 84 | 43 | 0.09 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.024, 0.071] | 0.073 | 0.70, 0.71 | -0.59 | 0.43 |
| sonnet (Claude) | dsflash, dspro | both DeepSeek | A | 158 | 84 | 0.17 | 14 | 0.36 [0.10, 0.64] | -0.025 [-0.070, 0.019] | 0.087 | 0.73, 0.75 | -0.54 | 0.47 |
| sonnet (Claude) | dsflash, dspro | both DeepSeek | B | 158 | 69 | 0.09 | 6 | 0.33 [0.00, 0.75] | -0.013 [-0.045, 0.013] | 0.067 | 0.73, 0.75 | -0.54 | 0.47 |
| sonnet (Claude) | dsflash, qwen | cross family | A | 158 | 84 | 0.10 | 8 | 0.25 [0.00, 0.62] | -0.025 [-0.063, 0.006] | 0.087 | 0.73, 0.75 | -0.57 | 0.47 |
| sonnet (Claude) | dsflash, qwen | cross family | B | 158 | 69 | 0.04 | 3 | 0.67 [0.00, 1.00] | 0.006 [-0.013, 0.031] | 0.067 | 0.73, 0.75 | -0.57 | 0.47 |
| sonnet (Claude) | dsflash, qwenon | cross family | A | 84 | 41 | 0.07 | 3 | 0.00 [0.00, 0.00] | -0.036 [-0.083, 0.000] | 0.083 | 0.71, 0.71 | -0.60 | 0.50 |
| sonnet (Claude) | dsflash, qwenon | cross family | B | 84 | 43 | 0.02 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.036, 0.000] | 0.073 | 0.71, 0.71 | -0.60 | 0.50 |
| sonnet (Claude) | dspro, qwen | cross family | A | 158 | 84 | 0.11 | 9 | 0.33 [0.00, 0.67] | -0.019 [-0.057, 0.019] | 0.087 | 0.75, 0.75 | -0.58 | 0.49 |
| sonnet (Claude) | dspro, qwen | cross family | B | 158 | 69 | 0.07 | 5 | 0.80 [0.33, 1.00] | 0.019 [-0.006, 0.050] | 0.067 | 0.75, 0.75 | -0.58 | 0.49 |
| sonnet (Claude) | dspro, qwenon | cross family | A | 84 | 41 | 0.10 | 4 | 0.25 [0.00, 1.00] | -0.024 [-0.071, 0.024] | 0.083 | 0.75, 0.71 | -0.61 | 0.50 |
| sonnet (Claude) | dspro, qwenon | cross family | B | 84 | 43 | 0.05 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.036, 0.036] | 0.073 | 0.75, 0.71 | -0.61 | 0.50 |
| sonnet (Claude) | qwen, qwenon | both Qwen | A | 84 | 41 | 0.17 | 7 | 0.29 [0.00, 0.67] | -0.036 [-0.095, 0.024] | 0.083 | 0.79, 0.71 | -0.62 | 0.42 |
| sonnet (Claude) | qwen, qwenon | both Qwen | B | 84 | 43 | 0.12 | 5 | 0.40 [0.00, 1.00] | -0.012 [-0.060, 0.036] | 0.073 | 0.79, 0.71 | -0.62 | 0.42 |
| opus (Claude) | flash, haiku | cross family | A | 126 | 61 | 0.11 | 7 | 0.29 [0.00, 0.67] | -0.024 [-0.064, 0.016] | 0.076 | 0.73, 0.71 | -0.66 | 0.58 |
| opus (Claude) | flash, haiku | cross family | B | 126 | 62 | 0.06 | 4 | 0.75 [0.00, 1.00] | 0.016 [-0.016, 0.048] | 0.069 | 0.73, 0.71 | -0.66 | 0.58 |
| opus (Claude) | flash, sonnet | cross family | A | 127 | 61 | 0.08 | 5 | 0.60 [0.00, 1.00] | 0.008 [-0.024, 0.040] | 0.076 | 0.73, 0.80 | -0.71 | 0.63 |
| opus (Claude) | flash, sonnet | cross family | B | 127 | 63 | 0.05 | 3 | 0.67 [0.00, 1.00] | 0.008 [-0.016, 0.039] | 0.070 | 0.73, 0.80 | -0.71 | 0.63 |
| opus (Claude) | flash, gpt62sol | cross family | A | 127 | 61 | 0.05 | 3 | 0.00 [0.00, 0.00] | -0.024 [-0.055, 0.000] | 0.076 | 0.73, 0.67 | -0.66 | 0.62 |
| opus (Claude) | flash, gpt62sol | cross family | B | 127 | 63 | 0.05 | 3 | 0.67 [0.00, 1.00] | 0.008 [-0.016, 0.032] | 0.070 | 0.73, 0.67 | -0.66 | 0.62 |
| opus (Claude) | flash, gpt6luna | cross family | A | 127 | 61 | 0.08 | 5 | 0.60 [0.00, 1.00] | 0.008 [-0.024, 0.046] | 0.076 | 0.73, 0.69 | -0.61 | 0.56 |
| opus (Claude) | flash, gpt6luna | cross family | B | 127 | 63 | 0.03 | 2 | 1.00 [1.00, 1.00] | 0.016 [0.000, 0.039] | 0.070 | 0.73, 0.69 | -0.61 | 0.56 |
| opus (Claude) | flash, dsflash | cross family | A | 127 | 61 | 0.08 | 5 | 0.40 [0.00, 1.00] | -0.008 [-0.040, 0.024] | 0.076 | 0.73, 0.72 | -0.60 | 0.51 |
| opus (Claude) | flash, dsflash | cross family | B | 127 | 63 | 0.05 | 3 | 0.67 [0.00, 1.00] | 0.008 [-0.016, 0.032] | 0.070 | 0.73, 0.72 | -0.60 | 0.51 |
| opus (Claude) | flash, dspro | cross family | A | 127 | 61 | 0.11 | 7 | 0.43 [0.00, 0.88] | -0.008 [-0.047, 0.032] | 0.076 | 0.73, 0.76 | -0.62 | 0.52 |
| opus (Claude) | flash, dspro | cross family | B | 127 | 63 | 0.06 | 4 | 0.75 [0.00, 1.00] | 0.016 [-0.016, 0.048] | 0.070 | 0.73, 0.76 | -0.62 | 0.52 |
| opus (Claude) | flash, qwen | cross family | A | 127 | 61 | 0.08 | 5 | 0.80 [0.33, 1.00] | 0.024 [-0.008, 0.062] | 0.076 | 0.73, 0.78 | -0.65 | 0.59 |
| opus (Claude) | flash, qwen | cross family | B | 127 | 63 | 0.06 | 4 | 1.00 [1.00, 1.00] | 0.031 [0.008, 0.063] | 0.070 | 0.73, 0.78 | -0.65 | 0.59 |
| opus (Claude) | flash, qwenon | cross family | A | 84 | 39 | 0.08 | 3 | 0.00 [0.00, 0.00] | -0.036 [-0.083, 0.000] | 0.076 | 0.73, 0.71 | -0.69 | 0.63 |
| opus (Claude) | flash, qwenon | cross family | B | 84 | 45 | 0.04 | 2 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.060] | 0.072 | 0.73, 0.71 | -0.69 | 0.63 |
| opus (Claude) | haiku, sonnet | both Claude | A | 126 | 61 | 0.08 | 5 | 0.60 [0.00, 1.00] | 0.008 [-0.024, 0.048] | 0.076 | 0.71, 0.79 | -0.68 | 0.61 |
| opus (Claude) | haiku, sonnet | both Claude | B | 126 | 62 | 0.05 | 3 | 0.67 [0.00, 1.00] | 0.008 [-0.016, 0.039] | 0.069 | 0.71, 0.79 | -0.68 | 0.61 |
| opus (Claude) | haiku, gpt62sol | cross family | A | 126 | 61 | 0.02 | 1 | 0.00 [0.00, 0.00] | -0.008 [-0.024, 0.000] | 0.076 | 0.71, 0.67 | -0.64 | 0.60 |
| opus (Claude) | haiku, gpt62sol | cross family | B | 126 | 62 | 0.08 | 5 | 0.40 [0.00, 1.00] | -0.008 [-0.040, 0.024] | 0.069 | 0.71, 0.67 | -0.64 | 0.60 |
| opus (Claude) | haiku, gpt6luna | cross family | A | 126 | 61 | 0.08 | 5 | 0.40 [0.00, 1.00] | -0.008 [-0.040, 0.024] | 0.076 | 0.71, 0.70 | -0.57 | 0.53 |
| opus (Claude) | haiku, gpt6luna | cross family | B | 126 | 62 | 0.08 | 5 | 0.60 [0.00, 1.00] | 0.008 [-0.024, 0.040] | 0.069 | 0.71, 0.70 | -0.57 | 0.53 |
| opus (Claude) | haiku, dsflash | cross family | A | 126 | 61 | 0.10 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.040, 0.032] | 0.076 | 0.71, 0.72 | -0.58 | 0.49 |
| opus (Claude) | haiku, dsflash | cross family | B | 126 | 62 | 0.06 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.031, 0.032] | 0.069 | 0.71, 0.72 | -0.58 | 0.49 |
| opus (Claude) | haiku, dspro | cross family | A | 126 | 61 | 0.11 | 7 | 0.43 [0.00, 0.80] | -0.008 [-0.048, 0.032] | 0.076 | 0.71, 0.75 | -0.60 | 0.50 |
| opus (Claude) | haiku, dspro | cross family | B | 126 | 62 | 0.10 | 6 | 0.67 [0.22, 1.00] | 0.016 [-0.016, 0.056] | 0.069 | 0.71, 0.75 | -0.60 | 0.50 |
| opus (Claude) | haiku, qwen | cross family | A | 126 | 61 | 0.05 | 3 | 0.67 [0.00, 1.00] | 0.008 [-0.016, 0.032] | 0.076 | 0.71, 0.78 | -0.62 | 0.57 |
| opus (Claude) | haiku, qwen | cross family | B | 126 | 62 | 0.06 | 4 | 1.00 [1.00, 1.00] | 0.032 [0.008, 0.064] | 0.069 | 0.71, 0.78 | -0.62 | 0.57 |
| opus (Claude) | haiku, qwenon | cross family | A | 83 | 39 | 0.05 | 2 | 0.00 [0.00, 0.00] | -0.024 [-0.060, 0.000] | 0.077 | 0.71, 0.71 | -0.70 | 0.64 |
| opus (Claude) | haiku, qwenon | cross family | B | 83 | 44 | 0.05 | 2 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.060] | 0.070 | 0.71, 0.71 | -0.70 | 0.64 |
| opus (Claude) | sonnet, gpt62sol | cross family | A | 127 | 61 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.076 | 0.80, 0.67 | -0.68 | 0.65 |
| opus (Claude) | sonnet, gpt62sol | cross family | B | 127 | 63 | 0.05 | 3 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.055] | 0.070 | 0.80, 0.67 | -0.68 | 0.65 |
| opus (Claude) | sonnet, gpt6luna | cross family | A | 127 | 61 | 0.07 | 4 | 1.00 [1.00, 1.00] | 0.031 [0.008, 0.063] | 0.076 | 0.80, 0.69 | -0.62 | 0.59 |
| opus (Claude) | sonnet, gpt6luna | cross family | B | 127 | 63 | 0.03 | 2 | 1.00 [1.00, 1.00] | 0.016 [0.000, 0.040] | 0.070 | 0.80, 0.69 | -0.62 | 0.59 |
| opus (Claude) | sonnet, dsflash | cross family | A | 127 | 61 | 0.11 | 7 | 0.57 [0.14, 1.00] | 0.008 [-0.032, 0.047] | 0.076 | 0.80, 0.72 | -0.62 | 0.54 |
| opus (Claude) | sonnet, dsflash | cross family | B | 127 | 63 | 0.05 | 3 | 0.67 [0.00, 1.00] | 0.008 [-0.016, 0.032] | 0.070 | 0.80, 0.72 | -0.62 | 0.54 |
| opus (Claude) | sonnet, dspro | cross family | A | 127 | 61 | 0.11 | 7 | 0.57 [0.14, 1.00] | 0.008 [-0.032, 0.048] | 0.076 | 0.80, 0.76 | -0.64 | 0.55 |
| opus (Claude) | sonnet, dspro | cross family | B | 127 | 63 | 0.06 | 4 | 0.75 [0.00, 1.00] | 0.016 [-0.016, 0.047] | 0.070 | 0.80, 0.76 | -0.64 | 0.55 |
| opus (Claude) | sonnet, qwen | cross family | A | 127 | 61 | 0.07 | 4 | 0.75 [0.00, 1.00] | 0.016 [-0.016, 0.048] | 0.076 | 0.80, 0.78 | -0.67 | 0.62 |
| opus (Claude) | sonnet, qwen | cross family | B | 127 | 63 | 0.05 | 3 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.055] | 0.070 | 0.80, 0.78 | -0.67 | 0.62 |
| opus (Claude) | sonnet, qwenon | cross family | A | 84 | 39 | 0.03 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.036, 0.000] | 0.076 | 0.80, 0.71 | -0.71 | 0.64 |
| opus (Claude) | sonnet, qwenon | cross family | B | 84 | 45 | 0.04 | 2 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.060] | 0.072 | 0.80, 0.71 | -0.71 | 0.64 |
| opus (Claude) | gpt62sol, gpt6luna | both OpenAI | A | 127 | 61 | 0.10 | 6 | 0.17 [0.00, 0.50] | -0.031 [-0.071, 0.000] | 0.076 | 0.67, 0.69 | -0.58 | 0.58 |
| opus (Claude) | gpt62sol, gpt6luna | both OpenAI | B | 127 | 63 | 0.10 | 6 | 0.83 [0.50, 1.00] | 0.031 [-0.008, 0.071] | 0.070 | 0.67, 0.69 | -0.58 | 0.58 |
| opus (Claude) | gpt62sol, dsflash | cross family | A | 127 | 61 | 0.02 | 1 | 0.00 [0.00, 0.00] | -0.008 [-0.024, 0.000] | 0.076 | 0.67, 0.72 | -0.57 | 0.53 |
| opus (Claude) | gpt62sol, dsflash | cross family | B | 127 | 63 | 0.05 | 3 | 0.67 [0.00, 1.00] | 0.008 [-0.016, 0.039] | 0.070 | 0.67, 0.72 | -0.57 | 0.53 |
| opus (Claude) | gpt62sol, dspro | cross family | A | 127 | 61 | 0.03 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.024, 0.024] | 0.076 | 0.67, 0.76 | -0.59 | 0.54 |
| opus (Claude) | gpt62sol, dspro | cross family | B | 127 | 63 | 0.03 | 2 | 1.00 [1.00, 1.00] | 0.016 [0.000, 0.040] | 0.070 | 0.67, 0.76 | -0.59 | 0.54 |
| opus (Claude) | gpt62sol, qwen | cross family | A | 127 | 61 | 0.07 | 4 | 0.25 [0.00, 1.00] | -0.016 [-0.048, 0.016] | 0.076 | 0.67, 0.78 | -0.62 | 0.61 |
| opus (Claude) | gpt62sol, qwen | cross family | B | 127 | 63 | 0.10 | 6 | 0.83 [0.50, 1.00] | 0.031 [-0.008, 0.071] | 0.070 | 0.67, 0.78 | -0.62 | 0.61 |
| opus (Claude) | gpt62sol, qwenon | cross family | A | 84 | 39 | 0.10 | 4 | 0.25 [0.00, 1.00] | -0.024 [-0.071, 0.024] | 0.076 | 0.68, 0.71 | -0.68 | 0.70 |
| opus (Claude) | gpt62sol, qwenon | cross family | B | 84 | 45 | 0.07 | 3 | 1.00 [1.00, 1.00] | 0.036 [0.000, 0.083] | 0.072 | 0.68, 0.71 | -0.68 | 0.70 |
| opus (Claude) | gpt6luna, dsflash | cross family | A | 127 | 61 | 0.07 | 4 | 0.75 [0.00, 1.00] | 0.016 [-0.016, 0.048] | 0.076 | 0.69, 0.72 | -0.52 | 0.47 |
| opus (Claude) | gpt6luna, dsflash | cross family | B | 127 | 63 | 0.06 | 4 | 0.25 [0.00, 1.00] | -0.016 [-0.048, 0.016] | 0.070 | 0.69, 0.72 | -0.52 | 0.47 |
| opus (Claude) | gpt6luna, dspro | cross family | A | 127 | 61 | 0.11 | 7 | 0.71 [0.33, 1.00] | 0.024 [-0.016, 0.063] | 0.076 | 0.69, 0.76 | -0.54 | 0.48 |
| opus (Claude) | gpt6luna, dspro | cross family | B | 127 | 63 | 0.05 | 3 | 0.67 [0.00, 1.00] | 0.008 [-0.016, 0.032] | 0.070 | 0.69, 0.76 | -0.54 | 0.48 |
| opus (Claude) | gpt6luna, qwen | cross family | A | 127 | 61 | 0.11 | 7 | 0.57 [0.18, 1.00] | 0.008 [-0.032, 0.048] | 0.076 | 0.69, 0.78 | -0.57 | 0.55 |
| opus (Claude) | gpt6luna, qwen | cross family | B | 127 | 63 | 0.10 | 6 | 1.00 [1.00, 1.00] | 0.047 [0.016, 0.087] | 0.070 | 0.69, 0.78 | -0.57 | 0.55 |
| opus (Claude) | gpt6luna, qwenon | cross family | A | 84 | 39 | 0.08 | 3 | 0.33 [0.00, 1.00] | -0.012 [-0.048, 0.024] | 0.076 | 0.70, 0.71 | -0.61 | 0.63 |
| opus (Claude) | gpt6luna, qwenon | cross family | B | 84 | 45 | 0.07 | 3 | 1.00 [1.00, 1.00] | 0.036 [0.000, 0.083] | 0.072 | 0.70, 0.71 | -0.61 | 0.63 |
| opus (Claude) | dsflash, dspro | both DeepSeek | A | 127 | 61 | 0.21 | 13 | 0.46 [0.18, 0.75] | -0.008 [-0.063, 0.047] | 0.076 | 0.72, 0.76 | -0.53 | 0.43 |
| opus (Claude) | dsflash, dspro | both DeepSeek | B | 127 | 63 | 0.10 | 6 | 0.33 [0.00, 0.80] | -0.016 [-0.056, 0.016] | 0.070 | 0.72, 0.76 | -0.53 | 0.43 |
| opus (Claude) | dsflash, qwen | cross family | A | 127 | 61 | 0.07 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.031, 0.031] | 0.076 | 0.72, 0.78 | -0.56 | 0.50 |
| opus (Claude) | dsflash, qwen | cross family | B | 127 | 63 | 0.05 | 3 | 0.67 [0.00, 1.00] | 0.008 [-0.016, 0.039] | 0.070 | 0.72, 0.78 | -0.56 | 0.50 |
| opus (Claude) | dsflash, qwenon | cross family | A | 84 | 39 | 0.03 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.036, 0.000] | 0.076 | 0.71, 0.71 | -0.61 | 0.59 |
| opus (Claude) | dsflash, qwenon | cross family | B | 84 | 45 | 0.02 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.036] | 0.072 | 0.71, 0.71 | -0.61 | 0.59 |
| opus (Claude) | dspro, qwen | cross family | A | 127 | 61 | 0.10 | 6 | 0.67 [0.25, 1.00] | 0.016 [-0.024, 0.056] | 0.076 | 0.76, 0.78 | -0.58 | 0.51 |
| opus (Claude) | dspro, qwen | cross family | B | 127 | 63 | 0.08 | 5 | 1.00 [1.00, 1.00] | 0.039 [0.008, 0.079] | 0.070 | 0.76, 0.78 | -0.58 | 0.51 |
| opus (Claude) | dspro, qwenon | cross family | A | 84 | 39 | 0.05 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.036, 0.036] | 0.076 | 0.75, 0.71 | -0.64 | 0.56 |
| opus (Claude) | dspro, qwenon | cross family | B | 84 | 45 | 0.07 | 3 | 1.00 [1.00, 1.00] | 0.036 [0.000, 0.083] | 0.072 | 0.75, 0.71 | -0.64 | 0.56 |
| opus (Claude) | qwen, qwenon | both Qwen | A | 84 | 39 | 0.08 | 3 | 0.33 [0.00, 1.00] | -0.012 [-0.060, 0.024] | 0.076 | 0.79, 0.71 | -0.67 | 0.66 |
| opus (Claude) | qwen, qwenon | both Qwen | B | 84 | 45 | 0.09 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.012, 0.071] | 0.072 | 0.79, 0.71 | -0.67 | 0.66 |
| gpt62sol (OpenAI) | flash, haiku | cross family | A | 172 | 53 | 0.19 | 10 | 0.50 [0.18, 0.83] | 0.000 [-0.035, 0.040] | 0.030 | 0.71, 0.70 | -0.46 | 0.45 |
| gpt62sol (OpenAI) | flash, haiku | cross family | B | 172 | 49 | 0.29 | 14 | 0.79 [0.54, 1.00] | 0.047 [0.000, 0.088] | 0.029 | 0.71, 0.70 | -0.46 | 0.45 |
| gpt62sol (OpenAI) | flash, sonnet | cross family | A | 158 | 49 | 0.20 | 10 | 0.80 [0.50, 1.00] | 0.038 [0.000, 0.081] | 0.031 | 0.72, 0.77 | -0.47 | 0.44 |
| gpt62sol (OpenAI) | flash, sonnet | cross family | B | 158 | 43 | 0.30 | 13 | 0.77 [0.50, 1.00] | 0.044 [0.000, 0.089] | 0.027 | 0.72, 0.77 | -0.47 | 0.44 |
| gpt62sol (OpenAI) | flash, opus | cross family | A | 127 | 37 | 0.16 | 6 | 0.83 [0.50, 1.00] | 0.031 [0.000, 0.071] | 0.029 | 0.73, 0.73 | -0.53 | 0.53 |
| gpt62sol (OpenAI) | flash, opus | cross family | B | 127 | 36 | 0.25 | 9 | 0.78 [0.45, 1.00] | 0.039 [-0.008, 0.087] | 0.030 | 0.73, 0.73 | -0.53 | 0.53 |
| gpt62sol (OpenAI) | flash, gpt6luna | cross family | A | 174 | 54 | 0.13 | 7 | 0.86 [0.50, 1.00] | 0.029 [0.000, 0.058] | 0.031 | 0.71, 0.66 | -0.57 | 0.55 |
| gpt62sol (OpenAI) | flash, gpt6luna | cross family | B | 174 | 49 | 0.10 | 5 | 0.80 [0.33, 1.00] | 0.017 [-0.006, 0.046] | 0.029 | 0.71, 0.66 | -0.57 | 0.55 |
| gpt62sol (OpenAI) | flash, dsflash | cross family | A | 174 | 54 | 0.19 | 10 | 0.70 [0.38, 1.00] | 0.023 [-0.011, 0.057] | 0.031 | 0.71, 0.74 | -0.40 | 0.38 |
| gpt62sol (OpenAI) | flash, dsflash | cross family | B | 174 | 49 | 0.27 | 13 | 0.77 [0.50, 1.00] | 0.040 [0.000, 0.081] | 0.029 | 0.71, 0.74 | -0.40 | 0.38 |
| gpt62sol (OpenAI) | flash, dspro | cross family | A | 174 | 54 | 0.26 | 14 | 0.64 [0.36, 0.89] | 0.023 [-0.017, 0.064] | 0.031 | 0.71, 0.76 | -0.39 | 0.37 |
| gpt62sol (OpenAI) | flash, dspro | cross family | B | 174 | 49 | 0.24 | 12 | 0.83 [0.58, 1.00] | 0.046 [0.011, 0.086] | 0.029 | 0.71, 0.76 | -0.39 | 0.37 |
| gpt62sol (OpenAI) | flash, qwen | cross family | A | 173 | 54 | 0.15 | 8 | 0.88 [0.60, 1.00] | 0.035 [0.006, 0.069] | 0.032 | 0.71, 0.76 | -0.53 | 0.52 |
| gpt62sol (OpenAI) | flash, qwen | cross family | B | 173 | 49 | 0.20 | 10 | 0.80 [0.50, 1.00] | 0.035 [0.000, 0.069] | 0.029 | 0.71, 0.76 | -0.53 | 0.52 |
| gpt62sol (OpenAI) | flash, qwenon | cross family | A | 85 | 23 | 0.13 | 3 | 0.67 [0.00, 1.00] | 0.012 [-0.024, 0.047] | 0.023 | 0.72, 0.72 | -0.60 | 0.60 |
| gpt62sol (OpenAI) | flash, qwenon | cross family | B | 85 | 28 | 0.11 | 3 | 0.67 [0.00, 1.00] | 0.012 [-0.024, 0.047] | 0.036 | 0.72, 0.72 | -0.60 | 0.60 |
| gpt62sol (OpenAI) | haiku, sonnet | both Claude | A | 157 | 49 | 0.18 | 9 | 0.78 [0.44, 1.00] | 0.032 [0.000, 0.070] | 0.031 | 0.70, 0.77 | -0.44 | 0.40 |
| gpt62sol (OpenAI) | haiku, sonnet | both Claude | B | 157 | 43 | 0.35 | 15 | 0.80 [0.57, 1.00] | 0.057 [0.013, 0.103] | 0.028 | 0.70, 0.77 | -0.44 | 0.40 |
| gpt62sol (OpenAI) | haiku, opus | both Claude | A | 126 | 37 | 0.11 | 4 | 0.75 [0.00, 1.00] | 0.016 [-0.016, 0.048] | 0.029 | 0.71, 0.74 | -0.52 | 0.50 |
| gpt62sol (OpenAI) | haiku, opus | both Claude | B | 126 | 36 | 0.31 | 11 | 0.82 [0.57, 1.00] | 0.056 [0.008, 0.104] | 0.031 | 0.71, 0.74 | -0.52 | 0.50 |
| gpt62sol (OpenAI) | haiku, gpt6luna | cross family | A | 172 | 53 | 0.13 | 7 | 0.86 [0.50, 1.00] | 0.029 [0.000, 0.059] | 0.030 | 0.70, 0.66 | -0.53 | 0.49 |
| gpt62sol (OpenAI) | haiku, gpt6luna | cross family | B | 172 | 49 | 0.14 | 7 | 0.86 [0.50, 1.00] | 0.029 [0.000, 0.058] | 0.029 | 0.70, 0.66 | -0.53 | 0.49 |
| gpt62sol (OpenAI) | haiku, dsflash | cross family | A | 172 | 53 | 0.21 | 11 | 0.73 [0.44, 1.00] | 0.029 [-0.006, 0.069] | 0.030 | 0.70, 0.74 | -0.35 | 0.32 |
| gpt62sol (OpenAI) | haiku, dsflash | cross family | B | 172 | 49 | 0.33 | 16 | 0.81 [0.60, 1.00] | 0.058 [0.012, 0.105] | 0.029 | 0.70, 0.74 | -0.35 | 0.32 |
| gpt62sol (OpenAI) | haiku, dspro | cross family | A | 172 | 53 | 0.28 | 15 | 0.67 [0.40, 0.90] | 0.029 [-0.012, 0.071] | 0.030 | 0.70, 0.77 | -0.33 | 0.31 |
| gpt62sol (OpenAI) | haiku, dspro | cross family | B | 172 | 49 | 0.31 | 15 | 0.87 [0.67, 1.00] | 0.064 [0.023, 0.110] | 0.029 | 0.70, 0.77 | -0.33 | 0.31 |
| gpt62sol (OpenAI) | haiku, qwen | cross family | A | 171 | 53 | 0.13 | 7 | 0.86 [0.50, 1.00] | 0.029 [0.000, 0.059] | 0.030 | 0.70, 0.75 | -0.48 | 0.47 |
| gpt62sol (OpenAI) | haiku, qwen | cross family | B | 171 | 49 | 0.27 | 13 | 0.85 [0.60, 1.00] | 0.053 [0.012, 0.095] | 0.029 | 0.70, 0.75 | -0.48 | 0.47 |
| gpt62sol (OpenAI) | haiku, qwenon | cross family | A | 84 | 23 | 0.04 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.036, 0.000] | 0.023 | 0.70, 0.71 | -0.60 | 0.61 |
| gpt62sol (OpenAI) | haiku, qwenon | cross family | B | 84 | 28 | 0.14 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.012, 0.071] | 0.036 | 0.70, 0.71 | -0.60 | 0.61 |
| gpt62sol (OpenAI) | sonnet, opus | both Claude | A | 127 | 37 | 0.16 | 6 | 1.00 [1.00, 1.00] | 0.047 [0.016, 0.087] | 0.029 | 0.80, 0.73 | -0.53 | 0.50 |
| gpt62sol (OpenAI) | sonnet, opus | both Claude | B | 127 | 36 | 0.33 | 12 | 0.83 [0.58, 1.00] | 0.063 [0.016, 0.117] | 0.030 | 0.80, 0.73 | -0.53 | 0.50 |
| gpt62sol (OpenAI) | sonnet, gpt6luna | cross family | A | 158 | 49 | 0.16 | 8 | 1.00 [1.00, 1.00] | 0.051 [0.019, 0.089] | 0.031 | 0.77, 0.66 | -0.55 | 0.51 |
| gpt62sol (OpenAI) | sonnet, gpt6luna | cross family | B | 158 | 43 | 0.14 | 6 | 0.83 [0.43, 1.00] | 0.025 [0.000, 0.057] | 0.027 | 0.77, 0.66 | -0.55 | 0.51 |
| gpt62sol (OpenAI) | sonnet, dsflash | cross family | A | 158 | 49 | 0.22 | 11 | 0.82 [0.56, 1.00] | 0.044 [0.006, 0.088] | 0.031 | 0.77, 0.73 | -0.37 | 0.32 |
| gpt62sol (OpenAI) | sonnet, dsflash | cross family | B | 158 | 43 | 0.40 | 17 | 0.82 [0.62, 1.00] | 0.070 [0.019, 0.119] | 0.027 | 0.77, 0.73 | -0.37 | 0.32 |
| gpt62sol (OpenAI) | sonnet, dspro | cross family | A | 158 | 49 | 0.29 | 14 | 0.79 [0.55, 1.00] | 0.051 [0.006, 0.096] | 0.031 | 0.77, 0.75 | -0.36 | 0.32 |
| gpt62sol (OpenAI) | sonnet, dspro | cross family | B | 158 | 43 | 0.35 | 15 | 0.87 [0.67, 1.00] | 0.070 [0.025, 0.119] | 0.027 | 0.77, 0.75 | -0.36 | 0.32 |
| gpt62sol (OpenAI) | sonnet, qwen | cross family | A | 158 | 49 | 0.20 | 10 | 0.80 [0.50, 1.00] | 0.038 [0.000, 0.082] | 0.031 | 0.77, 0.75 | -0.50 | 0.47 |
| gpt62sol (OpenAI) | sonnet, qwen | cross family | B | 158 | 43 | 0.28 | 12 | 0.83 [0.58, 1.00] | 0.051 [0.013, 0.094] | 0.027 | 0.77, 0.75 | -0.50 | 0.47 |
| gpt62sol (OpenAI) | sonnet, qwenon | cross family | A | 84 | 23 | 0.13 | 3 | 0.67 [0.00, 1.00] | 0.012 [-0.024, 0.048] | 0.023 | 0.80, 0.71 | -0.59 | 0.56 |
| gpt62sol (OpenAI) | sonnet, qwenon | cross family | B | 84 | 27 | 0.15 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.024, 0.071] | 0.036 | 0.80, 0.71 | -0.59 | 0.56 |
| gpt62sol (OpenAI) | opus, gpt6luna | cross family | A | 127 | 37 | 0.14 | 5 | 1.00 [1.00, 1.00] | 0.039 [0.008, 0.079] | 0.029 | 0.73, 0.69 | -0.59 | 0.56 |
| gpt62sol (OpenAI) | opus, gpt6luna | cross family | B | 127 | 36 | 0.17 | 6 | 0.83 [0.50, 1.00] | 0.031 [-0.000, 0.071] | 0.030 | 0.73, 0.69 | -0.59 | 0.56 |
| gpt62sol (OpenAI) | opus, dsflash | cross family | A | 127 | 37 | 0.16 | 6 | 0.83 [0.43, 1.00] | 0.031 [-0.008, 0.071] | 0.029 | 0.73, 0.72 | -0.44 | 0.41 |
| gpt62sol (OpenAI) | opus, dsflash | cross family | B | 127 | 36 | 0.31 | 11 | 0.82 [0.56, 1.00] | 0.055 [0.008, 0.103] | 0.030 | 0.73, 0.72 | -0.44 | 0.41 |
| gpt62sol (OpenAI) | opus, dspro | cross family | A | 127 | 37 | 0.19 | 7 | 0.86 [0.50, 1.00] | 0.039 [0.000, 0.079] | 0.029 | 0.73, 0.76 | -0.44 | 0.42 |
| gpt62sol (OpenAI) | opus, dspro | cross family | B | 127 | 36 | 0.28 | 10 | 0.90 [0.67, 1.00] | 0.063 [0.023, 0.111] | 0.030 | 0.73, 0.76 | -0.44 | 0.42 |
| gpt62sol (OpenAI) | opus, qwen | cross family | A | 127 | 37 | 0.11 | 4 | 1.00 [1.00, 1.00] | 0.031 [0.008, 0.063] | 0.029 | 0.73, 0.78 | -0.59 | 0.58 |
| gpt62sol (OpenAI) | opus, qwen | cross family | B | 127 | 36 | 0.22 | 8 | 0.88 [0.60, 1.00] | 0.047 [0.008, 0.094] | 0.030 | 0.73, 0.78 | -0.59 | 0.58 |
| gpt62sol (OpenAI) | opus, qwenon | cross family | A | 84 | 23 | 0.09 | 2 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.060] | 0.023 | 0.71, 0.71 | -0.71 | 0.70 |
| gpt62sol (OpenAI) | opus, qwenon | cross family | B | 84 | 27 | 0.15 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.024, 0.071] | 0.036 | 0.71, 0.71 | -0.71 | 0.70 |
| gpt62sol (OpenAI) | gpt6luna, dsflash | cross family | A | 174 | 54 | 0.15 | 8 | 1.00 [1.00, 1.00] | 0.046 [0.017, 0.080] | 0.031 | 0.66, 0.74 | -0.46 | 0.41 |
| gpt62sol (OpenAI) | gpt6luna, dsflash | cross family | B | 174 | 49 | 0.20 | 10 | 0.70 [0.40, 1.00] | 0.023 [-0.011, 0.058] | 0.029 | 0.66, 0.74 | -0.46 | 0.41 |
| gpt62sol (OpenAI) | gpt6luna, dspro | cross family | A | 174 | 54 | 0.19 | 10 | 0.90 [0.67, 1.00] | 0.046 [0.012, 0.081] | 0.031 | 0.66, 0.76 | -0.44 | 0.41 |
| gpt62sol (OpenAI) | gpt6luna, dspro | cross family | B | 174 | 49 | 0.16 | 8 | 0.88 [0.57, 1.00] | 0.034 [0.006, 0.068] | 0.029 | 0.66, 0.76 | -0.44 | 0.41 |
| gpt62sol (OpenAI) | gpt6luna, qwen | cross family | A | 173 | 54 | 0.11 | 6 | 1.00 [1.00, 1.00] | 0.035 [0.011, 0.064] | 0.032 | 0.66, 0.76 | -0.59 | 0.55 |
| gpt62sol (OpenAI) | gpt6luna, qwen | cross family | B | 173 | 49 | 0.16 | 8 | 0.88 [0.57, 1.00] | 0.035 [0.006, 0.067] | 0.029 | 0.66, 0.76 | -0.59 | 0.55 |
| gpt62sol (OpenAI) | gpt6luna, qwenon | cross family | A | 85 | 23 | 0.04 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.035] | 0.023 | 0.71, 0.72 | -0.66 | 0.64 |
| gpt62sol (OpenAI) | gpt6luna, qwenon | cross family | B | 85 | 28 | 0.14 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.024, 0.071] | 0.036 | 0.71, 0.72 | -0.66 | 0.64 |
| gpt62sol (OpenAI) | dsflash, dspro | both DeepSeek | A | 174 | 54 | 0.35 | 19 | 0.74 [0.53, 0.93] | 0.052 [0.006, 0.102] | 0.031 | 0.74, 0.76 | -0.27 | 0.24 |
| gpt62sol (OpenAI) | dsflash, dspro | both DeepSeek | B | 174 | 49 | 0.37 | 18 | 0.83 [0.65, 1.00] | 0.069 [0.023, 0.116] | 0.029 | 0.74, 0.76 | -0.27 | 0.24 |
| gpt62sol (OpenAI) | dsflash, qwen | cross family | A | 173 | 54 | 0.19 | 10 | 0.90 [0.67, 1.00] | 0.046 [0.012, 0.087] | 0.032 | 0.74, 0.76 | -0.42 | 0.39 |
| gpt62sol (OpenAI) | dsflash, qwen | cross family | B | 173 | 49 | 0.29 | 14 | 0.86 [0.64, 1.00] | 0.058 [0.017, 0.103] | 0.029 | 0.74, 0.76 | -0.42 | 0.39 |
| gpt62sol (OpenAI) | dsflash, qwenon | cross family | A | 85 | 23 | 0.13 | 3 | 0.67 [0.00, 1.00] | 0.012 [-0.024, 0.047] | 0.023 | 0.72, 0.72 | -0.48 | 0.46 |
| gpt62sol (OpenAI) | dsflash, qwenon | cross family | B | 85 | 28 | 0.18 | 5 | 0.80 [0.33, 1.00] | 0.035 [-0.012, 0.083] | 0.036 | 0.72, 0.72 | -0.48 | 0.46 |
| gpt62sol (OpenAI) | dspro, qwen | cross family | A | 173 | 54 | 0.20 | 11 | 0.82 [0.55, 1.00] | 0.040 [0.006, 0.081] | 0.032 | 0.76, 0.76 | -0.40 | 0.39 |
| gpt62sol (OpenAI) | dspro, qwen | cross family | B | 173 | 49 | 0.31 | 15 | 0.87 [0.67, 1.00] | 0.064 [0.023, 0.110] | 0.029 | 0.76, 0.76 | -0.40 | 0.39 |
| gpt62sol (OpenAI) | dspro, qwenon | cross family | A | 85 | 23 | 0.13 | 3 | 0.67 [0.00, 1.00] | 0.012 [-0.024, 0.059] | 0.023 | 0.75, 0.72 | -0.50 | 0.49 |
| gpt62sol (OpenAI) | dspro, qwenon | cross family | B | 85 | 28 | 0.18 | 5 | 0.80 [0.33, 1.00] | 0.035 [-0.012, 0.094] | 0.036 | 0.75, 0.72 | -0.50 | 0.49 |
| gpt62sol (OpenAI) | qwen, qwenon | both Qwen | A | 85 | 23 | 0.09 | 2 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.059] | 0.023 | 0.79, 0.72 | -0.64 | 0.65 |
| gpt62sol (OpenAI) | qwen, qwenon | both Qwen | B | 85 | 28 | 0.21 | 6 | 0.67 [0.25, 1.00] | 0.024 [-0.024, 0.082] | 0.036 | 0.79, 0.72 | -0.64 | 0.65 |
| gpt6luna (OpenAI) | flash, haiku | cross family | A | 172 | 71 | 0.21 | 15 | 0.53 [0.27, 0.79] | 0.006 [-0.041, 0.047] | 0.062 | 0.71, 0.70 | -0.46 | 0.40 |
| gpt6luna (OpenAI) | flash, haiku | cross family | B | 172 | 63 | 0.24 | 15 | 0.73 [0.50, 0.93] | 0.041 [-0.006, 0.086] | 0.046 | 0.71, 0.70 | -0.46 | 0.40 |
| gpt6luna (OpenAI) | flash, sonnet | cross family | A | 158 | 63 | 0.21 | 13 | 0.62 [0.33, 0.88] | 0.019 [-0.025, 0.064] | 0.061 | 0.72, 0.77 | -0.46 | 0.39 |
| gpt6luna (OpenAI) | flash, sonnet | cross family | B | 158 | 59 | 0.27 | 16 | 0.81 [0.60, 1.00] | 0.063 [0.019, 0.115] | 0.047 | 0.72, 0.77 | -0.46 | 0.39 |
| gpt6luna (OpenAI) | flash, opus | cross family | A | 127 | 47 | 0.21 | 10 | 0.60 [0.25, 0.90] | 0.016 [-0.031, 0.063] | 0.058 | 0.73, 0.73 | -0.51 | 0.44 |
| gpt6luna (OpenAI) | flash, opus | cross family | B | 127 | 49 | 0.20 | 10 | 0.80 [0.50, 1.00] | 0.047 [0.000, 0.095] | 0.048 | 0.73, 0.73 | -0.51 | 0.44 |
| gpt6luna (OpenAI) | flash, gpt62sol | cross family | A | 174 | 71 | 0.18 | 13 | 0.62 [0.33, 0.88] | 0.017 [-0.023, 0.057] | 0.061 | 0.71, 0.63 | -0.54 | 0.48 |
| gpt6luna (OpenAI) | flash, gpt62sol | cross family | B | 174 | 64 | 0.14 | 9 | 0.67 [0.33, 1.00] | 0.017 [-0.017, 0.052] | 0.047 | 0.71, 0.63 | -0.54 | 0.48 |
| gpt6luna (OpenAI) | flash, dsflash | cross family | A | 174 | 71 | 0.20 | 14 | 0.57 [0.30, 0.83] | 0.011 [-0.029, 0.052] | 0.061 | 0.71, 0.74 | -0.38 | 0.33 |
| gpt6luna (OpenAI) | flash, dsflash | cross family | B | 174 | 64 | 0.23 | 15 | 0.80 [0.57, 1.00] | 0.052 [0.011, 0.092] | 0.047 | 0.71, 0.74 | -0.38 | 0.33 |
| gpt6luna (OpenAI) | flash, dspro | cross family | A | 174 | 71 | 0.24 | 17 | 0.59 [0.33, 0.84] | 0.017 [-0.029, 0.064] | 0.061 | 0.71, 0.76 | -0.39 | 0.34 |
| gpt6luna (OpenAI) | flash, dspro | cross family | B | 174 | 64 | 0.22 | 14 | 0.86 [0.67, 1.00] | 0.057 [0.017, 0.098] | 0.047 | 0.71, 0.76 | -0.39 | 0.34 |
| gpt6luna (OpenAI) | flash, qwen | cross family | A | 173 | 71 | 0.17 | 12 | 0.83 [0.60, 1.00] | 0.046 [0.011, 0.087] | 0.062 | 0.71, 0.76 | -0.50 | 0.47 |
| gpt6luna (OpenAI) | flash, qwen | cross family | B | 173 | 63 | 0.19 | 12 | 0.75 [0.46, 1.00] | 0.035 [-0.006, 0.075] | 0.047 | 0.71, 0.76 | -0.50 | 0.47 |
| gpt6luna (OpenAI) | flash, qwenon | cross family | A | 85 | 32 | 0.19 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.059, 0.059] | 0.060 | 0.72, 0.72 | -0.55 | 0.48 |
| gpt6luna (OpenAI) | flash, qwenon | cross family | B | 85 | 36 | 0.14 | 5 | 0.80 [0.33, 1.00] | 0.035 [-0.012, 0.094] | 0.051 | 0.72, 0.72 | -0.55 | 0.48 |
| gpt6luna (OpenAI) | haiku, sonnet | both Claude | A | 157 | 63 | 0.21 | 13 | 0.62 [0.33, 0.88] | 0.019 [-0.025, 0.064] | 0.061 | 0.70, 0.77 | -0.47 | 0.40 |
| gpt6luna (OpenAI) | haiku, sonnet | both Claude | B | 157 | 58 | 0.24 | 14 | 0.79 [0.55, 1.00] | 0.051 [0.006, 0.096] | 0.045 | 0.70, 0.77 | -0.47 | 0.40 |
| gpt6luna (OpenAI) | haiku, opus | both Claude | A | 126 | 47 | 0.17 | 8 | 0.50 [0.12, 0.88] | 0.000 [-0.047, 0.048] | 0.059 | 0.71, 0.74 | -0.54 | 0.46 |
| gpt6luna (OpenAI) | haiku, opus | both Claude | B | 126 | 48 | 0.19 | 9 | 0.78 [0.44, 1.00] | 0.040 [-0.008, 0.086] | 0.046 | 0.71, 0.74 | -0.54 | 0.46 |
| gpt6luna (OpenAI) | haiku, gpt62sol | cross family | A | 172 | 71 | 0.14 | 10 | 0.70 [0.38, 1.00] | 0.023 [-0.012, 0.059] | 0.062 | 0.70, 0.63 | -0.55 | 0.48 |
| gpt6luna (OpenAI) | haiku, gpt62sol | cross family | B | 172 | 63 | 0.11 | 7 | 0.57 [0.17, 1.00] | 0.006 [-0.023, 0.035] | 0.046 | 0.70, 0.63 | -0.55 | 0.48 |
| gpt6luna (OpenAI) | haiku, dsflash | cross family | A | 172 | 71 | 0.23 | 16 | 0.69 [0.43, 0.92] | 0.035 [-0.006, 0.081] | 0.062 | 0.70, 0.74 | -0.37 | 0.32 |
| gpt6luna (OpenAI) | haiku, dsflash | cross family | B | 172 | 63 | 0.25 | 16 | 0.75 [0.50, 0.94] | 0.047 [0.006, 0.088] | 0.046 | 0.70, 0.74 | -0.37 | 0.32 |
| gpt6luna (OpenAI) | haiku, dspro | cross family | A | 172 | 71 | 0.25 | 18 | 0.67 [0.44, 0.88] | 0.035 [-0.012, 0.082] | 0.062 | 0.70, 0.77 | -0.40 | 0.33 |
| gpt6luna (OpenAI) | haiku, dspro | cross family | B | 172 | 63 | 0.24 | 15 | 0.80 [0.58, 1.00] | 0.052 [0.012, 0.099] | 0.046 | 0.70, 0.77 | -0.40 | 0.33 |
| gpt6luna (OpenAI) | haiku, qwen | cross family | A | 171 | 71 | 0.15 | 11 | 0.82 [0.55, 1.00] | 0.041 [0.006, 0.081] | 0.062 | 0.70, 0.75 | -0.51 | 0.47 |
| gpt6luna (OpenAI) | haiku, qwen | cross family | B | 171 | 62 | 0.16 | 10 | 0.80 [0.50, 1.00] | 0.035 [0.000, 0.071] | 0.046 | 0.70, 0.75 | -0.51 | 0.47 |
| gpt6luna (OpenAI) | haiku, qwenon | cross family | A | 84 | 32 | 0.09 | 3 | 0.33 [0.00, 1.00] | -0.012 [-0.048, 0.024] | 0.060 | 0.70, 0.71 | -0.62 | 0.58 |
| gpt6luna (OpenAI) | haiku, qwenon | cross family | B | 84 | 35 | 0.11 | 4 | 0.75 [0.20, 1.00] | 0.024 [-0.012, 0.071] | 0.048 | 0.70, 0.71 | -0.62 | 0.58 |
| gpt6luna (OpenAI) | sonnet, opus | both Claude | A | 127 | 47 | 0.23 | 11 | 0.55 [0.22, 0.83] | 0.008 [-0.040, 0.056] | 0.058 | 0.80, 0.73 | -0.51 | 0.45 |
| gpt6luna (OpenAI) | sonnet, opus | both Claude | B | 127 | 49 | 0.22 | 11 | 0.91 [0.70, 1.00] | 0.071 [0.024, 0.126] | 0.048 | 0.80, 0.73 | -0.51 | 0.45 |
| gpt6luna (OpenAI) | sonnet, gpt62sol | cross family | A | 158 | 63 | 0.14 | 9 | 0.67 [0.33, 1.00] | 0.019 [-0.019, 0.057] | 0.061 | 0.77, 0.64 | -0.55 | 0.47 |
| gpt6luna (OpenAI) | sonnet, gpt62sol | cross family | B | 158 | 59 | 0.12 | 7 | 1.00 [1.00, 1.00] | 0.044 [0.013, 0.076] | 0.047 | 0.77, 0.64 | -0.55 | 0.47 |
| gpt6luna (OpenAI) | sonnet, dsflash | cross family | A | 158 | 63 | 0.21 | 13 | 0.54 [0.25, 0.82] | 0.006 [-0.038, 0.051] | 0.061 | 0.77, 0.73 | -0.37 | 0.31 |
| gpt6luna (OpenAI) | sonnet, dsflash | cross family | B | 158 | 59 | 0.32 | 19 | 0.84 [0.67, 1.00] | 0.082 [0.032, 0.134] | 0.047 | 0.77, 0.73 | -0.37 | 0.31 |
| gpt6luna (OpenAI) | sonnet, dspro | cross family | A | 158 | 63 | 0.24 | 15 | 0.53 [0.27, 0.80] | 0.006 [-0.038, 0.051] | 0.061 | 0.77, 0.75 | -0.40 | 0.34 |
| gpt6luna (OpenAI) | sonnet, dspro | cross family | B | 158 | 59 | 0.27 | 16 | 0.88 [0.67, 1.00] | 0.076 [0.031, 0.127] | 0.047 | 0.77, 0.75 | -0.40 | 0.34 |
| gpt6luna (OpenAI) | sonnet, qwen | cross family | A | 158 | 63 | 0.17 | 11 | 0.73 [0.43, 1.00] | 0.032 [-0.006, 0.070] | 0.061 | 0.77, 0.75 | -0.50 | 0.46 |
| gpt6luna (OpenAI) | sonnet, qwen | cross family | B | 158 | 59 | 0.20 | 12 | 0.92 [0.73, 1.00] | 0.063 [0.025, 0.108] | 0.047 | 0.77, 0.75 | -0.50 | 0.46 |
| gpt6luna (OpenAI) | sonnet, qwenon | cross family | A | 84 | 31 | 0.16 | 5 | 0.60 [0.00, 1.00] | 0.012 [-0.036, 0.060] | 0.060 | 0.80, 0.71 | -0.53 | 0.47 |
| gpt6luna (OpenAI) | sonnet, qwenon | cross family | B | 84 | 36 | 0.14 | 5 | 1.00 [1.00, 1.00] | 0.060 [0.012, 0.107] | 0.052 | 0.80, 0.71 | -0.53 | 0.47 |
| gpt6luna (OpenAI) | opus, gpt62sol | cross family | A | 127 | 47 | 0.17 | 8 | 0.62 [0.28, 1.00] | 0.016 [-0.024, 0.062] | 0.058 | 0.73, 0.67 | -0.58 | 0.49 |
| gpt6luna (OpenAI) | opus, gpt62sol | cross family | B | 127 | 49 | 0.16 | 8 | 0.62 [0.25, 1.00] | 0.016 [-0.031, 0.062] | 0.048 | 0.73, 0.67 | -0.58 | 0.49 |
| gpt6luna (OpenAI) | opus, dsflash | cross family | A | 127 | 47 | 0.17 | 8 | 0.38 [0.00, 0.75] | -0.016 [-0.063, 0.024] | 0.058 | 0.73, 0.72 | -0.43 | 0.37 |
| gpt6luna (OpenAI) | opus, dsflash | cross family | B | 127 | 49 | 0.22 | 11 | 0.82 [0.56, 1.00] | 0.055 [0.008, 0.110] | 0.048 | 0.73, 0.72 | -0.43 | 0.37 |
| gpt6luna (OpenAI) | opus, dspro | cross family | A | 127 | 47 | 0.21 | 10 | 0.50 [0.17, 0.83] | 0.000 [-0.048, 0.048] | 0.058 | 0.73, 0.76 | -0.48 | 0.42 |
| gpt6luna (OpenAI) | opus, dspro | cross family | B | 127 | 49 | 0.16 | 8 | 1.00 [1.00, 1.00] | 0.063 [0.024, 0.109] | 0.048 | 0.73, 0.76 | -0.48 | 0.42 |
| gpt6luna (OpenAI) | opus, qwen | cross family | A | 127 | 47 | 0.13 | 6 | 0.83 [0.50, 1.00] | 0.031 [0.000, 0.071] | 0.058 | 0.73, 0.78 | -0.56 | 0.53 |
| gpt6luna (OpenAI) | opus, qwen | cross family | B | 127 | 49 | 0.16 | 8 | 0.88 [0.57, 1.00] | 0.047 [0.008, 0.094] | 0.048 | 0.73, 0.78 | -0.56 | 0.53 |
| gpt6luna (OpenAI) | opus, qwenon | cross family | A | 84 | 31 | 0.13 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.024, 0.071] | 0.060 | 0.71, 0.71 | -0.60 | 0.57 |
| gpt6luna (OpenAI) | opus, qwenon | cross family | B | 84 | 36 | 0.19 | 7 | 0.57 [0.17, 1.00] | 0.012 [-0.048, 0.071] | 0.052 | 0.71, 0.71 | -0.60 | 0.57 |
| gpt6luna (OpenAI) | gpt62sol, dsflash | cross family | A | 174 | 71 | 0.11 | 8 | 0.62 [0.25, 1.00] | 0.011 [-0.017, 0.041] | 0.061 | 0.63, 0.74 | -0.46 | 0.40 |
| gpt6luna (OpenAI) | gpt62sol, dsflash | cross family | B | 174 | 64 | 0.14 | 9 | 0.78 [0.46, 1.00] | 0.029 [0.000, 0.063] | 0.047 | 0.63, 0.74 | -0.46 | 0.40 |
| gpt6luna (OpenAI) | gpt62sol, dspro | cross family | A | 174 | 71 | 0.13 | 9 | 0.78 [0.45, 1.00] | 0.029 [-0.006, 0.064] | 0.061 | 0.63, 0.76 | -0.48 | 0.41 |
| gpt6luna (OpenAI) | gpt62sol, dspro | cross family | B | 174 | 64 | 0.09 | 6 | 1.00 [1.00, 1.00] | 0.034 [0.011, 0.064] | 0.047 | 0.63, 0.76 | -0.48 | 0.41 |
| gpt6luna (OpenAI) | gpt62sol, qwen | cross family | A | 173 | 71 | 0.11 | 8 | 0.88 [0.60, 1.00] | 0.035 [0.006, 0.069] | 0.062 | 0.63, 0.76 | -0.59 | 0.55 |
| gpt6luna (OpenAI) | gpt62sol, qwen | cross family | B | 173 | 63 | 0.14 | 9 | 0.67 [0.30, 1.00] | 0.017 [-0.017, 0.052] | 0.047 | 0.63, 0.76 | -0.59 | 0.55 |
| gpt6luna (OpenAI) | gpt62sol, qwenon | cross family | A | 85 | 32 | 0.12 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.047, 0.047] | 0.060 | 0.67, 0.72 | -0.62 | 0.55 |
| gpt6luna (OpenAI) | gpt62sol, qwenon | cross family | B | 85 | 36 | 0.19 | 7 | 0.57 [0.17, 1.00] | 0.012 [-0.047, 0.071] | 0.051 | 0.67, 0.72 | -0.62 | 0.55 |
| gpt6luna (OpenAI) | dsflash, dspro | both DeepSeek | A | 174 | 71 | 0.31 | 22 | 0.64 [0.43, 0.84] | 0.034 [-0.017, 0.087] | 0.061 | 0.74, 0.76 | -0.31 | 0.26 |
| gpt6luna (OpenAI) | dsflash, dspro | both DeepSeek | B | 174 | 64 | 0.31 | 20 | 0.75 [0.55, 0.94] | 0.057 [0.011, 0.110] | 0.047 | 0.74, 0.76 | -0.31 | 0.26 |
| gpt6luna (OpenAI) | dsflash, qwen | cross family | A | 173 | 71 | 0.14 | 10 | 0.80 [0.50, 1.00] | 0.035 [0.000, 0.070] | 0.062 | 0.74, 0.76 | -0.43 | 0.41 |
| gpt6luna (OpenAI) | dsflash, qwen | cross family | B | 173 | 63 | 0.21 | 13 | 0.85 [0.62, 1.00] | 0.052 [0.012, 0.093] | 0.047 | 0.74, 0.76 | -0.43 | 0.41 |
| gpt6luna (OpenAI) | dsflash, qwenon | cross family | A | 85 | 32 | 0.09 | 3 | 0.33 [0.00, 1.00] | -0.012 [-0.059, 0.024] | 0.060 | 0.72, 0.72 | -0.48 | 0.43 |
| gpt6luna (OpenAI) | dsflash, qwenon | cross family | B | 85 | 36 | 0.17 | 6 | 0.83 [0.40, 1.00] | 0.047 [0.000, 0.106] | 0.051 | 0.72, 0.72 | -0.48 | 0.43 |
| gpt6luna (OpenAI) | dspro, qwen | cross family | A | 173 | 71 | 0.18 | 13 | 0.77 [0.50, 1.00] | 0.040 [0.000, 0.081] | 0.062 | 0.76, 0.76 | -0.44 | 0.41 |
| gpt6luna (OpenAI) | dspro, qwen | cross family | B | 173 | 63 | 0.21 | 13 | 0.92 [0.75, 1.00] | 0.064 [0.023, 0.104] | 0.047 | 0.76, 0.76 | -0.44 | 0.41 |
| gpt6luna (OpenAI) | dspro, qwenon | cross family | A | 85 | 32 | 0.12 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.047, 0.047] | 0.060 | 0.75, 0.72 | -0.56 | 0.52 |
| gpt6luna (OpenAI) | dspro, qwenon | cross family | B | 85 | 36 | 0.11 | 4 | 1.00 [1.00, 1.00] | 0.047 [0.012, 0.094] | 0.051 | 0.75, 0.72 | -0.56 | 0.52 |
| gpt6luna (OpenAI) | qwen, qwenon | both Qwen | A | 85 | 32 | 0.09 | 3 | 1.00 [1.00, 1.00] | 0.035 [0.000, 0.082] | 0.060 | 0.79, 0.72 | -0.63 | 0.62 |
| gpt6luna (OpenAI) | qwen, qwenon | both Qwen | B | 85 | 36 | 0.19 | 7 | 0.71 [0.33, 1.00] | 0.035 [-0.024, 0.094] | 0.051 | 0.79, 0.72 | -0.63 | 0.62 |
| dsflash (DeepSeek) | flash, haiku | cross family | A | 172 | 84 | 0.20 | 17 | 0.35 [0.13, 0.59] | -0.029 [-0.076, 0.017] | 0.069 | 0.71, 0.70 | -0.42 | 0.38 |
| dsflash (DeepSeek) | flash, haiku | cross family | B | 172 | 72 | 0.14 | 10 | 0.60 [0.25, 0.89] | 0.012 [-0.023, 0.047] | 0.060 | 0.71, 0.70 | -0.42 | 0.38 |
| dsflash (DeepSeek) | flash, sonnet | cross family | A | 158 | 79 | 0.18 | 14 | 0.57 [0.30, 0.83] | 0.013 [-0.032, 0.057] | 0.072 | 0.72, 0.77 | -0.41 | 0.37 |
| dsflash (DeepSeek) | flash, sonnet | cross family | B | 158 | 63 | 0.17 | 11 | 0.55 [0.22, 0.83] | 0.006 [-0.038, 0.045] | 0.060 | 0.72, 0.77 | -0.41 | 0.37 |
| dsflash (DeepSeek) | flash, opus | cross family | A | 127 | 59 | 0.20 | 12 | 0.50 [0.20, 0.80] | 0.000 [-0.055, 0.055] | 0.071 | 0.73, 0.73 | -0.41 | 0.33 |
| dsflash (DeepSeek) | flash, opus | cross family | B | 127 | 54 | 0.19 | 10 | 0.50 [0.18, 0.83] | 0.000 [-0.048, 0.047] | 0.064 | 0.73, 0.73 | -0.41 | 0.33 |
| dsflash (DeepSeek) | flash, gpt62sol | cross family | A | 174 | 85 | 0.22 | 19 | 0.32 [0.11, 0.54] | -0.040 [-0.087, 0.006] | 0.070 | 0.71, 0.63 | -0.29 | 0.25 |
| dsflash (DeepSeek) | flash, gpt62sol | cross family | B | 174 | 72 | 0.19 | 14 | 0.29 [0.07, 0.56] | -0.034 [-0.080, 0.006] | 0.060 | 0.71, 0.63 | -0.29 | 0.25 |
| dsflash (DeepSeek) | flash, gpt6luna | cross family | A | 174 | 85 | 0.18 | 15 | 0.33 [0.08, 0.60] | -0.029 [-0.074, 0.017] | 0.070 | 0.71, 0.66 | -0.34 | 0.29 |
| dsflash (DeepSeek) | flash, gpt6luna | cross family | B | 174 | 72 | 0.17 | 12 | 0.42 [0.12, 0.71] | -0.011 [-0.052, 0.029] | 0.060 | 0.71, 0.66 | -0.34 | 0.29 |
| dsflash (DeepSeek) | flash, dspro | cross family | A | 174 | 85 | 0.13 | 11 | 0.45 [0.14, 0.77] | -0.006 [-0.041, 0.029] | 0.070 | 0.71, 0.76 | -0.48 | 0.48 |
| dsflash (DeepSeek) | flash, dspro | cross family | B | 174 | 72 | 0.08 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.029, 0.029] | 0.060 | 0.71, 0.76 | -0.48 | 0.48 |
| dsflash (DeepSeek) | flash, qwen | cross family | A | 173 | 84 | 0.17 | 14 | 0.57 [0.29, 0.83] | 0.012 [-0.029, 0.058] | 0.070 | 0.71, 0.76 | -0.40 | 0.35 |
| dsflash (DeepSeek) | flash, qwen | cross family | B | 173 | 72 | 0.17 | 12 | 0.42 [0.14, 0.71] | -0.012 [-0.051, 0.029] | 0.060 | 0.71, 0.76 | -0.40 | 0.35 |
| dsflash (DeepSeek) | flash, qwenon | cross family | A | 85 | 38 | 0.26 | 10 | 0.30 [0.00, 0.62] | -0.047 [-0.129, 0.024] | 0.073 | 0.72, 0.72 | -0.34 | 0.23 |
| dsflash (DeepSeek) | flash, qwenon | cross family | B | 85 | 40 | 0.20 | 8 | 0.50 [0.12, 0.86] | 0.000 [-0.059, 0.071] | 0.066 | 0.72, 0.72 | -0.34 | 0.23 |
| dsflash (DeepSeek) | haiku, sonnet | both Claude | A | 157 | 78 | 0.13 | 10 | 0.60 [0.29, 0.90] | 0.013 [-0.025, 0.051] | 0.071 | 0.70, 0.77 | -0.46 | 0.43 |
| dsflash (DeepSeek) | haiku, sonnet | both Claude | B | 157 | 63 | 0.14 | 9 | 0.67 [0.31, 1.00] | 0.019 [-0.013, 0.058] | 0.060 | 0.70, 0.77 | -0.46 | 0.43 |
| dsflash (DeepSeek) | haiku, opus | both Claude | A | 126 | 58 | 0.16 | 9 | 0.56 [0.20, 0.88] | 0.008 [-0.039, 0.055] | 0.070 | 0.71, 0.74 | -0.43 | 0.38 |
| dsflash (DeepSeek) | haiku, opus | both Claude | B | 126 | 54 | 0.15 | 8 | 0.62 [0.25, 1.00] | 0.016 [-0.024, 0.063] | 0.064 | 0.71, 0.74 | -0.43 | 0.38 |
| dsflash (DeepSeek) | haiku, gpt62sol | cross family | A | 172 | 84 | 0.14 | 12 | 0.33 [0.08, 0.62] | -0.023 [-0.064, 0.017] | 0.069 | 0.70, 0.63 | -0.35 | 0.30 |
| dsflash (DeepSeek) | haiku, gpt62sol | cross family | B | 172 | 72 | 0.18 | 13 | 0.38 [0.12, 0.67] | -0.017 [-0.058, 0.023] | 0.060 | 0.70, 0.63 | -0.35 | 0.30 |
| dsflash (DeepSeek) | haiku, gpt6luna | cross family | A | 172 | 84 | 0.14 | 12 | 0.33 [0.08, 0.64] | -0.023 [-0.064, 0.017] | 0.069 | 0.70, 0.66 | -0.39 | 0.35 |
| dsflash (DeepSeek) | haiku, gpt6luna | cross family | B | 172 | 72 | 0.15 | 11 | 0.55 [0.25, 0.86] | 0.006 [-0.034, 0.041] | 0.060 | 0.70, 0.66 | -0.39 | 0.35 |
| dsflash (DeepSeek) | haiku, dspro | cross family | A | 172 | 84 | 0.12 | 10 | 0.50 [0.20, 0.82] | 0.000 [-0.035, 0.035] | 0.069 | 0.70, 0.77 | -0.54 | 0.54 |
| dsflash (DeepSeek) | haiku, dspro | cross family | B | 172 | 72 | 0.10 | 7 | 0.71 [0.33, 1.00] | 0.017 [-0.012, 0.047] | 0.060 | 0.70, 0.77 | -0.54 | 0.54 |
| dsflash (DeepSeek) | haiku, qwen | cross family | A | 171 | 83 | 0.12 | 10 | 0.50 [0.14, 0.82] | 0.000 [-0.035, 0.036] | 0.070 | 0.70, 0.75 | -0.44 | 0.40 |
| dsflash (DeepSeek) | haiku, qwen | cross family | B | 171 | 72 | 0.15 | 11 | 0.55 [0.22, 0.86] | 0.006 [-0.035, 0.046] | 0.061 | 0.70, 0.75 | -0.44 | 0.40 |
| dsflash (DeepSeek) | haiku, qwenon | cross family | A | 84 | 37 | 0.19 | 7 | 0.29 [0.00, 0.67] | -0.036 [-0.107, 0.024] | 0.070 | 0.70, 0.71 | -0.37 | 0.27 |
| dsflash (DeepSeek) | haiku, qwenon | cross family | B | 84 | 40 | 0.23 | 9 | 0.67 [0.33, 1.00] | 0.036 [-0.036, 0.107] | 0.067 | 0.70, 0.71 | -0.37 | 0.27 |
| dsflash (DeepSeek) | sonnet, opus | both Claude | A | 127 | 59 | 0.22 | 13 | 0.46 [0.20, 0.77] | -0.008 [-0.063, 0.047] | 0.071 | 0.80, 0.73 | -0.44 | 0.37 |
| dsflash (DeepSeek) | sonnet, opus | both Claude | B | 127 | 54 | 0.15 | 8 | 0.62 [0.25, 1.00] | 0.016 [-0.024, 0.063] | 0.064 | 0.80, 0.73 | -0.44 | 0.37 |
| dsflash (DeepSeek) | sonnet, gpt62sol | cross family | A | 158 | 79 | 0.15 | 12 | 0.50 [0.20, 0.80] | 0.000 [-0.044, 0.044] | 0.072 | 0.77, 0.64 | -0.34 | 0.29 |
| dsflash (DeepSeek) | sonnet, gpt62sol | cross family | B | 158 | 63 | 0.17 | 11 | 0.55 [0.25, 0.86] | 0.006 [-0.037, 0.045] | 0.060 | 0.77, 0.64 | -0.34 | 0.29 |
| dsflash (DeepSeek) | sonnet, gpt6luna | cross family | A | 158 | 79 | 0.11 | 9 | 0.56 [0.20, 0.89] | 0.006 [-0.032, 0.044] | 0.072 | 0.77, 0.66 | -0.38 | 0.34 |
| dsflash (DeepSeek) | sonnet, gpt6luna | cross family | B | 158 | 63 | 0.17 | 11 | 0.55 [0.22, 0.83] | 0.006 [-0.032, 0.050] | 0.060 | 0.77, 0.66 | -0.38 | 0.34 |
| dsflash (DeepSeek) | sonnet, dspro | cross family | A | 158 | 79 | 0.13 | 10 | 0.50 [0.17, 0.80] | 0.000 [-0.038, 0.044] | 0.072 | 0.77, 0.75 | -0.52 | 0.52 |
| dsflash (DeepSeek) | sonnet, dspro | cross family | B | 158 | 63 | 0.08 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.019, 0.038] | 0.060 | 0.77, 0.75 | -0.52 | 0.52 |
| dsflash (DeepSeek) | sonnet, qwen | cross family | A | 158 | 79 | 0.14 | 11 | 0.64 [0.33, 0.91] | 0.019 [-0.019, 0.057] | 0.072 | 0.77, 0.75 | -0.43 | 0.38 |
| dsflash (DeepSeek) | sonnet, qwen | cross family | B | 158 | 63 | 0.16 | 10 | 0.60 [0.29, 0.91] | 0.013 [-0.025, 0.051] | 0.060 | 0.77, 0.75 | -0.43 | 0.38 |
| dsflash (DeepSeek) | sonnet, qwenon | cross family | A | 84 | 37 | 0.19 | 7 | 0.43 [0.00, 0.80] | -0.012 [-0.071, 0.048] | 0.073 | 0.80, 0.71 | -0.39 | 0.30 |
| dsflash (DeepSeek) | sonnet, qwenon | cross family | B | 84 | 40 | 0.15 | 6 | 0.67 [0.25, 1.00] | 0.024 [-0.036, 0.083] | 0.067 | 0.80, 0.71 | -0.39 | 0.30 |
| dsflash (DeepSeek) | opus, gpt62sol | cross family | A | 127 | 59 | 0.22 | 13 | 0.46 [0.20, 0.75] | -0.008 [-0.063, 0.047] | 0.071 | 0.73, 0.67 | -0.34 | 0.26 |
| dsflash (DeepSeek) | opus, gpt62sol | cross family | B | 127 | 54 | 0.22 | 12 | 0.50 [0.20, 0.80] | 0.000 [-0.055, 0.055] | 0.064 | 0.73, 0.67 | -0.34 | 0.26 |
| dsflash (DeepSeek) | opus, gpt6luna | cross family | A | 127 | 59 | 0.17 | 10 | 0.40 [0.08, 0.71] | -0.016 [-0.063, 0.032] | 0.071 | 0.73, 0.69 | -0.39 | 0.32 |
| dsflash (DeepSeek) | opus, gpt6luna | cross family | B | 127 | 54 | 0.19 | 10 | 0.60 [0.27, 0.91] | 0.016 [-0.032, 0.063] | 0.064 | 0.73, 0.69 | -0.39 | 0.32 |
| dsflash (DeepSeek) | opus, dspro | cross family | A | 127 | 59 | 0.15 | 9 | 0.44 [0.12, 0.82] | -0.008 [-0.055, 0.039] | 0.071 | 0.73, 0.76 | -0.53 | 0.50 |
| dsflash (DeepSeek) | opus, dspro | cross family | B | 127 | 54 | 0.06 | 3 | 0.33 [0.00, 1.00] | -0.008 [-0.039, 0.016] | 0.064 | 0.73, 0.76 | -0.53 | 0.50 |
| dsflash (DeepSeek) | opus, qwen | cross family | A | 127 | 59 | 0.17 | 10 | 0.60 [0.29, 0.90] | 0.016 [-0.032, 0.063] | 0.071 | 0.73, 0.78 | -0.41 | 0.33 |
| dsflash (DeepSeek) | opus, qwen | cross family | B | 127 | 54 | 0.19 | 10 | 0.50 [0.17, 0.82] | 0.000 [-0.054, 0.048] | 0.064 | 0.73, 0.78 | -0.41 | 0.33 |
| dsflash (DeepSeek) | opus, qwenon | cross family | A | 84 | 37 | 0.24 | 9 | 0.44 [0.14, 0.80] | -0.012 [-0.083, 0.060] | 0.073 | 0.71, 0.71 | -0.40 | 0.28 |
| dsflash (DeepSeek) | opus, qwenon | cross family | B | 84 | 40 | 0.23 | 9 | 0.44 [0.11, 0.78] | -0.012 [-0.083, 0.060] | 0.067 | 0.71, 0.71 | -0.40 | 0.28 |
| dsflash (DeepSeek) | gpt62sol, gpt6luna | both OpenAI | A | 174 | 85 | 0.24 | 20 | 0.30 [0.10, 0.50] | -0.046 [-0.098, 0.006] | 0.070 | 0.63, 0.66 | -0.27 | 0.22 |
| dsflash (DeepSeek) | gpt62sol, gpt6luna | both OpenAI | B | 174 | 72 | 0.26 | 19 | 0.47 [0.25, 0.71] | -0.006 [-0.057, 0.045] | 0.060 | 0.63, 0.66 | -0.27 | 0.22 |
| dsflash (DeepSeek) | gpt62sol, dspro | cross family | A | 174 | 85 | 0.09 | 8 | 0.50 [0.12, 0.88] | 0.000 [-0.029, 0.034] | 0.070 | 0.63, 0.76 | -0.41 | 0.41 |
| dsflash (DeepSeek) | gpt62sol, dspro | cross family | B | 174 | 72 | 0.07 | 5 | 0.40 [0.00, 1.00] | -0.006 [-0.034, 0.017] | 0.060 | 0.63, 0.76 | -0.41 | 0.41 |
| dsflash (DeepSeek) | gpt62sol, qwen | cross family | A | 173 | 84 | 0.18 | 15 | 0.53 [0.27, 0.80] | 0.006 [-0.040, 0.047] | 0.070 | 0.63, 0.76 | -0.33 | 0.28 |
| dsflash (DeepSeek) | gpt62sol, qwen | cross family | B | 173 | 72 | 0.21 | 15 | 0.47 [0.21, 0.73] | -0.006 [-0.047, 0.040] | 0.060 | 0.63, 0.76 | -0.33 | 0.28 |
| dsflash (DeepSeek) | gpt62sol, qwenon | cross family | A | 85 | 38 | 0.34 | 13 | 0.38 [0.11, 0.67] | -0.035 [-0.118, 0.047] | 0.073 | 0.67, 0.72 | -0.27 | 0.13 |
| dsflash (DeepSeek) | gpt62sol, qwenon | cross family | B | 85 | 40 | 0.28 | 11 | 0.55 [0.23, 0.83] | 0.012 [-0.071, 0.094] | 0.066 | 0.67, 0.72 | -0.27 | 0.13 |
| dsflash (DeepSeek) | gpt6luna, dspro | cross family | A | 174 | 85 | 0.09 | 8 | 0.50 [0.12, 0.86] | 0.000 [-0.034, 0.029] | 0.070 | 0.66, 0.76 | -0.45 | 0.45 |
| dsflash (DeepSeek) | gpt6luna, dspro | cross family | B | 174 | 72 | 0.08 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.029, 0.029] | 0.060 | 0.66, 0.76 | -0.45 | 0.45 |
| dsflash (DeepSeek) | gpt6luna, qwen | cross family | A | 173 | 84 | 0.17 | 14 | 0.43 [0.18, 0.69] | -0.012 [-0.052, 0.029] | 0.070 | 0.66, 0.76 | -0.37 | 0.32 |
| dsflash (DeepSeek) | gpt6luna, qwen | cross family | B | 173 | 72 | 0.21 | 15 | 0.60 [0.33, 0.85] | 0.017 [-0.023, 0.058] | 0.060 | 0.66, 0.76 | -0.37 | 0.32 |
| dsflash (DeepSeek) | gpt6luna, qwenon | cross family | A | 85 | 38 | 0.24 | 9 | 0.33 [0.00, 0.67] | -0.035 [-0.106, 0.035] | 0.073 | 0.71, 0.72 | -0.30 | 0.22 |
| dsflash (DeepSeek) | gpt6luna, qwenon | cross family | B | 85 | 40 | 0.25 | 10 | 0.70 [0.38, 1.00] | 0.047 [-0.024, 0.118] | 0.066 | 0.71, 0.72 | -0.30 | 0.22 |
| dsflash (DeepSeek) | dspro, qwen | cross family | A | 173 | 84 | 0.11 | 9 | 0.56 [0.20, 0.89] | 0.006 [-0.029, 0.040] | 0.070 | 0.76, 0.76 | -0.50 | 0.50 |
| dsflash (DeepSeek) | dspro, qwen | cross family | B | 173 | 72 | 0.12 | 9 | 0.67 [0.33, 1.00] | 0.017 [-0.017, 0.051] | 0.060 | 0.76, 0.76 | -0.50 | 0.50 |
| dsflash (DeepSeek) | dspro, qwenon | cross family | A | 85 | 38 | 0.16 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.059, 0.059] | 0.073 | 0.75, 0.72 | -0.47 | 0.41 |
| dsflash (DeepSeek) | dspro, qwenon | cross family | B | 85 | 40 | 0.12 | 5 | 0.60 [0.00, 1.00] | 0.012 [-0.035, 0.059] | 0.066 | 0.75, 0.72 | -0.47 | 0.41 |
| dsflash (DeepSeek) | qwen, qwenon | both Qwen | A | 85 | 38 | 0.26 | 10 | 0.50 [0.17, 0.82] | 0.000 [-0.071, 0.071] | 0.073 | 0.79, 0.72 | -0.33 | 0.22 |
| dsflash (DeepSeek) | qwen, qwenon | both Qwen | B | 85 | 40 | 0.25 | 10 | 0.50 [0.17, 0.80] | 0.000 [-0.071, 0.071] | 0.066 | 0.79, 0.72 | -0.33 | 0.22 |
| dspro (DeepSeek) | flash, haiku | cross family | A | 172 | 80 | 0.11 | 9 | 0.22 [0.00, 0.56] | -0.029 [-0.064, 0.006] | 0.061 | 0.71, 0.70 | -0.48 | 0.52 |
| dspro (DeepSeek) | flash, haiku | cross family | B | 172 | 76 | 0.13 | 10 | 0.40 [0.10, 0.73] | -0.012 [-0.052, 0.029] | 0.067 | 0.71, 0.70 | -0.48 | 0.52 |
| dspro (DeepSeek) | flash, sonnet | cross family | A | 158 | 75 | 0.09 | 7 | 0.57 [0.17, 1.00] | 0.006 [-0.025, 0.038] | 0.064 | 0.72, 0.77 | -0.49 | 0.50 |
| dspro (DeepSeek) | flash, sonnet | cross family | B | 158 | 70 | 0.16 | 11 | 0.36 [0.08, 0.67] | -0.019 [-0.057, 0.019] | 0.068 | 0.72, 0.77 | -0.49 | 0.50 |
| dspro (DeepSeek) | flash, opus | cross family | A | 127 | 57 | 0.12 | 7 | 0.43 [0.00, 0.83] | -0.008 [-0.047, 0.032] | 0.060 | 0.73, 0.73 | -0.48 | 0.48 |
| dspro (DeepSeek) | flash, opus | cross family | B | 127 | 59 | 0.15 | 9 | 0.44 [0.11, 0.78] | -0.008 [-0.055, 0.039] | 0.070 | 0.73, 0.73 | -0.48 | 0.48 |
| dspro (DeepSeek) | flash, gpt62sol | cross family | A | 174 | 82 | 0.17 | 14 | 0.29 [0.07, 0.54] | -0.034 [-0.075, 0.006] | 0.063 | 0.71, 0.63 | -0.39 | 0.37 |
| dspro (DeepSeek) | flash, gpt62sol | cross family | B | 174 | 76 | 0.17 | 13 | 0.31 [0.07, 0.60] | -0.029 [-0.069, 0.011] | 0.066 | 0.71, 0.63 | -0.39 | 0.37 |
| dspro (DeepSeek) | flash, gpt6luna | cross family | A | 174 | 82 | 0.12 | 10 | 0.30 [0.00, 0.62] | -0.023 [-0.058, 0.011] | 0.063 | 0.71, 0.66 | -0.39 | 0.41 |
| dspro (DeepSeek) | flash, gpt6luna | cross family | B | 174 | 76 | 0.14 | 11 | 0.36 [0.09, 0.67] | -0.017 [-0.052, 0.022] | 0.066 | 0.71, 0.66 | -0.39 | 0.41 |
| dspro (DeepSeek) | flash, dsflash | cross family | A | 174 | 82 | 0.05 | 4 | 0.00 [0.00, 0.00] | -0.023 [-0.046, -0.006] | 0.063 | 0.71, 0.74 | -0.54 | 0.57 |
| dspro (DeepSeek) | flash, dsflash | cross family | B | 174 | 76 | 0.05 | 4 | 0.25 [0.00, 1.00] | -0.011 [-0.035, 0.011] | 0.066 | 0.71, 0.74 | -0.54 | 0.57 |
| dspro (DeepSeek) | flash, qwen | cross family | A | 173 | 81 | 0.10 | 8 | 0.62 [0.25, 1.00] | 0.012 [-0.018, 0.041] | 0.062 | 0.71, 0.76 | -0.45 | 0.49 |
| dspro (DeepSeek) | flash, qwen | cross family | B | 173 | 76 | 0.12 | 9 | 0.33 [0.00, 0.67] | -0.017 [-0.052, 0.017] | 0.066 | 0.71, 0.76 | -0.45 | 0.49 |
| dspro (DeepSeek) | flash, qwenon | cross family | A | 85 | 38 | 0.16 | 6 | 0.33 [0.00, 0.75] | -0.024 [-0.082, 0.035] | 0.062 | 0.72, 0.72 | -0.48 | 0.46 |
| dspro (DeepSeek) | flash, qwenon | cross family | B | 85 | 39 | 0.10 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.047, 0.047] | 0.074 | 0.72, 0.72 | -0.48 | 0.46 |
| dspro (DeepSeek) | haiku, sonnet | both Claude | A | 157 | 74 | 0.07 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.019, 0.032] | 0.064 | 0.70, 0.77 | -0.53 | 0.56 |
| dspro (DeepSeek) | haiku, sonnet | both Claude | B | 157 | 70 | 0.11 | 8 | 0.38 [0.00, 0.75] | -0.013 [-0.045, 0.019] | 0.068 | 0.70, 0.77 | -0.53 | 0.56 |
| dspro (DeepSeek) | haiku, opus | both Claude | A | 126 | 56 | 0.07 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.032, 0.032] | 0.060 | 0.71, 0.74 | -0.50 | 0.51 |
| dspro (DeepSeek) | haiku, opus | both Claude | B | 126 | 59 | 0.14 | 8 | 0.50 [0.14, 0.86] | 0.000 [-0.048, 0.047] | 0.071 | 0.71, 0.74 | -0.50 | 0.51 |
| dspro (DeepSeek) | haiku, gpt62sol | cross family | A | 172 | 80 | 0.10 | 8 | 0.25 [0.00, 0.60] | -0.023 [-0.058, 0.006] | 0.061 | 0.70, 0.63 | -0.42 | 0.40 |
| dspro (DeepSeek) | haiku, gpt62sol | cross family | B | 172 | 76 | 0.17 | 13 | 0.31 [0.06, 0.57] | -0.029 [-0.070, 0.012] | 0.067 | 0.70, 0.63 | -0.42 | 0.40 |
| dspro (DeepSeek) | haiku, gpt6luna | cross family | A | 172 | 80 | 0.10 | 8 | 0.25 [0.00, 0.60] | -0.023 [-0.053, 0.006] | 0.061 | 0.70, 0.66 | -0.43 | 0.45 |
| dspro (DeepSeek) | haiku, gpt6luna | cross family | B | 172 | 76 | 0.13 | 10 | 0.40 [0.11, 0.71] | -0.012 [-0.047, 0.023] | 0.067 | 0.70, 0.66 | -0.43 | 0.45 |
| dspro (DeepSeek) | haiku, dsflash | cross family | A | 172 | 80 | 0.04 | 3 | 0.33 [0.00, 1.00] | -0.006 [-0.024, 0.012] | 0.061 | 0.70, 0.74 | -0.58 | 0.61 |
| dspro (DeepSeek) | haiku, dsflash | cross family | B | 172 | 76 | 0.07 | 5 | 0.40 [0.00, 1.00] | -0.006 [-0.029, 0.018] | 0.067 | 0.70, 0.74 | -0.58 | 0.61 |
| dspro (DeepSeek) | haiku, qwen | cross family | A | 171 | 79 | 0.05 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.023, 0.023] | 0.061 | 0.70, 0.75 | -0.48 | 0.53 |
| dspro (DeepSeek) | haiku, qwen | cross family | B | 171 | 76 | 0.12 | 9 | 0.33 [0.00, 0.67] | -0.018 [-0.053, 0.017] | 0.067 | 0.70, 0.75 | -0.48 | 0.53 |
| dspro (DeepSeek) | haiku, qwenon | cross family | A | 84 | 37 | 0.08 | 3 | 0.33 [0.00, 1.00] | -0.012 [-0.060, 0.024] | 0.062 | 0.70, 0.71 | -0.51 | 0.51 |
| dspro (DeepSeek) | haiku, qwenon | cross family | B | 84 | 39 | 0.13 | 5 | 0.60 [0.00, 1.00] | 0.012 [-0.036, 0.071] | 0.075 | 0.70, 0.71 | -0.51 | 0.51 |
| dspro (DeepSeek) | sonnet, opus | both Claude | A | 127 | 57 | 0.14 | 8 | 0.38 [0.00, 0.75] | -0.016 [-0.056, 0.031] | 0.060 | 0.80, 0.73 | -0.48 | 0.48 |
| dspro (DeepSeek) | sonnet, opus | both Claude | B | 127 | 59 | 0.15 | 9 | 0.56 [0.18, 0.90] | 0.008 [-0.039, 0.055] | 0.070 | 0.80, 0.73 | -0.48 | 0.48 |
| dspro (DeepSeek) | sonnet, gpt62sol | cross family | A | 158 | 75 | 0.11 | 8 | 0.50 [0.12, 0.88] | 0.000 [-0.038, 0.038] | 0.064 | 0.77, 0.64 | -0.43 | 0.38 |
| dspro (DeepSeek) | sonnet, gpt62sol | cross family | B | 158 | 70 | 0.16 | 11 | 0.45 [0.14, 0.78] | -0.006 [-0.045, 0.038] | 0.068 | 0.77, 0.64 | -0.43 | 0.38 |
| dspro (DeepSeek) | sonnet, gpt6luna | cross family | A | 158 | 75 | 0.08 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.031, 0.032] | 0.064 | 0.77, 0.66 | -0.43 | 0.43 |
| dspro (DeepSeek) | sonnet, gpt6luna | cross family | B | 158 | 70 | 0.14 | 10 | 0.40 [0.10, 0.75] | -0.013 [-0.051, 0.025] | 0.068 | 0.77, 0.66 | -0.43 | 0.43 |
| dspro (DeepSeek) | sonnet, dsflash | cross family | A | 158 | 75 | 0.05 | 4 | 0.25 [0.00, 1.00] | -0.013 [-0.038, 0.013] | 0.064 | 0.77, 0.73 | -0.57 | 0.58 |
| dspro (DeepSeek) | sonnet, dsflash | cross family | B | 158 | 70 | 0.07 | 5 | 0.40 [0.00, 1.00] | -0.006 [-0.032, 0.025] | 0.068 | 0.77, 0.73 | -0.57 | 0.58 |
| dspro (DeepSeek) | sonnet, qwen | cross family | A | 158 | 75 | 0.07 | 5 | 0.80 [0.33, 1.00] | 0.019 [-0.006, 0.050] | 0.064 | 0.77, 0.75 | -0.48 | 0.50 |
| dspro (DeepSeek) | sonnet, qwen | cross family | B | 158 | 70 | 0.14 | 10 | 0.50 [0.17, 0.83] | 0.000 [-0.038, 0.038] | 0.068 | 0.77, 0.75 | -0.48 | 0.50 |
| dspro (DeepSeek) | sonnet, qwenon | cross family | A | 84 | 37 | 0.11 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.048, 0.048] | 0.062 | 0.80, 0.71 | -0.48 | 0.48 |
| dspro (DeepSeek) | sonnet, qwenon | cross family | B | 84 | 39 | 0.10 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.024, 0.071] | 0.075 | 0.80, 0.71 | -0.48 | 0.48 |
| dspro (DeepSeek) | opus, gpt62sol | cross family | A | 127 | 57 | 0.16 | 9 | 0.44 [0.12, 0.80] | -0.008 [-0.055, 0.040] | 0.060 | 0.73, 0.67 | -0.43 | 0.37 |
| dspro (DeepSeek) | opus, gpt62sol | cross family | B | 127 | 59 | 0.20 | 12 | 0.50 [0.20, 0.80] | 0.000 [-0.055, 0.055] | 0.070 | 0.73, 0.67 | -0.43 | 0.37 |
| dspro (DeepSeek) | opus, gpt6luna | cross family | A | 127 | 57 | 0.14 | 8 | 0.38 [0.00, 0.75] | -0.016 [-0.062, 0.024] | 0.060 | 0.73, 0.69 | -0.42 | 0.43 |
| dspro (DeepSeek) | opus, gpt6luna | cross family | B | 127 | 59 | 0.14 | 8 | 0.62 [0.25, 1.00] | 0.016 [-0.031, 0.056] | 0.070 | 0.73, 0.69 | -0.42 | 0.43 |
| dspro (DeepSeek) | opus, dsflash | cross family | A | 127 | 57 | 0.09 | 5 | 0.00 [0.00, 0.00] | -0.039 [-0.078, -0.008] | 0.060 | 0.73, 0.72 | -0.56 | 0.56 |
| dspro (DeepSeek) | opus, dsflash | cross family | B | 127 | 59 | 0.05 | 3 | 0.33 [0.00, 1.00] | -0.008 [-0.032, 0.016] | 0.070 | 0.73, 0.72 | -0.56 | 0.56 |
| dspro (DeepSeek) | opus, qwen | cross family | A | 127 | 57 | 0.11 | 6 | 0.67 [0.20, 1.00] | 0.016 [-0.024, 0.054] | 0.060 | 0.73, 0.78 | -0.46 | 0.46 |
| dspro (DeepSeek) | opus, qwen | cross family | B | 127 | 59 | 0.15 | 9 | 0.56 [0.20, 0.89] | 0.008 [-0.039, 0.055] | 0.070 | 0.73, 0.78 | -0.46 | 0.46 |
| dspro (DeepSeek) | opus, qwenon | cross family | A | 84 | 37 | 0.16 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.060, 0.060] | 0.062 | 0.71, 0.71 | -0.46 | 0.43 |
| dspro (DeepSeek) | opus, qwenon | cross family | B | 84 | 39 | 0.21 | 8 | 0.50 [0.14, 0.88] | 0.000 [-0.071, 0.071] | 0.075 | 0.71, 0.71 | -0.46 | 0.43 |
| dspro (DeepSeek) | gpt62sol, gpt6luna | both OpenAI | A | 174 | 82 | 0.23 | 19 | 0.26 [0.07, 0.50] | -0.052 [-0.102, -0.006] | 0.063 | 0.63, 0.66 | -0.33 | 0.29 |
| dspro (DeepSeek) | gpt62sol, gpt6luna | both OpenAI | B | 174 | 76 | 0.25 | 19 | 0.47 [0.25, 0.71] | -0.006 [-0.058, 0.045] | 0.066 | 0.63, 0.66 | -0.33 | 0.29 |
| dspro (DeepSeek) | gpt62sol, dsflash | cross family | A | 174 | 82 | 0.06 | 5 | 0.00 [0.00, 0.00] | -0.029 [-0.057, -0.006] | 0.063 | 0.63, 0.74 | -0.48 | 0.45 |
| dspro (DeepSeek) | gpt62sol, dsflash | cross family | B | 174 | 76 | 0.09 | 7 | 0.43 [0.00, 0.83] | -0.006 [-0.035, 0.023] | 0.066 | 0.63, 0.74 | -0.48 | 0.45 |
| dspro (DeepSeek) | gpt62sol, qwen | cross family | A | 173 | 81 | 0.11 | 9 | 0.56 [0.20, 0.89] | 0.006 [-0.029, 0.041] | 0.062 | 0.63, 0.76 | -0.39 | 0.38 |
| dspro (DeepSeek) | gpt62sol, qwen | cross family | B | 173 | 76 | 0.21 | 16 | 0.50 [0.25, 0.75] | 0.000 [-0.046, 0.047] | 0.066 | 0.63, 0.76 | -0.39 | 0.38 |
| dspro (DeepSeek) | gpt62sol, qwenon | cross family | A | 85 | 38 | 0.24 | 9 | 0.33 [0.00, 0.67] | -0.035 [-0.106, 0.024] | 0.062 | 0.67, 0.72 | -0.42 | 0.33 |
| dspro (DeepSeek) | gpt62sol, qwenon | cross family | B | 85 | 39 | 0.23 | 9 | 0.56 [0.20, 0.88] | 0.012 [-0.059, 0.082] | 0.074 | 0.67, 0.72 | -0.42 | 0.33 |
| dspro (DeepSeek) | gpt6luna, dsflash | cross family | A | 174 | 82 | 0.06 | 5 | 0.20 [0.00, 0.67] | -0.017 [-0.045, 0.006] | 0.063 | 0.66, 0.74 | -0.48 | 0.48 |
| dspro (DeepSeek) | gpt6luna, dsflash | cross family | B | 174 | 76 | 0.08 | 6 | 0.33 [0.00, 0.75] | -0.011 [-0.040, 0.017] | 0.066 | 0.66, 0.74 | -0.48 | 0.48 |
| dspro (DeepSeek) | gpt6luna, qwen | cross family | A | 173 | 81 | 0.12 | 10 | 0.50 [0.17, 0.82] | 0.000 [-0.035, 0.035] | 0.062 | 0.66, 0.76 | -0.39 | 0.41 |
| dspro (DeepSeek) | gpt6luna, qwen | cross family | B | 173 | 76 | 0.18 | 14 | 0.57 [0.30, 0.83] | 0.012 [-0.029, 0.053] | 0.066 | 0.66, 0.76 | -0.39 | 0.41 |
| dspro (DeepSeek) | gpt6luna, qwenon | cross family | A | 85 | 38 | 0.18 | 7 | 0.29 [0.00, 0.67] | -0.035 [-0.094, 0.024] | 0.062 | 0.71, 0.72 | -0.42 | 0.42 |
| dspro (DeepSeek) | gpt6luna, qwenon | cross family | B | 85 | 39 | 0.13 | 5 | 0.80 [0.33, 1.00] | 0.035 [-0.012, 0.082] | 0.074 | 0.71, 0.72 | -0.42 | 0.42 |
| dspro (DeepSeek) | dsflash, qwen | cross family | A | 173 | 81 | 0.02 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.017, 0.017] | 0.062 | 0.74, 0.76 | -0.54 | 0.57 |
| dspro (DeepSeek) | dsflash, qwen | cross family | B | 173 | 76 | 0.07 | 5 | 0.40 [0.00, 1.00] | -0.006 [-0.035, 0.018] | 0.066 | 0.74, 0.76 | -0.54 | 0.57 |
| dspro (DeepSeek) | dsflash, qwenon | cross family | A | 85 | 38 | 0.05 | 2 | 0.00 [0.00, 0.00] | -0.024 [-0.059, 0.000] | 0.062 | 0.72, 0.72 | -0.55 | 0.52 |
| dspro (DeepSeek) | dsflash, qwenon | cross family | B | 85 | 39 | 0.05 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.035, 0.035] | 0.074 | 0.72, 0.72 | -0.55 | 0.52 |
| dspro (DeepSeek) | qwen, qwenon | both Qwen | A | 85 | 38 | 0.16 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.059, 0.059] | 0.062 | 0.79, 0.72 | -0.43 | 0.43 |
| dspro (DeepSeek) | qwen, qwenon | both Qwen | B | 85 | 39 | 0.18 | 7 | 0.57 [0.17, 1.00] | 0.012 [-0.047, 0.071] | 0.074 | 0.79, 0.72 | -0.43 | 0.43 |
| qwen (Qwen) | flash, haiku | cross family | A | 171 | 77 | 0.17 | 13 | 0.23 [0.00, 0.50] | -0.041 [-0.083, 0.000] | 0.049 | 0.71, 0.70 | -0.55 | 0.49 |
| qwen (Qwen) | flash, haiku | cross family | B | 171 | 61 | 0.13 | 8 | 0.75 [0.40, 1.00] | 0.023 [-0.006, 0.058] | 0.044 | 0.71, 0.70 | -0.55 | 0.49 |
| qwen (Qwen) | flash, sonnet | cross family | A | 158 | 71 | 0.11 | 8 | 0.38 [0.00, 0.75] | -0.013 [-0.051, 0.025] | 0.049 | 0.72, 0.77 | -0.60 | 0.53 |
| qwen (Qwen) | flash, sonnet | cross family | B | 158 | 57 | 0.14 | 8 | 0.62 [0.25, 1.00] | 0.013 [-0.019, 0.050] | 0.045 | 0.72, 0.77 | -0.60 | 0.53 |
| qwen (Qwen) | flash, opus | cross family | A | 127 | 55 | 0.13 | 7 | 0.29 [0.00, 0.67] | -0.024 [-0.063, 0.016] | 0.052 | 0.73, 0.73 | -0.59 | 0.56 |
| qwen (Qwen) | flash, opus | cross family | B | 127 | 47 | 0.11 | 5 | 0.80 [0.33, 1.00] | 0.024 [-0.008, 0.062] | 0.044 | 0.73, 0.73 | -0.59 | 0.56 |
| qwen (Qwen) | flash, gpt62sol | cross family | A | 173 | 78 | 0.12 | 9 | 0.11 [0.00, 0.38] | -0.040 [-0.076, -0.006] | 0.048 | 0.71, 0.63 | -0.58 | 0.52 |
| qwen (Qwen) | flash, gpt62sol | cross family | B | 173 | 62 | 0.11 | 7 | 0.43 [0.00, 0.83] | -0.006 [-0.035, 0.023] | 0.045 | 0.71, 0.63 | -0.58 | 0.52 |
| qwen (Qwen) | flash, gpt6luna | cross family | A | 173 | 78 | 0.10 | 8 | 0.38 [0.00, 0.75] | -0.012 [-0.041, 0.017] | 0.048 | 0.71, 0.66 | -0.56 | 0.52 |
| qwen (Qwen) | flash, gpt6luna | cross family | B | 173 | 62 | 0.06 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.023, 0.023] | 0.045 | 0.71, 0.66 | -0.56 | 0.52 |
| qwen (Qwen) | flash, dsflash | cross family | A | 173 | 78 | 0.13 | 10 | 0.20 [0.00, 0.50] | -0.035 [-0.070, 0.000] | 0.048 | 0.71, 0.74 | -0.52 | 0.44 |
| qwen (Qwen) | flash, dsflash | cross family | B | 173 | 62 | 0.10 | 6 | 0.67 [0.25, 1.00] | 0.012 [-0.017, 0.040] | 0.045 | 0.71, 0.74 | -0.52 | 0.44 |
| qwen (Qwen) | flash, dspro | cross family | A | 173 | 78 | 0.13 | 10 | 0.40 [0.10, 0.73] | -0.012 [-0.047, 0.023] | 0.048 | 0.71, 0.76 | -0.57 | 0.50 |
| qwen (Qwen) | flash, dspro | cross family | B | 173 | 62 | 0.10 | 6 | 0.67 [0.25, 1.00] | 0.012 [-0.012, 0.040] | 0.045 | 0.71, 0.76 | -0.57 | 0.50 |
| qwen (Qwen) | flash, qwenon | cross family | A | 85 | 37 | 0.11 | 4 | 0.00 [0.00, 0.00] | -0.047 [-0.094, -0.012] | 0.056 | 0.72, 0.72 | -0.64 | 0.61 |
| qwen (Qwen) | flash, qwenon | cross family | B | 85 | 35 | 0.03 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.035] | 0.049 | 0.72, 0.72 | -0.64 | 0.61 |
| qwen (Qwen) | haiku, sonnet | both Claude | A | 157 | 70 | 0.11 | 8 | 0.50 [0.12, 0.88] | 0.000 [-0.038, 0.038] | 0.049 | 0.70, 0.77 | -0.59 | 0.52 |
| qwen (Qwen) | haiku, sonnet | both Claude | B | 157 | 57 | 0.16 | 9 | 0.67 [0.33, 1.00] | 0.019 [-0.019, 0.057] | 0.046 | 0.70, 0.77 | -0.59 | 0.52 |
| qwen (Qwen) | haiku, opus | both Claude | A | 126 | 54 | 0.11 | 6 | 0.33 [0.00, 0.80] | -0.016 [-0.055, 0.024] | 0.052 | 0.71, 0.74 | -0.59 | 0.54 |
| qwen (Qwen) | haiku, opus | both Claude | B | 126 | 47 | 0.13 | 6 | 0.67 [0.17, 1.00] | 0.016 [-0.016, 0.056] | 0.045 | 0.71, 0.74 | -0.59 | 0.54 |
| qwen (Qwen) | haiku, gpt62sol | cross family | A | 171 | 77 | 0.08 | 6 | 0.17 [0.00, 0.50] | -0.023 [-0.053, 0.000] | 0.049 | 0.70, 0.63 | -0.56 | 0.51 |
| qwen (Qwen) | haiku, gpt62sol | cross family | B | 171 | 61 | 0.13 | 8 | 0.50 [0.14, 0.86] | 0.000 [-0.030, 0.035] | 0.044 | 0.70, 0.63 | -0.56 | 0.51 |
| qwen (Qwen) | haiku, gpt6luna | cross family | A | 171 | 77 | 0.12 | 9 | 0.44 [0.12, 0.80] | -0.006 [-0.041, 0.029] | 0.049 | 0.70, 0.66 | -0.54 | 0.50 |
| qwen (Qwen) | haiku, gpt6luna | cross family | B | 171 | 61 | 0.10 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.029, 0.029] | 0.044 | 0.70, 0.66 | -0.54 | 0.50 |
| qwen (Qwen) | haiku, dsflash | cross family | A | 171 | 77 | 0.14 | 11 | 0.36 [0.09, 0.67] | -0.018 [-0.053, 0.018] | 0.049 | 0.70, 0.74 | -0.50 | 0.42 |
| qwen (Qwen) | haiku, dsflash | cross family | B | 171 | 61 | 0.16 | 10 | 0.50 [0.17, 0.83] | 0.000 [-0.035, 0.035] | 0.044 | 0.70, 0.74 | -0.50 | 0.42 |
| qwen (Qwen) | haiku, dspro | cross family | A | 171 | 77 | 0.14 | 11 | 0.45 [0.14, 0.78] | -0.006 [-0.041, 0.035] | 0.049 | 0.70, 0.77 | -0.55 | 0.48 |
| qwen (Qwen) | haiku, dspro | cross family | B | 171 | 61 | 0.15 | 9 | 0.56 [0.20, 0.88] | 0.006 [-0.029, 0.041] | 0.044 | 0.70, 0.77 | -0.55 | 0.48 |
| qwen (Qwen) | haiku, qwenon | cross family | A | 84 | 36 | 0.06 | 2 | 0.00 [0.00, 0.00] | -0.024 [-0.060, 0.000] | 0.056 | 0.70, 0.71 | -0.67 | 0.63 |
| qwen (Qwen) | haiku, qwenon | cross family | B | 84 | 35 | 0.09 | 3 | 0.67 [0.00, 1.00] | 0.012 [-0.024, 0.060] | 0.050 | 0.70, 0.71 | -0.67 | 0.63 |
| qwen (Qwen) | sonnet, opus | both Claude | A | 127 | 55 | 0.15 | 8 | 0.25 [0.00, 0.60] | -0.031 [-0.079, 0.008] | 0.052 | 0.80, 0.73 | -0.61 | 0.56 |
| qwen (Qwen) | sonnet, opus | both Claude | B | 127 | 47 | 0.13 | 6 | 0.67 [0.25, 1.00] | 0.016 [-0.016, 0.055] | 0.044 | 0.80, 0.73 | -0.61 | 0.56 |
| qwen (Qwen) | sonnet, gpt62sol | cross family | A | 158 | 71 | 0.07 | 5 | 0.20 [0.00, 0.67] | -0.019 [-0.045, 0.006] | 0.049 | 0.77, 0.64 | -0.60 | 0.54 |
| qwen (Qwen) | sonnet, gpt62sol | cross family | B | 158 | 57 | 0.09 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.019, 0.038] | 0.045 | 0.77, 0.64 | -0.60 | 0.54 |
| qwen (Qwen) | sonnet, gpt6luna | cross family | A | 158 | 71 | 0.08 | 6 | 0.67 [0.22, 1.00] | 0.013 [-0.019, 0.044] | 0.049 | 0.77, 0.66 | -0.59 | 0.54 |
| qwen (Qwen) | sonnet, gpt6luna | cross family | B | 158 | 57 | 0.07 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.025, 0.025] | 0.045 | 0.77, 0.66 | -0.59 | 0.54 |
| qwen (Qwen) | sonnet, dsflash | cross family | A | 158 | 71 | 0.13 | 9 | 0.33 [0.00, 0.67] | -0.019 [-0.057, 0.019] | 0.049 | 0.77, 0.73 | -0.54 | 0.46 |
| qwen (Qwen) | sonnet, dsflash | cross family | B | 158 | 57 | 0.16 | 9 | 0.67 [0.33, 1.00] | 0.019 [-0.019, 0.057] | 0.045 | 0.77, 0.73 | -0.54 | 0.46 |
| qwen (Qwen) | sonnet, dspro | cross family | A | 158 | 71 | 0.11 | 8 | 0.50 [0.11, 0.88] | 0.000 [-0.032, 0.038] | 0.049 | 0.77, 0.75 | -0.60 | 0.52 |
| qwen (Qwen) | sonnet, dspro | cross family | B | 158 | 57 | 0.14 | 8 | 0.75 [0.40, 1.00] | 0.025 [-0.006, 0.063] | 0.045 | 0.77, 0.75 | -0.60 | 0.52 |
| qwen (Qwen) | sonnet, qwenon | cross family | A | 84 | 36 | 0.08 | 3 | 0.00 [0.00, 0.00] | -0.036 [-0.083, 0.000] | 0.056 | 0.80, 0.71 | -0.65 | 0.59 |
| qwen (Qwen) | sonnet, qwenon | cross family | B | 84 | 35 | 0.06 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.036, 0.036] | 0.050 | 0.80, 0.71 | -0.65 | 0.59 |
| qwen (Qwen) | opus, gpt62sol | cross family | A | 127 | 55 | 0.11 | 6 | 0.17 [0.00, 0.50] | -0.031 [-0.071, 0.000] | 0.052 | 0.73, 0.67 | -0.61 | 0.61 |
| qwen (Qwen) | opus, gpt62sol | cross family | B | 127 | 47 | 0.13 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.039, 0.039] | 0.044 | 0.73, 0.67 | -0.61 | 0.61 |
| qwen (Qwen) | opus, gpt6luna | cross family | A | 127 | 55 | 0.11 | 6 | 0.33 [0.00, 0.80] | -0.016 [-0.055, 0.024] | 0.052 | 0.73, 0.69 | -0.59 | 0.59 |
| qwen (Qwen) | opus, gpt6luna | cross family | B | 127 | 47 | 0.09 | 4 | 0.75 [0.00, 1.00] | 0.016 [-0.016, 0.048] | 0.044 | 0.73, 0.69 | -0.59 | 0.59 |
| qwen (Qwen) | opus, dsflash | cross family | A | 127 | 55 | 0.15 | 8 | 0.12 [0.00, 0.42] | -0.047 [-0.094, -0.008] | 0.052 | 0.73, 0.72 | -0.53 | 0.47 |
| qwen (Qwen) | opus, dsflash | cross family | B | 127 | 47 | 0.13 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.039, 0.039] | 0.044 | 0.73, 0.72 | -0.53 | 0.47 |
| qwen (Qwen) | opus, dspro | cross family | A | 127 | 55 | 0.11 | 6 | 0.33 [0.00, 0.80] | -0.016 [-0.055, 0.023] | 0.052 | 0.73, 0.76 | -0.60 | 0.54 |
| qwen (Qwen) | opus, dspro | cross family | B | 127 | 47 | 0.09 | 4 | 0.75 [0.00, 1.00] | 0.016 [-0.016, 0.048] | 0.044 | 0.73, 0.76 | -0.60 | 0.54 |
| qwen (Qwen) | opus, qwenon | cross family | A | 84 | 36 | 0.08 | 3 | 0.00 [0.00, 0.00] | -0.036 [-0.083, 0.000] | 0.056 | 0.71, 0.71 | -0.69 | 0.70 |
| qwen (Qwen) | opus, qwenon | cross family | B | 84 | 35 | 0.11 | 4 | 0.25 [0.00, 0.80] | -0.024 [-0.071, 0.024] | 0.050 | 0.71, 0.71 | -0.69 | 0.70 |
| qwen (Qwen) | gpt62sol, gpt6luna | both OpenAI | A | 173 | 78 | 0.13 | 10 | 0.20 [0.00, 0.50] | -0.035 [-0.075, 0.000] | 0.048 | 0.63, 0.66 | -0.56 | 0.54 |
| qwen (Qwen) | gpt62sol, gpt6luna | both OpenAI | B | 173 | 62 | 0.16 | 10 | 0.50 [0.17, 0.83] | 0.000 [-0.035, 0.035] | 0.045 | 0.63, 0.66 | -0.56 | 0.54 |
| qwen (Qwen) | gpt62sol, dsflash | cross family | A | 173 | 78 | 0.09 | 7 | 0.14 [0.00, 0.50] | -0.029 [-0.058, 0.000] | 0.048 | 0.63, 0.74 | -0.53 | 0.46 |
| qwen (Qwen) | gpt62sol, dsflash | cross family | B | 173 | 62 | 0.08 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.018, 0.029] | 0.045 | 0.63, 0.74 | -0.53 | 0.46 |
| qwen (Qwen) | gpt62sol, dspro | cross family | A | 173 | 78 | 0.03 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.017, 0.017] | 0.048 | 0.63, 0.76 | -0.58 | 0.51 |
| qwen (Qwen) | gpt62sol, dspro | cross family | B | 173 | 62 | 0.08 | 5 | 0.60 [0.00, 1.00] | 0.006 [-0.017, 0.035] | 0.045 | 0.63, 0.76 | -0.58 | 0.51 |
| qwen (Qwen) | gpt62sol, qwenon | cross family | A | 85 | 37 | 0.11 | 4 | 0.00 [0.00, 0.00] | -0.047 [-0.094, -0.012] | 0.056 | 0.67, 0.72 | -0.68 | 0.66 |
| qwen (Qwen) | gpt62sol, qwenon | cross family | B | 85 | 35 | 0.14 | 5 | 0.40 [0.00, 1.00] | -0.012 [-0.071, 0.035] | 0.049 | 0.67, 0.72 | -0.68 | 0.66 |
| qwen (Qwen) | gpt6luna, dsflash | cross family | A | 173 | 78 | 0.09 | 7 | 0.43 [0.00, 0.86] | -0.006 [-0.035, 0.023] | 0.048 | 0.66, 0.74 | -0.50 | 0.46 |
| qwen (Qwen) | gpt6luna, dsflash | cross family | B | 173 | 62 | 0.10 | 6 | 0.33 [0.00, 0.80] | -0.012 [-0.041, 0.012] | 0.045 | 0.66, 0.74 | -0.50 | 0.46 |
| qwen (Qwen) | gpt6luna, dspro | cross family | A | 173 | 78 | 0.08 | 6 | 0.83 [0.49, 1.00] | 0.023 [0.000, 0.052] | 0.048 | 0.66, 0.76 | -0.55 | 0.51 |
| qwen (Qwen) | gpt6luna, dspro | cross family | B | 173 | 62 | 0.06 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.023, 0.023] | 0.045 | 0.66, 0.76 | -0.55 | 0.51 |
| qwen (Qwen) | gpt6luna, qwenon | cross family | A | 85 | 37 | 0.05 | 2 | 0.00 [0.00, 0.00] | -0.024 [-0.059, 0.000] | 0.056 | 0.71, 0.72 | -0.67 | 0.66 |
| qwen (Qwen) | gpt6luna, qwenon | cross family | B | 85 | 35 | 0.09 | 3 | 0.67 [0.00, 1.00] | 0.012 [-0.024, 0.059] | 0.049 | 0.71, 0.72 | -0.67 | 0.66 |
| qwen (Qwen) | dsflash, dspro | both DeepSeek | A | 173 | 78 | 0.18 | 14 | 0.50 [0.23, 0.78] | 0.000 [-0.040, 0.041] | 0.048 | 0.74, 0.76 | -0.52 | 0.43 |
| qwen (Qwen) | dsflash, dspro | both DeepSeek | B | 173 | 62 | 0.19 | 12 | 0.50 [0.18, 0.82] | 0.000 [-0.040, 0.040] | 0.045 | 0.74, 0.76 | -0.52 | 0.43 |
| qwen (Qwen) | dsflash, qwenon | cross family | A | 85 | 37 | 0.11 | 4 | 0.00 [0.00, 0.00] | -0.047 [-0.094, -0.012] | 0.056 | 0.72, 0.72 | -0.58 | 0.51 |
| qwen (Qwen) | dsflash, qwenon | cross family | B | 85 | 35 | 0.06 | 2 | 0.00 [0.00, 0.00] | -0.024 [-0.059, 0.000] | 0.049 | 0.72, 0.72 | -0.58 | 0.51 |
| qwen (Qwen) | dspro, qwenon | cross family | A | 85 | 37 | 0.05 | 2 | 0.00 [0.00, 0.00] | -0.024 [-0.059, 0.000] | 0.056 | 0.75, 0.72 | -0.66 | 0.61 |
| qwen (Qwen) | dspro, qwenon | cross family | B | 85 | 35 | 0.06 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.035, 0.035] | 0.049 | 0.75, 0.72 | -0.66 | 0.61 |
| qwenon (Qwen) | flash, haiku | cross family | A | 84 | 37 | 0.16 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.060, 0.060] | 0.064 | 0.71, 0.70 | -0.57 | 0.52 |
| qwenon (Qwen) | flash, haiku | cross family | B | 84 | 41 | 0.10 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.048, 0.048] | 0.062 | 0.71, 0.70 | -0.57 | 0.52 |
| qwenon (Qwen) | flash, sonnet | cross family | A | 84 | 37 | 0.11 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.024, 0.071] | 0.063 | 0.73, 0.80 | -0.55 | 0.51 |
| qwenon (Qwen) | flash, sonnet | cross family | B | 84 | 41 | 0.10 | 4 | 0.50 [0.00, 1.00] | 0.000 [-0.048, 0.048] | 0.062 | 0.73, 0.80 | -0.55 | 0.51 |
| qwenon (Qwen) | flash, opus | cross family | A | 84 | 37 | 0.08 | 3 | 0.33 [0.00, 1.00] | -0.012 [-0.060, 0.024] | 0.063 | 0.73, 0.71 | -0.61 | 0.63 |
| qwenon (Qwen) | flash, opus | cross family | B | 84 | 41 | 0.05 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.036, 0.036] | 0.062 | 0.73, 0.71 | -0.61 | 0.63 |
| qwenon (Qwen) | flash, gpt62sol | cross family | A | 85 | 38 | 0.08 | 3 | 0.33 [0.00, 1.00] | -0.012 [-0.047, 0.024] | 0.064 | 0.72, 0.67 | -0.64 | 0.63 |
| qwenon (Qwen) | flash, gpt62sol | cross family | B | 85 | 41 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.061 | 0.72, 0.67 | -0.64 | 0.63 |
| qwenon (Qwen) | flash, gpt6luna | cross family | A | 85 | 38 | 0.11 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.024, 0.071] | 0.064 | 0.72, 0.71 | -0.59 | 0.55 |
| qwenon (Qwen) | flash, gpt6luna | cross family | B | 85 | 41 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.061 | 0.72, 0.71 | -0.59 | 0.55 |
| qwenon (Qwen) | flash, dsflash | cross family | A | 85 | 38 | 0.13 | 5 | 0.40 [0.00, 1.00] | -0.012 [-0.071, 0.035] | 0.064 | 0.72, 0.72 | -0.44 | 0.42 |
| qwenon (Qwen) | flash, dsflash | cross family | B | 85 | 41 | 0.07 | 3 | 0.33 [0.00, 1.00] | -0.012 [-0.047, 0.024] | 0.061 | 0.72, 0.72 | -0.44 | 0.42 |
| qwenon (Qwen) | flash, dspro | cross family | A | 85 | 38 | 0.16 | 6 | 0.50 [0.00, 1.00] | 0.000 [-0.059, 0.059] | 0.064 | 0.72, 0.75 | -0.51 | 0.48 |
| qwenon (Qwen) | flash, dspro | cross family | B | 85 | 41 | 0.07 | 3 | 0.67 [0.00, 1.00] | 0.012 [-0.024, 0.059] | 0.061 | 0.72, 0.75 | -0.51 | 0.48 |
| qwenon (Qwen) | flash, qwen | cross family | A | 85 | 38 | 0.11 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.024, 0.071] | 0.064 | 0.72, 0.79 | -0.63 | 0.62 |
| qwenon (Qwen) | flash, qwen | cross family | B | 85 | 41 | 0.02 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.035] | 0.061 | 0.72, 0.79 | -0.63 | 0.62 |
| qwenon (Qwen) | haiku, sonnet | both Claude | A | 83 | 36 | 0.14 | 5 | 0.80 [0.33, 1.00] | 0.036 [-0.012, 0.084] | 0.064 | 0.71, 0.80 | -0.55 | 0.50 |
| qwenon (Qwen) | haiku, sonnet | both Claude | B | 83 | 41 | 0.12 | 5 | 0.60 [0.00, 1.00] | 0.012 [-0.048, 0.072] | 0.062 | 0.71, 0.80 | -0.55 | 0.50 |
| qwenon (Qwen) | haiku, opus | both Claude | A | 83 | 36 | 0.06 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.036, 0.036] | 0.064 | 0.71, 0.72 | -0.64 | 0.63 |
| qwenon (Qwen) | haiku, opus | both Claude | B | 83 | 41 | 0.07 | 3 | 0.67 [0.00, 1.00] | 0.012 [-0.024, 0.048] | 0.062 | 0.71, 0.72 | -0.64 | 0.63 |
| qwenon (Qwen) | haiku, gpt62sol | cross family | A | 84 | 37 | 0.05 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.036, 0.036] | 0.064 | 0.70, 0.67 | -0.65 | 0.62 |
| qwenon (Qwen) | haiku, gpt62sol | cross family | B | 84 | 41 | 0.05 | 2 | 0.00 [0.00, 0.00] | -0.024 [-0.060, 0.000] | 0.062 | 0.70, 0.67 | -0.65 | 0.62 |
| qwenon (Qwen) | haiku, gpt6luna | cross family | A | 84 | 37 | 0.11 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.024, 0.071] | 0.064 | 0.70, 0.71 | -0.61 | 0.55 |
| qwenon (Qwen) | haiku, gpt6luna | cross family | B | 84 | 41 | 0.07 | 3 | 0.33 [0.00, 1.00] | -0.012 [-0.048, 0.024] | 0.062 | 0.70, 0.71 | -0.61 | 0.55 |
| qwenon (Qwen) | haiku, dsflash | cross family | A | 84 | 37 | 0.11 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.024, 0.071] | 0.064 | 0.70, 0.71 | -0.44 | 0.41 |
| qwenon (Qwen) | haiku, dsflash | cross family | B | 84 | 41 | 0.12 | 5 | 0.40 [0.00, 1.00] | -0.012 [-0.060, 0.036] | 0.062 | 0.70, 0.71 | -0.44 | 0.41 |
| qwenon (Qwen) | haiku, dspro | cross family | A | 84 | 37 | 0.14 | 5 | 0.60 [0.00, 1.00] | 0.012 [-0.036, 0.060] | 0.064 | 0.70, 0.75 | -0.51 | 0.47 |
| qwenon (Qwen) | haiku, dspro | cross family | B | 84 | 41 | 0.15 | 6 | 0.67 [0.25, 1.00] | 0.024 [-0.036, 0.083] | 0.062 | 0.70, 0.75 | -0.51 | 0.47 |
| qwenon (Qwen) | haiku, qwen | cross family | A | 84 | 37 | 0.05 | 2 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.060] | 0.064 | 0.70, 0.79 | -0.64 | 0.60 |
| qwenon (Qwen) | haiku, qwen | cross family | B | 84 | 41 | 0.07 | 3 | 1.00 [1.00, 1.00] | 0.036 [0.000, 0.083] | 0.062 | 0.70, 0.79 | -0.64 | 0.60 |
| qwenon (Qwen) | sonnet, opus | both Claude | A | 84 | 37 | 0.08 | 3 | 0.33 [0.00, 1.00] | -0.012 [-0.048, 0.024] | 0.063 | 0.80, 0.71 | -0.57 | 0.59 |
| qwenon (Qwen) | sonnet, opus | both Claude | B | 84 | 41 | 0.10 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.024, 0.071] | 0.062 | 0.80, 0.71 | -0.57 | 0.59 |
| qwenon (Qwen) | sonnet, gpt62sol | cross family | A | 84 | 37 | 0.05 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.036, 0.036] | 0.063 | 0.80, 0.68 | -0.63 | 0.61 |
| qwenon (Qwen) | sonnet, gpt62sol | cross family | B | 84 | 41 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.062 | 0.80, 0.68 | -0.63 | 0.61 |
| qwenon (Qwen) | sonnet, gpt6luna | cross family | A | 84 | 37 | 0.11 | 4 | 1.00 [1.00, 1.00] | 0.048 [0.012, 0.095] | 0.063 | 0.80, 0.70 | -0.56 | 0.52 |
| qwenon (Qwen) | sonnet, gpt6luna | cross family | B | 84 | 41 | 0.02 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.036] | 0.062 | 0.80, 0.70 | -0.56 | 0.52 |
| qwenon (Qwen) | sonnet, dsflash | cross family | A | 84 | 37 | 0.19 | 7 | 0.57 [0.20, 1.00] | 0.012 [-0.048, 0.071] | 0.063 | 0.80, 0.71 | -0.41 | 0.38 |
| qwenon (Qwen) | sonnet, dsflash | cross family | B | 84 | 41 | 0.15 | 6 | 0.67 [0.22, 1.00] | 0.024 [-0.036, 0.083] | 0.062 | 0.80, 0.71 | -0.41 | 0.38 |
| qwenon (Qwen) | sonnet, dspro | cross family | A | 84 | 37 | 0.16 | 6 | 0.67 [0.25, 1.00] | 0.024 [-0.024, 0.083] | 0.063 | 0.80, 0.75 | -0.48 | 0.45 |
| qwenon (Qwen) | sonnet, dspro | cross family | B | 84 | 41 | 0.12 | 5 | 0.80 [0.33, 1.00] | 0.036 [-0.012, 0.095] | 0.062 | 0.80, 0.75 | -0.48 | 0.45 |
| qwenon (Qwen) | sonnet, qwen | cross family | A | 84 | 37 | 0.08 | 3 | 0.67 [0.00, 1.00] | 0.012 [-0.024, 0.060] | 0.063 | 0.80, 0.79 | -0.60 | 0.58 |
| qwenon (Qwen) | sonnet, qwen | cross family | B | 84 | 41 | 0.05 | 2 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.060] | 0.062 | 0.80, 0.79 | -0.60 | 0.58 |
| qwenon (Qwen) | opus, gpt62sol | cross family | A | 84 | 37 | 0.05 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.036, 0.036] | 0.063 | 0.71, 0.68 | -0.69 | 0.73 |
| qwenon (Qwen) | opus, gpt62sol | cross family | B | 84 | 41 | 0.02 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.036] | 0.062 | 0.71, 0.68 | -0.69 | 0.73 |
| qwenon (Qwen) | opus, gpt6luna | cross family | A | 84 | 37 | 0.05 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.036, 0.036] | 0.063 | 0.71, 0.70 | -0.62 | 0.64 |
| qwenon (Qwen) | opus, gpt6luna | cross family | B | 84 | 41 | 0.05 | 2 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.060] | 0.062 | 0.71, 0.70 | -0.62 | 0.64 |
| qwenon (Qwen) | opus, dsflash | cross family | A | 84 | 37 | 0.11 | 4 | 0.25 [0.00, 0.99] | -0.024 [-0.071, 0.024] | 0.063 | 0.71, 0.71 | -0.47 | 0.50 |
| qwenon (Qwen) | opus, dsflash | cross family | B | 84 | 41 | 0.10 | 4 | 0.75 [0.00, 1.00] | 0.024 [-0.024, 0.071] | 0.062 | 0.71, 0.71 | -0.47 | 0.50 |
| qwenon (Qwen) | opus, dspro | cross family | A | 84 | 37 | 0.05 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.036, 0.036] | 0.063 | 0.71, 0.75 | -0.54 | 0.57 |
| qwenon (Qwen) | opus, dspro | cross family | B | 84 | 41 | 0.07 | 3 | 1.00 [1.00, 1.00] | 0.036 [0.000, 0.083] | 0.062 | 0.71, 0.75 | -0.54 | 0.57 |
| qwenon (Qwen) | opus, qwen | cross family | A | 84 | 37 | 0.03 | 1 | 0.00 [0.00, 0.00] | -0.012 [-0.036, 0.000] | 0.063 | 0.71, 0.79 | -0.67 | 0.70 |
| qwenon (Qwen) | opus, qwen | cross family | B | 84 | 41 | 0.05 | 2 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.060] | 0.062 | 0.71, 0.79 | -0.67 | 0.70 |
| qwenon (Qwen) | gpt62sol, gpt6luna | both OpenAI | A | 85 | 38 | 0.05 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.035, 0.035] | 0.064 | 0.67, 0.71 | -0.66 | 0.65 |
| qwenon (Qwen) | gpt62sol, gpt6luna | both OpenAI | B | 85 | 41 | 0.05 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.035, 0.035] | 0.061 | 0.67, 0.71 | -0.66 | 0.65 |
| qwenon (Qwen) | gpt62sol, dsflash | cross family | A | 85 | 38 | 0.05 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.035, 0.035] | 0.064 | 0.67, 0.72 | -0.52 | 0.52 |
| qwenon (Qwen) | gpt62sol, dsflash | cross family | B | 85 | 41 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.061 | 0.67, 0.72 | -0.52 | 0.52 |
| qwenon (Qwen) | gpt62sol, dspro | cross family | A | 85 | 38 | 0.03 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.035] | 0.064 | 0.67, 0.75 | -0.58 | 0.58 |
| qwenon (Qwen) | gpt62sol, dspro | cross family | B | 85 | 41 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.061 | 0.67, 0.75 | -0.58 | 0.58 |
| qwenon (Qwen) | gpt62sol, qwen | cross family | A | 85 | 38 | 0.00 | 0 | n/a | 0.000 [0.000, 0.000] | 0.064 | 0.67, 0.79 | -0.71 | 0.71 |
| qwenon (Qwen) | gpt62sol, qwen | cross family | B | 85 | 41 | 0.02 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.035] | 0.061 | 0.67, 0.79 | -0.71 | 0.71 |
| qwenon (Qwen) | gpt6luna, dsflash | cross family | A | 85 | 38 | 0.08 | 3 | 1.00 [1.00, 1.00] | 0.035 [0.000, 0.082] | 0.064 | 0.71, 0.72 | -0.46 | 0.44 |
| qwenon (Qwen) | gpt6luna, dsflash | cross family | B | 85 | 41 | 0.07 | 3 | 0.33 [0.00, 1.00] | -0.012 [-0.059, 0.024] | 0.061 | 0.71, 0.72 | -0.46 | 0.44 |
| qwenon (Qwen) | gpt6luna, dspro | cross family | A | 85 | 38 | 0.13 | 5 | 0.80 [0.33, 1.00] | 0.035 [-0.012, 0.094] | 0.064 | 0.71, 0.75 | -0.53 | 0.50 |
| qwenon (Qwen) | gpt6luna, dspro | cross family | B | 85 | 41 | 0.05 | 2 | 0.50 [0.00, 1.00] | 0.000 [-0.035, 0.035] | 0.061 | 0.71, 0.75 | -0.53 | 0.50 |
| qwenon (Qwen) | gpt6luna, qwen | cross family | A | 85 | 38 | 0.05 | 2 | 1.00 [1.00, 1.00] | 0.024 [0.000, 0.059] | 0.064 | 0.71, 0.79 | -0.65 | 0.63 |
| qwenon (Qwen) | gpt6luna, qwen | cross family | B | 85 | 41 | 0.07 | 3 | 1.00 [1.00, 1.00] | 0.035 [0.000, 0.082] | 0.061 | 0.71, 0.79 | -0.65 | 0.63 |
| qwenon (Qwen) | dsflash, dspro | both DeepSeek | A | 85 | 38 | 0.21 | 8 | 0.50 [0.14, 0.88] | 0.000 [-0.071, 0.059] | 0.064 | 0.72, 0.75 | -0.38 | 0.37 |
| qwenon (Qwen) | dsflash, dspro | both DeepSeek | B | 85 | 41 | 0.17 | 7 | 0.57 [0.20, 1.00] | 0.012 [-0.047, 0.071] | 0.061 | 0.72, 0.75 | -0.38 | 0.37 |
| qwenon (Qwen) | dsflash, qwen | cross family | A | 85 | 38 | 0.08 | 3 | 0.33 [0.00, 1.00] | -0.012 [-0.047, 0.024] | 0.064 | 0.72, 0.79 | -0.50 | 0.50 |
| qwenon (Qwen) | dsflash, qwen | cross family | B | 85 | 41 | 0.02 | 1 | 1.00 [1.00, 1.00] | 0.012 [0.000, 0.035] | 0.061 | 0.72, 0.79 | -0.50 | 0.50 |
| qwenon (Qwen) | dspro, qwen | cross family | A | 85 | 38 | 0.08 | 3 | 0.67 [0.00, 1.00] | 0.012 [-0.024, 0.059] | 0.064 | 0.75, 0.79 | -0.57 | 0.56 |
| qwenon (Qwen) | dspro, qwen | cross family | B | 85 | 41 | 0.07 | 3 | 1.00 [1.00, 1.00] | 0.035 [0.000, 0.082] | 0.061 | 0.75, 0.79 | -0.57 | 0.56 |

## Reading and limits

- **The identity holds.** On every row of both parts the realised accuracy difference equals P(B and O) x [P(T better | B, O) - P(T worse | B, O)] to 1e-12 (asserted in code), and on simulated data with co-judges independent or correlated with the focal credence at rho 0, 0.3, 0.6, 0.9 (tests/test_theory.py).
- **n is far too small on the screening data to say whether strategic voting helps.** The 50 items screened by all five models are the first 50 of the seeded order. The models are almost perfect on them (co-judge accuracy 0.96 to 1.00, mean 0.99; the focal accuracy is 0.96 to 1.00), so the band tau < q <= 0.5 holds only about 6 items per row (median 5, max 15) and a co-judge pair both voting T on a band item (O) happens for a median of 0 and at most 2 items per row. No row has 5 band items with O. The apparent posterior of 1.00 in the 12 rows that have any is based on 1 or 2 items (and mostly the same 2 Haiku items repeated across co-judge pairs, so the rows are not independent); its bootstrap interval is degenerate (all resamples contain the same items) and carries no information. Delta realised is a few thousandths (0.003 to 0.010 mean by family), the same sign as the prediction from a = 0.8 (0.008 to 0.016), but 1 or 2 items cannot confirm or reject it. Co-judges are far more accurate than a = 0.8, which is why predicted Delta would be larger than realised if the posterior were calibrated to 0.8: here the observed accuracy is the issue, not the formula. The conclusion is only: no evidence either way, and the full 250 Haiku pairs cannot help because the other four models have only 50 screened pairs.
- **Dev data (DEV ONLY).** 71 to 130 items per row (the F0 samples differ between models: only 71 items have all five, so each row uses the items its three models share). The band has a median of 21 items (max 52), P(O | band) averages 0.09, and a band item with O is rare: median 1, maximum 5 per row; only 1 row of 60 reaches 5 and none reaches 10. Pooled over rows, the band items with O are T-better 0.44 of the time for both-Claude co-judges (25 item-row counts, many repeated) and 0.82 and 0.83 for both-Gemini and cross-family co-judges (11 and 30 counts). Rows with 1 or 2 band items with O have a point posterior of 0 or 1 and a degenerate bootstrap interval (24 of the 60 rows have an interval that excludes 0.5, every one of them based on 1 or 2 items and split almost evenly between 0 and 1); rows with 3 to 5 items have intervals running from 0 to 1. None of this is evidence. Delta realised is small, about +0.004 on average (both-Claude -0.002, both-Gemini +0.015, cross +0.006); the stated-a prediction is larger (+0.018 to +0.029) because it assumes independent co-judges of accuracy 0.8.
- **Correlated errors.** In the dev data the co-judges are 0.92 accurate on average and their errors are strongly related to the focal model: the mean correlation between a co-judge's error and the focal's own error is +0.68, and with the focal's credence in the gold response -0.68. In the screening data (accuracy 0.99) the correlations are -0.26 and -0.03 but rest on 0 to 3 errors per co-judge and are unreliable. Such correlated errors are what makes P(T better | B, O) differ from the independence value: a co-judge that agrees with the focal on an item in the band is more likely to be wrong together with it. This is consistent with the lower posterior for both-Claude co-judges in the dev data (0.44) than for Gemini or cross-family pairs, but that comparison rests on 25 and 41 counts of repeated items and is only suggestive.
- **Same family versus cross family.** The same-family label is on every row (both Claude, both Gemini, cross). With these counts no family difference can be established; the dev both-Claude posterior (0.44) against cross family (0.83) is the only visible contrast and has overlapping intervals.
- **What would settle it.** The test needs several dozen band items with O per model triple, so roughly 20 times the current screening overlap; an ordering of items in which the models are less accurate (the first 50 pairs are easy) or a new pool where the models disagree more. The dev data are not usable as evidence because they were used for tuning.

## Part C reading (MultiPref MP_A, four models, paper evidence)

- **Data.** Haiku, Sonnet, Opus and Flash all screened MP_A; Opus stopped at 150 pairs (account credit), Sonnet at 185, Haiku and Flash at 200. Each row uses the pairs its three models share (126 to 157 items after dropping exact vote splits; gold = human majority), so the four model overlap is 126 items (the first 150 pairs). Four models give 3 co-judge pairs per focal model, 24 rows (4 focal x 3 co-judge pairs x 2 orientations); rows sharing items are not independent. Carbon was not screened, so no both-Gemini pair exists.
- **Family labels.** Same family = both co-judges Claude (12 rows: 6 with Flash as focal, 6 with a Claude focal). Cross family = one Claude and Flash (12 rows).
- **Supply.** Band items per row: mean 58 (same family) and 67 (cross family). Band items with O: 2 to 10 per row, 59 in total over the 12 same family rows and 69 over the 12 cross family rows (the same items repeat across rows).
- **Pooled posterior P(T better | B, O).** Same family 0.59 (59 counts), cross family 0.51 (69 counts). Both are close to 0.5 and neither is separated from it (every row interval except a few degenerate ones is wide, typically 0 to 1; the narrower ones: haiku focal with Flash and Sonnet at T = A, 0.80 [0.50, 1.00]; Sonnet focal with Flash and Opus at T = A, 0.00 [0.00, 0.00] from 5 items, degenerate).
- **Delta realised.** Mean +0.007 (same family) and +0.000 (cross family); individual rows range from -0.045 to +0.039. The stated-a prediction is +0.065 (same family) and +0.077 (cross family). Observed co-judge accuracy is 0.75 (same family) and 0.73 (cross family), not 0.80, and the correlation between a co-judge's error and the focal model's error is +0.61 in both groups.
- **Same versus cross family.** The difference between 0.59 and 0.51, and between +0.007 and +0.000, is small relative to the row intervals; with a few band items with O per row no family effect can be claimed.
- **Orientation.** The posterior is higher when T is shown as B (T = B rows: 0.33 to 0.86) than as A (0.00 to 0.80) in 10 of 12 focal/co-judge combinations; this has no explanation and is a pattern across few items.
- **Verdict.** With four models the picture of the three model analysis is unchanged: the independence formula predicts a gain of about +0.07 and the data show about +0.004, the pooled posterior is near 0.55 against a break-even of 0.5, and the number of band items with O (2 to 10 per row) is too small to separate the two. It does not show that strategic switching helps.

## Part D reading (MP_A, ten model configurations, paper evidence)

- **Data.** Every configuration screened on MP_A: Haiku, Sonnet, Opus (127 non-split pairs), Flash, GPT-6.2 Sol, GPT-6 Luna, DeepSeek V4 Flash, DeepSeek V4 Pro, Qwen3.8 27B off and Qwen3.8 27B on (85 pairs). 720 rows (focal x co-judge pair x orientation); each row uses the pairs its three models share (83 to 174 items); gold is the human majority. Carbon was not screened on MP_A. Rows share items, so they are not independent.
- **Family labels.** A row is "same family" if both co-judges are in one family (Claude, OpenAI, DeepSeek or Qwen), else "cross family". Two limits: the Qwen "same family" rows pair Qwen off with Qwen on, which is one model under two settings, not two independent co-judges; and only six rows have co-judges in the focal's own family (a Claude focal with two other Claude models).
- **Supply.** Band items with O per row: median 6, maximum 22; 507 of 720 rows have at least 5 and 176 at least 10 (against 2 to 10 in part C).
- **Pooled posterior P(T better | band, O).** Cross family 0.57 (4,206 repeated counts), same family 0.56 (843), both Claude 0.63 (346), both DeepSeek 0.60 (209), both Qwen 0.59 (93, not independent models), both OpenAI 0.39 (195). All the pooled values except both OpenAI lie above 0.5 (part C: 0.51 and 0.59); none can be read as a family effect because rows share items and the counts are repeated.
- **Delta.** Realised mean change is +0.007 (cross family) and +0.009 (same family, any), against +0.06 predicted from the stated a = 0.8. The realised value is positive and small in every group except both OpenAI (-0.016); the prediction is four to nine times larger. Observed co-judge accuracy is below 0.8, and co-judge errors are positively correlated with the focal's error, as in parts B and C.
- **Verdict.** With ten configurations the picture of parts A to C holds: the stated-a formula overpredicts the gain, the pooled posterior is moderately above 0.5 (0.56 to 0.63 for most groups), and the realised gain is a small positive number. The data are consistent with a small gain from strategic switching for a model with a posterior of about 0.55 to 0.6, as the identity says they should be; they do not support the +0.06 of the independence formula. The both OpenAI posterior of 0.39 rests on 195 repeated counts from two models and two orientations and is not distinguished from 0.5 here.
