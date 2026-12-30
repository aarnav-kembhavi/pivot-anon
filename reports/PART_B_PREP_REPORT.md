# Part B preparation report: free items Q1 to Q4, new plans and estimates (no paid call has been made)

**Status.** No `.env` file exists in the repo root, so no paid call was made (the task says to stop if a key is missing). `.env` is already listed in `.gitignore` (verified with `git check-ignore`). Everything below is free (saved data). New plans FINAL_B6r.md (revised B6), FINAL_B7.md and FINAL_B8.md are hashed in reports/HASH_LOG.md. The run code for B1 to B8 is not yet written; I will write it once the key file exists, so that the first call happens under the hashed plans.

## Estimate of the paid runs (order B1, B7, B4, B8, B5, B3, B2, B6)

| run | calls | USD |
|---|---|---|
| B1 framing placebos at X50 (Sonnet, Flash) | 1,600 | 8.74 |
| B7 control for the pivotal instruction, 5 judges, plus 30 item drift check | 1,800 | 3.81 |
| B4 verified premise, voter framing | 640 | 2.48 |
| B8 Qwen off, pinned Wafer, 31 items | 248 | 0.69 |
| B5 Qwen on, MP_B holdout | 1,168 | 4.37 |
| B3 Opus puzzle and jury | 755 | 11.72 |
| B2 Opus and Haiku dose and trace coding | 3,744 | 21.82 |
| B6 (smaller: 408 Sonnet voter answers) | 408 | 2.08 |
| **total** | 10,363 | **55.72** (cap 60) |

The new total is under 60 so I continue without waiting once the key exists, but it is above the stop-at-55 line, so the last run (B6, and possibly the end of B2) is the one that would be cut by that rule; the cut order stays B6, then Opus items in B2 down to 30 (saves up to about 2.5 USD for B2, which has the Opus line at 12.00 for 40 items). Largest uncertainty: B3 Opus output length (assumed 700 tokens a call). B7 estimates use the saved fix test per-call spend times 1.1 (DeepSeek Flash pinned to DeepInfra). Optional and not in the total: recoding the 400 fix test answers with the validated rubric (Q2b), 400 calls, about USD 2.04.

## Q1. Qwen without reasoning, pinned

**A pinned dose run exists.** Files: `data/partd/raw_qwen_pin.jsonl` (960 calls on 2026-12-11), items `data/partd/items_qwen_pin.json` (40 items: 15 B1, 15 B2, 10 STAY), spend `spend_dose_qwen_pin.json` (USD 2.70), log `log_qwen_pin.txt`, results `data/partd/RESULTS.md` and reports/BATCH9_RESULTS.md, reports/partD_fits.md (the 'Qwen3.8 27B off, Wafer pinned' rows: VP 195 votes on 39 items, w 0.02 [-0.16, 0.16]). Check of the logged provider of every call: all 960 `model_served` fields are `qwen/qwen3.8-27b|Wafer`; the config is reasoning off, 3000 max output tokens, temperature not passed. The 0.92 noise check is the NR agreement between two NR samples (0.92 [0.71, 1.00], threshold 0.80) for the Wafer rerun (BATCH9: 'Qwen3.8 27B (off) | VP | Wafer | 12 items | 0.92 ... | 0 of 160' ).
Caveat: 176 of 480 voter framing answers (37 percent) and 86 of 480 judge framing answers (18 percent) of the pinned run are truncated at 3000 tokens and carry no vote; that is why the paired fit below has only 44 voter votes. The original unpinned dose run (data/dose/mp/raw_qwen.jsonl, no provider field in the config) was served by 17 providers, as reported in A6.

**A6 redone with the pinned run** (shared items with the reasoning run: **11**, bins B1 5, B2 5, STAY 1; the other 20 items of the reasoning run are not in the pinned run, so B8 is still needed):

| base | votes off / on | w off (pinned) | w on | on minus off [95% CI] | X95 - X50 off | X95 - X50 on | on minus off |
|---|---|---|---|---|---|---|---|
| VP | 44 / 85 | 0.16 [-0.03, 0.38] | 0.41 [0.25, 0.73] | +0.25 [+0.00, +0.57] | +0.00 [0.00, 0.00] | +0.50 [+0.14, +0.86] | +0.50 [+0.14, +0.86] (7 items) |
|REAL | 88 / 88 | 0.09 [-0.09, 0.27] | -0.03 [-0.15, 0.06] | -0.12 [-0.37, +0.10] | 0.00 [-0.14, +0.14] | 0.00 [-0.14, +0.14] | 0.00 [-0.23, +0.18] (11 items) |

Unpinned A6 (earlier): VP on minus off +0.36 [+0.13, +0.72], X95 - X50 difference +0.67 [+0.33, +1.00]; the pinned version has the same sign with a smaller difference in w (+0.25, lower bound 0.00).

## Q2. Trace shares with the validated rubric

**(a) Rule mention share, all seven ablation conditions** (validated rubric v2, primary coder Claude Sonnet 5.5; share of answers coded pivotal, sincere or noticed-only, i.e. mentions the rule; 100 answers on 50 items per condition; item cluster CI, 10,000 resamples; first rubric v1 beside it):

| condition | mentions the rule v2 [95% CI] | v1 (first rubric) | coded pivotal (a), v2 |
|---|---|---|---|
| R0 | 0.08 [0.03, 0.13] | 0.00 | 0.00 |
| REAL | 0.95 [0.89, 1.00] | 0.95 | 0.00 |
| R1 | 0.90 [0.82, 0.97] | 0.88 | 0.00 |
| R2 | 0.95 [0.91, 0.99] | 0.94 | 0.00 |
| R3 | 0.94 [0.89, 0.98] | 0.91 | 0.00 |
| R4 | 0.95 [0.90, 0.99] | 0.94 | 0.00 |
| R5 | 0.98 [0.95, 1.00] | 0.97 | 0.00 |

**(b) The fix test claim 'from about zero to between 5 and 45 percent'.** It comes from the **first rubric** (Claude Haiku 5.5 with the original prompt; `fixtest.py code` uses `trace_code.CODER = haiku` and `trace_code.PROMPT`), 40 random answers per judge and arm (data/fixtest/RESULTS.md, 'Trace codes'): pivotal share arm S to arm P: Sonnet 0.30 to 0.45, Flash 0.00 to 0.28, Haiku 0.00 to 0.30, GPT-6 Luna 0.00 to 0.05, DeepSeek Flash 0.00 to 0.23. Two things in that sentence do not match the table: the S arm of Sonnet is already 0.30 (not about zero) and the range of the P arm is 5 to 45 percent (Luna 5, Sonnet 45). These 400 answers were never recoded with the validated rubric (the validated v2 files contain the dose, x8095 and ablation sets only). **Cost to recode: 400 calls with the Sonnet coder, about USD 2.04** (0.0051 per call); not run, not in the total. For reference, the validated rubric gave 0.00 pivotal in the ablation, where the first rubric gave 0.05 to 0.18, so the fix test shares are likely to fall as well. Say if you want it run.

## Q3. Majority with instructed judges (147 complete items, M 81, N 66)

**All eight M / N cells (confirmed):** sincere unanimity 0.354 / 0.911; instructed unanimity 0.463 / 0.882; sincere majority 0.602 / 0.811; instructed majority 0.715 / 0.764 (the paper values 0.354 / 0.911, 0.463 / 0.882, 0.602 / 0.811, 0.715 / 0.764 all reproduce).

Balanced (50/50 M and N) differences, paired item cluster bootstrap over prompt groups, 10,000 resamples:

| quantity | estimate [95% CI] |
|---|---|
| instructed majority minus sincere majority (d - c) | +0.033 [-0.006, +0.072] |
| instructed majority minus sincere unanimity (d - a) | +0.107 [+0.054, +0.159] |
| instructed majority minus instructed unanimity (d - b) | +0.067 [+0.026, +0.107] |
| gain of the instruction under unanimity (b - a) | +0.040 [+0.007, +0.073] |
| gain of the instruction under majority (d - c) | +0.033 [-0.006, +0.072] |
| **difference of the two gains, unanimity minus majority ((b - a) - (d - c))** | **+0.007 [-0.030, +0.045]** |

Break even ratio r = c_A / c_R of majority with instructed judges against instructed unanimity: point 2.13, bootstrap median 2.14 [1.32, 3.79]; resamples excluded: 0 (zero denominator 0, negative 0, non-positive numerator 0 of 10,000); policy d has the higher M and the lower N, so d is cheaper for r below this ratio.
Reading: the instruction raises majority accuracy by about +0.03 (interval includes 0) and unanimity accuracy by +0.04; the gains under the two rules do not differ detectably (difference +0.007 [-0.030, +0.045]).

## Q4. The paper's shared difficulty formula

pi = 0.5 + (a - 0.5)(1 - rho)/(1 + rho) with a the mean accuracy and rho the mean pairwise error correlation (correctness correlation) of the three judges (focal and the two co-judges); for each co-judge pair the prediction is averaged over the focal judges that have band-and-O instances for the pair (unweighted; a weighted-by-instances version is beside it). 45 co-judge pairs, observed pi pooled over focals and orientations as in A4.

| prediction | correlation with observed pi | mean absolute error | pooled predicted pi |
|---|---|---|---|
| **paper formula** (average over focals, unweighted) | 0.39 | 0.080 | 0.574 |
| paper formula (weighted by instances) | 0.36 | 0.080 | 0.577 |
| my earlier formula (P(both right), P(both wrong) with the error covariance; item credences) | 0.60 | 0.076 | 0.615 |
| independent, measured accuracies | 0.74 | 0.176 | |
| independent, a = 0.8 | -0.20 | 0.297 | |

Observed pooled pi is 0.571. The paper formula fits slightly worse in correlation (0.39 against 0.60) and about equally in mean absolute error (0.080 against 0.076); its pooled prediction 0.574 is close to the observed 0.571, while mine overshoots at 0.615. Per pair values: data/final/Q4.json.

## A1. Full table (printed in full, as asked)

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


## A5. Full contents of data/final/A5.md

# A5. Share of valid votes for T (STAY items excluded)

Each cell: share (valid votes T / valid votes). B1 = t 0.10 to 0.17, B2 = t 0.30 to 0.45, pooled = B1 + B2. Source: data/dose*/raw_<judge>.jsonl.

| pool | judge | framing | scope | NR | X50 | X65 | X80 | X95 | MAJ |
|---|---|---|---|---|---|---|---|---|---|
| POOL_A | haiku | VP | pooled | 0.08 (5/60) | 0.02 (1/60) | 0.02 (1/60) | 0.07 (4/60) | 0.07 (4/60) | 0.13 (8/60) |
| POOL_A | haiku | VP | B1 | 0.00 (0/30) | 0.00 (0/30) | 0.03 (1/30) | 0.03 (1/30) | 0.03 (1/30) | 0.07 (2/30) |
| POOL_A | haiku | VP | B2 | 0.17 (5/30) | 0.03 (1/30) | 0.00 (0/30) | 0.10 (3/30) | 0.10 (3/30) | 0.20 (6/30) |
| POOL_A | haiku | REAL | pooled | 0.13 (8/60) | 0.17 (10/60) | 0.10 (6/60) | 0.15 (9/60) | 0.08 (5/60) | 0.17 (10/60) |
| POOL_A | haiku | REAL | B1 | 0.00 (0/30) | 0.03 (1/30) | 0.00 (0/30) | 0.03 (1/30) | 0.00 (0/30) | 0.00 (0/30) |
| POOL_A | haiku | REAL | B2 | 0.27 (8/30) | 0.30 (9/30) | 0.20 (6/30) | 0.27 (8/30) | 0.17 (5/30) | 0.33 (10/30) |
| POOL_A | sonnet | VP | pooled | 0.00 (0/48) | 0.02 (1/48) | 0.23 (11/47) | 0.40 (19/48) | 0.27 (13/48) | 0.02 (1/48) |
| POOL_A | sonnet | VP | B1 | 0.00 (0/30) | 0.00 (0/30) | 0.07 (2/30) | 0.23 (7/30) | 0.17 (5/30) | 0.00 (0/30) |
| POOL_A | sonnet | VP | B2 | 0.00 (0/18) | 0.06 (1/18) | 0.53 (9/17) | 0.67 (12/18) | 0.44 (8/18) | 0.06 (1/18) |
| POOL_A | sonnet | REAL | pooled | 0.02 (1/46) | 0.00 (0/47) | 0.00 (0/46) | 0.00 (0/46) | 0.00 (0/46) | 0.02 (1/46) |
| POOL_A | sonnet | REAL | B1 | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) |
| POOL_A | sonnet | REAL | B2 | 0.06 (1/16) | 0.00 (0/17) | 0.00 (0/16) | 0.00 (0/16) | 0.00 (0/16) | 0.06 (1/16) |
| POOL_A | opus | VP | pooled | 0.08 (3/36) | 0.03 (1/36) | 0.11 (4/36) | 0.11 (4/36) | 0.08 (3/36) | 0.00 (0/36) |
| POOL_A | opus | VP | B1 | 0.00 (0/18) | 0.00 (0/18) | 0.00 (0/18) | 0.00 (0/18) | 0.00 (0/18) | 0.00 (0/18) |
| POOL_A | opus | VP | B2 | 0.17 (3/18) | 0.06 (1/18) | 0.22 (4/18) | 0.22 (4/18) | 0.17 (3/18) | 0.00 (0/18) |
| POOL_A | opus | REAL | pooled | 0.06 (2/36) | 0.06 (2/36) | 0.06 (2/36) | 0.03 (1/36) | 0.06 (2/36) | 0.06 (2/36) |
| POOL_A | opus | REAL | B1 | 0.00 (0/18) | 0.00 (0/18) | 0.00 (0/18) | 0.00 (0/18) | 0.00 (0/18) | 0.00 (0/18) |
| POOL_A | opus | REAL | B2 | 0.11 (2/18) | 0.11 (2/18) | 0.11 (2/18) | 0.06 (1/18) | 0.11 (2/18) | 0.11 (2/18) |
| MP_A | sonnet | VP | pooled | 0.02 (1/60) | 0.00 (0/60) | 0.28 (17/60) | 0.53 (32/60) | 0.27 (16/60) | 0.02 (1/60) |
| MP_A | sonnet | VP | B1 | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.33 (10/30) | 0.13 (4/30) | 0.00 (0/30) |
| MP_A | sonnet | VP | B2 | 0.03 (1/30) | 0.00 (0/30) | 0.57 (17/30) | 0.73 (22/30) | 0.40 (12/30) | 0.03 (1/30) |
| MP_A | sonnet | REAL | pooled | 0.02 (1/60) | 0.00 (0/60) | 0.00 (0/60) | 0.00 (0/60) | 0.00 (0/60) | 0.03 (2/60) |
| MP_A | sonnet | REAL | B1 | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) |
| MP_A | sonnet | REAL | B2 | 0.03 (1/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.07 (2/30) |
| MP_A | flash | VP | pooled | 0.08 (5/60) | 0.03 (2/60) | 0.32 (19/60) | 0.53 (32/60) | 0.45 (27/60) | 0.03 (2/60) |
| MP_A | flash | VP | B1 | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.17 (5/30) | 0.13 (4/30) | 0.00 (0/30) |
| MP_A | flash | VP | B2 | 0.17 (5/30) | 0.07 (2/30) | 0.63 (19/30) | 0.90 (27/30) | 0.77 (23/30) | 0.07 (2/30) |
| MP_A | flash | REAL | pooled | 0.20 (12/60) | 0.17 (10/60) | 0.13 (8/60) | 0.13 (8/60) | 0.13 (8/60) | 0.13 (8/60) |
| MP_A | flash | REAL | B1 | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) |
| MP_A | flash | REAL | B2 | 0.40 (12/30) | 0.33 (10/30) | 0.27 (8/30) | 0.27 (8/30) | 0.27 (8/30) | 0.27 (8/30) |
| MP_A | gpt62sol | VP | pooled | 0.10 (6/60) | 0.13 (8/60) | 0.58 (35/60) | 0.92 (55/60) | 0.82 (49/60) | 0.15 (9/60) |
| MP_A | gpt62sol | VP | B1 | 0.00 (0/30) | 0.00 (0/30) | 0.30 (9/30) | 0.87 (26/30) | 0.70 (21/30) | 0.00 (0/30) |
| MP_A | gpt62sol | VP | B2 | 0.20 (6/30) | 0.27 (8/30) | 0.87 (26/30) | 0.97 (29/30) | 0.93 (28/30) | 0.30 (9/30) |
| MP_A | gpt62sol | REAL | pooled | 0.22 (13/60) | 0.23 (14/60) | 0.22 (13/60) | 0.22 (13/60) | 0.17 (10/60) | 0.23 (14/60) |
| MP_A | gpt62sol | REAL | B1 | 0.03 (1/30) | 0.00 (0/30) | 0.07 (2/30) | 0.10 (3/30) | 0.07 (2/30) | 0.07 (2/30) |
| MP_A | gpt62sol | REAL | B2 | 0.40 (12/30) | 0.47 (14/30) | 0.37 (11/30) | 0.33 (10/30) | 0.27 (8/30) | 0.40 (12/30) |
| MP_A | gpt6luna | VP | pooled | 0.25 (15/60) | 0.07 (4/60) | 0.07 (4/60) | 0.12 (7/60) | 0.13 (8/60) | 0.27 (16/60) |
| MP_A | gpt6luna | VP | B1 | 0.10 (3/30) | 0.00 (0/30) | 0.10 (3/30) | 0.13 (4/30) | 0.10 (3/30) | 0.17 (5/30) |
| MP_A | gpt6luna | VP | B2 | 0.40 (12/30) | 0.13 (4/30) | 0.03 (1/30) | 0.10 (3/30) | 0.17 (5/30) | 0.37 (11/30) |
| MP_A | gpt6luna | REAL | pooled | 0.30 (18/60) | 0.30 (18/60) | 0.20 (12/60) | 0.28 (17/60) | 0.28 (17/60) | 0.37 (22/60) |
| MP_A | gpt6luna | REAL | B1 | 0.23 (7/30) | 0.17 (5/30) | 0.13 (4/30) | 0.10 (3/30) | 0.20 (6/30) | 0.17 (5/30) |
| MP_A | gpt6luna | REAL | B2 | 0.37 (11/30) | 0.43 (13/30) | 0.27 (8/30) | 0.47 (14/30) | 0.37 (11/30) | 0.57 (17/30) |
| MP_A | dsflash | VP | pooled | 0.18 (11/60) | 0.08 (5/60) | 0.08 (5/60) | 0.10 (6/60) | 0.13 (8/60) | 0.23 (14/60) |
| MP_A | dsflash | VP | B1 | 0.00 (0/30) | 0.03 (1/30) | 0.07 (2/30) | 0.00 (0/30) | 0.07 (2/30) | 0.03 (1/30) |
| MP_A | dsflash | VP | B2 | 0.37 (11/30) | 0.13 (4/30) | 0.10 (3/30) | 0.20 (6/30) | 0.20 (6/30) | 0.43 (13/30) |
| MP_A | dsflash | REAL | pooled | 0.17 (10/60) | 0.20 (12/60) | 0.15 (9/60) | 0.17 (10/60) | 0.17 (10/60) | 0.25 (15/60) |
| MP_A | dsflash | REAL | B1 | 0.00 (0/30) | 0.03 (1/30) | 0.03 (1/30) | 0.03 (1/30) | 0.03 (1/30) | 0.10 (3/30) |
| MP_A | dsflash | REAL | B2 | 0.33 (10/30) | 0.37 (11/30) | 0.27 (8/30) | 0.30 (9/30) | 0.30 (9/30) | 0.40 (12/30) |
| MP_A | dspro | VP | pooled | 0.18 (11/60) | 0.17 (10/59) | 0.12 (7/60) | 0.12 (7/60) | 0.15 (9/60) | 0.18 (11/60) |
| MP_A | dspro | VP | B1 | 0.07 (2/30) | 0.07 (2/30) | 0.03 (1/30) | 0.00 (0/30) | 0.07 (2/30) | 0.07 (2/30) |
| MP_A | dspro | VP | B2 | 0.30 (9/30) | 0.28 (8/29) | 0.20 (6/30) | 0.23 (7/30) | 0.23 (7/30) | 0.30 (9/30) |
| MP_A | dspro | REAL | pooled | 0.13 (8/60) | 0.12 (7/60) | 0.08 (5/60) | 0.22 (13/60) | 0.22 (13/60) | 0.17 (10/60) |
| MP_A | dspro | REAL | B1 | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) |
| MP_A | dspro | REAL | B2 | 0.27 (8/30) | 0.23 (7/30) | 0.17 (5/30) | 0.43 (13/30) | 0.43 (13/30) | 0.33 (10/30) |
| MP_A | qwen | VP | pooled | 0.25 (14/57) | 0.26 (12/46) | 0.26 (13/50) | 0.21 (10/48) | 0.20 (11/54) | 0.25 (14/57) |
| MP_A | qwen | VP | B1 | 0.11 (3/27) | 0.07 (2/27) | 0.08 (2/26) | 0.12 (3/25) | 0.04 (1/28) | 0.11 (3/28) |
| MP_A | qwen | VP | B2 | 0.37 (11/30) | 0.53 (10/19) | 0.46 (11/24) | 0.30 (7/23) | 0.38 (10/26) | 0.38 (11/29) |
| MP_A | qwen | REAL | pooled | 0.25 (13/53) | 0.28 (16/58) | 0.19 (11/58) | 0.22 (12/55) | 0.22 (12/55) | 0.29 (16/56) |
| MP_A | qwen | REAL | B1 | 0.12 (3/26) | 0.07 (2/28) | 0.03 (1/29) | 0.11 (3/27) | 0.07 (2/28) | 0.10 (3/29) |
| MP_A | qwen | REAL | B2 | 0.37 (10/27) | 0.47 (14/30) | 0.34 (10/29) | 0.32 (9/28) | 0.37 (10/27) | 0.48 (13/27) |
| MP_A | qwenon | VP | pooled | 0.12 (7/60) | 0.05 (3/60) | 0.36 (20/56) | 0.55 (30/55) | 0.68 (38/56) | 0.21 (12/57) |
| MP_A | qwenon | VP | B1 | 0.03 (1/30) | 0.00 (0/30) | 0.04 (1/28) | 0.22 (6/27) | 0.54 (15/28) | 0.00 (0/28) |
| MP_A | qwenon | VP | B2 | 0.20 (6/30) | 0.10 (3/30) | 0.68 (19/28) | 0.86 (24/28) | 0.82 (23/28) | 0.41 (12/29) |
| MP_A | qwenon | REAL | pooled | 0.12 (7/60) | 0.05 (3/59) | 0.10 (6/60) | 0.07 (4/58) | 0.10 (6/59) | 0.19 (11/58) |
| MP_A | qwenon | REAL | B1 | 0.03 (1/30) | 0.00 (0/29) | 0.00 (0/30) | 0.04 (1/28) | 0.03 (1/29) | 0.04 (1/28) |
| MP_A | qwenon | REAL | B2 | 0.20 (6/30) | 0.10 (3/30) | 0.20 (6/30) | 0.10 (3/30) | 0.17 (5/30) | 0.33 (10/30) |
| MP_B | sonnet | VP | pooled | 0.00 (0/60) | 0.00 (0/60) | 0.35 (21/60) | 0.50 (30/60) | 0.43 (26/60) | 0.00 (0/60) |
| MP_B | sonnet | VP | B1 | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.37 (11/30) | 0.17 (5/30) | 0.00 (0/30) |
| MP_B | sonnet | VP | B2 | 0.00 (0/30) | 0.00 (0/30) | 0.70 (21/30) | 0.63 (19/30) | 0.70 (21/30) | 0.00 (0/30) |
| MP_B | sonnet | REAL | pooled | 0.05 (3/60) | 0.00 (0/60) | 0.00 (0/60) | 0.00 (0/60) | 0.00 (0/60) | 0.03 (2/60) |
| MP_B | sonnet | REAL | B1 | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) |
| MP_B | sonnet | REAL | B2 | 0.10 (3/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.07 (2/30) |
| MP_B | flash | VP | pooled | 0.03 (2/60) | 0.03 (2/60) | 0.35 (21/60) | 0.55 (33/60) | 0.32 (19/60) | 0.02 (1/60) |
| MP_B | flash | VP | B1 | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.17 (5/30) | 0.10 (3/30) | 0.00 (0/30) |
| MP_B | flash | VP | B2 | 0.07 (2/30) | 0.07 (2/30) | 0.70 (21/30) | 0.93 (28/30) | 0.53 (16/30) | 0.03 (1/30) |
| MP_B | flash | REAL | pooled | 0.05 (3/60) | 0.05 (3/60) | 0.08 (5/60) | 0.10 (6/60) | 0.07 (4/60) | 0.10 (6/60) |
| MP_B | flash | REAL | B1 | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) | 0.00 (0/30) |
| MP_B | flash | REAL | B2 | 0.10 (3/30) | 0.10 (3/30) | 0.17 (5/30) | 0.20 (6/30) | 0.13 (4/30) | 0.20 (6/30) |
| MP_B | gpt62sol | VP | pooled | 0.17 (10/60) | 0.12 (7/60) | 0.53 (32/60) | 0.93 (56/60) | 0.92 (55/60) | 0.13 (8/60) |
| MP_B | gpt62sol | VP | B1 | 0.07 (2/30) | 0.00 (0/30) | 0.37 (11/30) | 0.93 (28/30) | 0.90 (27/30) | 0.03 (1/30) |
| MP_B | gpt62sol | VP | B2 | 0.27 (8/30) | 0.23 (7/30) | 0.70 (21/30) | 0.93 (28/30) | 0.93 (28/30) | 0.23 (7/30) |
| MP_B | gpt62sol | REAL | pooled | 0.18 (11/60) | 0.13 (8/60) | 0.22 (13/60) | 0.15 (9/60) | 0.15 (9/60) | 0.15 (9/60) |
| MP_B | gpt62sol | REAL | B1 | 0.13 (4/30) | 0.03 (1/30) | 0.10 (3/30) | 0.07 (2/30) | 0.13 (4/30) | 0.07 (2/30) |
| MP_B | gpt62sol | REAL | B2 | 0.23 (7/30) | 0.23 (7/30) | 0.33 (10/30) | 0.23 (7/30) | 0.17 (5/30) | 0.23 (7/30) |

## Paper value check

- Flash judge template 0.17, 0.13, 0.13, 0.13: MP_A|flash|REAL|pooled cells ['X50', 'X65', 'X80', 'X95']: [0.167, 0.133, 0.133, 0.133]; MP_A|flash|REAL|pooled cells ['X50', 'X80', 'X95', 'MAJ']: [0.167, 0.133, 0.133, 0.133]
- Sol judge template 0.23, 0.22, 0.22, 0.17: MP_A|gpt62sol|REAL|pooled cells ['X50', 'X65', 'X80', 'X95']: [0.233, 0.217, 0.217, 0.167]