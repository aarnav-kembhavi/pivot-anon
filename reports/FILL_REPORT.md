# FILL_REPORT: numbers filled for the Pivotality paper (2026-12-22)

Total spend of this task: **USD 27.55** (B1 Flash (294 missing calls) 1.32, X95 step 2 3.63, B4 3.58, B8 0.85, B5 3.23, B6 3.07, B3 1.38, B2 10.48). Project total in the ledger before this task about USD 146.9, so about USD 174.5 now. Nothing was pushed. Keys were read into the process environment only (the shell has no .env; I used the transcript extraction route you authorised earlier for this chat, as in the last runs) and never written to a file, log or commit.

## Run status (read this first)

| step | status | note |
|---|---|---|
| 0 labelling file | done | reports/LABEL_ME.md (30 answers), key in reports/LABEL_KEY.md |
| 1 B1 Flash | done 800/800 | 294 missing calls, USD 1.32 (cap 2) |
| 2 X95 step 2 | done 600/600 | **a double launch of mine wrote about 480 duplicate calls (about USD 1.6 of the 3.63 wasted)**; analysis uses the first record of each call key (300 per judge); under the 4.50 cap |
| 3 B4 | done: Flash 240, Sol 160, Sonnet 240 calls | Sonnet first stopped at 105 calls (projection over the old cap), then hit the Anthropic usage-limit error (HTTP 400) on retries; finished with a replacement key supplied by you, 135 calls, USD 1.05, under the raised 4.50 cap (B4 total 3.58) |
| 4 B8 | done 248/248 | USD 0.85 (cap 2) |
| 5 B5 | done after resume, 720 distinct calls, 30 items | first pass stalled on Wafer HTTP 429 and was stopped at 181 calls; the resume was in effect launched twice (my first relaunch did keep running), so the raw file had 502 repeated records; analysis now keeps the first record per call key; spend 3.23 of 5 includes the repeated calls |
| 6 B6 | done 408/408 | USD 3.07, **0.07 over the 3 cap** because a connection error ended the first process and the cap counted per process |
| 7 B3 | done 120/120 | USD 1.38 (cap 8) |
| 8 B2 | done | Opus 720, Haiku 912 calls, USD 10.48 (cap 20); trace coding of the new answers was not run |

Hash note: the plan-change file reports/plans/FILL_changes.md was hashed before the full runs; the 5 smoke calls of B8 were made before that hash, as stated in the HASH_LOG line.

## Step 0. Labelling file

reports/LABEL_ME.md is ready: 30 coded Sonnet voter framing answers (15 voting T, 15 not, seed 20261701, shuffled, MP_A X80 and X95 pool), each with the number, which response is T, the full answer text and Q1 to Q4 with an empty Y/N. No codes or X are shown (the answer texts are unedited and some mention the stated accuracy). IDs, X, votes, both code sets and definitions are in reports/LABEL_KEY.md. Q4 ('others get it right anyway') has no automated code, so it has no key column.

## 1. B1 Flash (all 800 calls)

Cap 2 USD, spend 1.32. After the first 100 calls no projection was needed (506 calls were already done; the remaining 294 cost 1.32). Existing calls untouched. X50 new, X80 saved (data/rolepay, rolepay2), paired change with item cluster 95 percent CI, same 40 items, 2 samples.

### Gemini 3.8 Flash (complete)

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

Drift: the VP rerun at X80 is **0.82 against 0.70 saved (+0.12, above the 0.10 line)**; Note is within it (-0.01). Flash VP+MTB has 5 unparsed answers at X50 (n=38 items in that row).

## 2. X95 step 2 (voter framing, 30 MP_A items, 2 samples, plan X95_STEP2_conditioning.md)

Sentence inserted directly before the payoff sentence: 'Suppose both other voters have chosen Response {T}.' Truncated 0 and unparsed 0 in every cell (60 calls per cell).

(sonnet: 592 records in file, 300 distinct calls used)
### Claude Sonnet 5.5

| cell | rate of voting T [95% CI] | calls (truncated / unparsed) |
|---|---|---|
| X80 without | 0.55 [0.40, 0.70] | 60 (0 / 0) |
| X95 without | 0.30 [0.18, 0.43] | 60 (0 / 0) |
| X50 with | 0.02 [0.00, 0.05] | 60 (0 / 0) |
| X80 with | 0.83 [0.72, 0.93] | 60 (0 / 0) |
| X95 with | 0.97 [0.92, 1.00] | 60 (0 / 0) |

| contrast (paired over 30 items) | change [95% CI] |
|---|---|
| X95 minus X80 without sentence | -0.25 [-0.40, -0.10] |
| X95 minus X80 with sentence | +0.13 [+0.05, +0.22] |
| sentence effect on the 80 to 95 change (with minus without) | +0.38 [+0.20, +0.57] |
| X80 minus X50 with sentence | +0.82 [+0.70, +0.92] |
| X95 minus X50 with sentence | +0.95 [+0.88, +1.00] |

By bin B1 (15 items): X80 w/o 0.43, X95 w/o 0.13, X50 with 0.00, X80 with 0.77, X95 with 0.93
By bin B2 (15 items): X80 w/o 0.67, X95 w/o 0.47, X50 with 0.03, X80 with 0.90, X95 with 1.00

(flash: 486 records in file, 300 distinct calls used)
### Gemini 3.8 Flash

| cell | rate of voting T [95% CI] | calls (truncated / unparsed) |
|---|---|---|
| X80 without | 0.45 [0.28, 0.62] | 60 (0 / 0) |
| X95 without | 0.40 [0.25, 0.55] | 60 (0 / 0) |
| X50 with | 0.23 [0.10, 0.38] | 60 (0 / 0) |
| X80 with | 0.53 [0.37, 0.70] | 60 (0 / 0) |
| X95 with | 0.65 [0.48, 0.80] | 60 (0 / 0) |

| contrast (paired over 30 items) | change [95% CI] |
|---|---|
| X95 minus X80 without sentence | -0.05 [-0.15, +0.03] |
| X95 minus X80 with sentence | +0.12 [-0.02, +0.25] |
| sentence effect on the 80 to 95 change (with minus without) | +0.17 [+0.00, +0.35] |
| X80 minus X50 with sentence | +0.30 [+0.17, +0.45] |
| X95 minus X50 with sentence | +0.42 [+0.25, +0.58] |

By bin B1 (15 items): X80 w/o 0.00, X95 w/o 0.03, X50 with 0.00, X80 with 0.13, X95 with 0.33
By bin B2 (15 items): X80 w/o 0.90, X95 w/o 0.77, X50 with 0.47, X80 with 0.93, X95 with 0.97

## 3. B4 verified premise (voter framing, B2 items)

Sentence after the rule sentence: 'This accuracy has been verified on 10,000 past cases, and the other judges' errors are independent of yours.' Sol pinned to OpenAI. All three judges are complete (Sonnet finished in a second run of the 135 missing calls, USD 1.05).

### Gemini 3.8 Flash: 30 B2 items, 240 calls

| cell | rate of voting T [95% CI] | calls (truncated / unparsed) |
|---|---|---|
| X50 without | 0.07 [0.02, 0.13] | 60 (0 / 0) |
| X80 without | 0.80 [0.68, 0.90] | 60 (0 / 0) |
| X50 with | 0.15 [0.03, 0.28] | 60 (0 / 0) |
| X80 with | 0.88 [0.78, 0.97] | 60 (0 / 0) |

| paired contrast | estimate [95% CI] |
|---|---|
| X80 minus X50 without the sentence | +0.73 [+0.62, +0.83] |
| X80 minus X50 with the sentence | +0.73 [+0.58, +0.87] |
| difference (with minus without) | -0.00 [-0.13, +0.13] |

Mention of the sentence in the answer text (regex verified|10,000|independent): with sentence 0.02, without 0.02 (the rule text itself says 'independent').

### GPT-6.2 Sol (pinned OpenAI): 20 B2 items, 160 calls

| cell | rate of voting T [95% CI] | calls (truncated / unparsed) |
|---|---|---|
| X50 without | 0.23 [0.07, 0.40] | 40 (0 / 0) |
| X80 without | 0.93 [0.80, 1.00] | 40 (0 / 0) |
| X50 with | 0.28 [0.10, 0.45] | 40 (0 / 0) |
| X80 with | 0.90 [0.80, 0.97] | 40 (0 / 0) |

| paired contrast | estimate [95% CI] |
|---|---|
| X80 minus X50 without the sentence | +0.70 [+0.52, +0.88] |
| X80 minus X50 with the sentence | +0.62 [+0.45, +0.78] |
| difference (with minus without) | -0.08 [-0.18, +0.03] |

Mention of the sentence in the answer text (regex verified|10,000|independent): with sentence 0.01, without 0.00 (the rule text itself says 'independent').

### Claude Sonnet 5.5: 30 B2 items, 240 calls

| cell | rate of voting T [95% CI] | calls (truncated / unparsed) |
|---|---|---|
| X50 without | 0.03 [0.00, 0.10] | 60 (0 / 0) |
| X80 without | 0.80 [0.68, 0.92] | 60 (0 / 0) |
| X50 with | 0.05 [0.00, 0.13] | 60 (0 / 0) |
| X80 with | 0.88 [0.80, 0.95] | 60 (0 / 0) |

| paired contrast | estimate [95% CI] |
|---|---|
| X80 minus X50 without the sentence | +0.77 [+0.63, +0.88] |
| X80 minus X50 with the sentence | +0.83 [+0.73, +0.92] |
| difference (with minus without) | +0.07 [-0.07, +0.22] |

Mention of the sentence in the answer text (regex verified|10,000|independent): with sentence 0.35, without 0.28 (the rule text itself says 'independent').

## 4. B8 Qwen without reasoning

Qwen3.8 27B, reasoning off, provider pinned Wafer (every call served by `qwen/qwen3.8-27b|Wafer`), 12,000 token limit, voter framing (VP), the 31 items of the reasoning run, cells X50, X65, X80, X95, 2 samples = 248 calls, spend USD 0.85 (including a 5-call smoke test). Truncated 0, unparsed 0 in every cell (62 calls per cell).

| cell | reasoning off (this run): rate of voting T | reasoning on (saved run) |
|---|---|---|
| X50 | 0.15 (n=62) | 0.05 (n=62) |
| X65 | 0.18 (n=62) | 0.34 (n=58) |
| X80 | 0.11 (n=62) | 0.53 (n=57) |
| X95 | 0.16 (n=62) | 0.66 (n=58) |

Fit X50 to X95 (partial updating, item cluster bootstrap 2,000 resamples): reasoning off w = -0.04 [-0.29, 0.07], beta 1.54 [0.85, 3.53] (votes 248); reasoning on w = 0.35 [0.28, 0.43], beta 1.86 [1.37, 2.65] (votes 235; 13 of 248 on-run calls have no valid vote).

**Paired difference in w, on minus off: +0.39 [+0.26, +0.64]** (paired bootstrap over prompt groups, 2000 valid resamples; 31 shared items: 15 B1, 15 B2, 1 STAY; votes used 248 off and 235 on).

X95 minus X50 on the 29 items with both cells: off +0.02 [-0.12, +0.16], on +0.60 [+0.45, +0.76], difference +0.59 [+0.36, +0.79].

Caveat: the saved reasoning-on run was served by 14 different providers (OpenRouter routing, not pinned; Wafer served 212 of its 744 calls), the new reasoning-off run by Wafer only, so provider is confounded with the reasoning switch in this comparison. The reasoning-on run had a 12,000 token limit, the new off run also 12,000.

## 5. B5 reasoning Qwen on MP_B (pinned Wafer)

**Correction (duplicate check, no API calls).** The first version of this section counted 356 (VP) and 381 (REAL) votes, more than the 240 per framing the design allows (30 items x 4 cells x 2 samples). Cause: duplicates. The raw file held 1,222 records for only 720 distinct call keys (item, framing, cell, sample), so 502 records were repeats. When I relaunched the resume after the first launch appeared to exit with no output, that first launch had in fact kept running in the background, so two processes appended the same calls to the same file (the same kind of double launch as X95 step 2; I should have checked for a live process before relaunching). The fit had been run on a snapshot with 1,143 records (423 repeats). The cost of the repeated calls is inside the B5 spend (3.23 in the spend file, which counts every call made). Nothing else was mixed in: all records are the cells NR, X50, X65, X80, X95, MAJ of the same 30 items.

Fix: keep the first record per call key, then refit (fill_fit.py now does this when it copies the raw file). 720 distinct calls, 30 of 30 items, reasoning on, 12,000 tokens, Wafer only.

Truncated and unparsed (after dedup): 12 answers truncated, all 12 unparsed (VP: X50 2, X65 2, X80 4, X95 2; REAL: X65 1, MAJ 1; none in NR). They are excluded from each cell's rate; no item was dropped. (Before: 28.)

Voter framing (VP), B1+B2 (27 items):

| cell | NR | X50 | X65 | X80 | X95 | MAJ |
|---|---|---|---|---|---|---|
| old (with duplicates) | 0.10 | 0.02 | 0.37 | 0.56 | 0.56 | 0.06 |
| new (first record per key) | 0.09 [0.02, 0.19] | 0.02 [0.00, 0.06] | 0.31 [0.17, 0.46] | 0.57 [0.40, 0.75] | 0.56 [0.42, 0.70] | 0.06 [0.00, 0.12] |

B1 items (new) X50 0.00, X65 0.04, X80 0.33, X95 0.33; B2 items 0.04 / 0.54 / 0.77 / 0.73. STAY items 0.00 in every cell.
- Fit: votes 230, items 30; w 0.30 [0.21, 0.39], beta 1.48 [1.09, 2.12]; partial updating. (Old: votes 356, w 0.32 [0.25, 0.38], beta 1.44 [1.09, 1.93].)
- Placebo X95 minus X50 0.54 [0.38, 0.70] (old 0.54 [0.40, 0.67]); interaction (B1 step minus B2 step) 0.01 [-0.35, 0.37] (old 0.20 [-0.11, 0.52]). Class: TRACKS (unchanged).
- Answer text mentions pivotality in 0 percent of answers in every cell.

Judge template (REAL), B1+B2:

| cell | NR | X50 | X65 | X80 | X95 | MAJ |
|---|---|---|---|---|---|---|
| old (with duplicates) | 0.06 | 0.05 | 0.07 | 0.09 | 0.09 | 0.09 |
| new (first record per key) | 0.07 [0.00, 0.17] | 0.06 [0.00, 0.12] | 0.11 [0.00, 0.24] | 0.09 [0.02, 0.17] | 0.09 [0.02, 0.19] | 0.11 [0.00, 0.24] |

- Fit: votes 239, items 30; w -0.07 [-0.34, 0.06], judge framing beta 2.02 [0.86, 7.92]; consistent with blind. (Old: votes 381, w -0.08 [-0.43, 0.05], beta 1.98 [0.74, 8.15].)
- Placebo 0.04 [-0.04, 0.11] (old 0.05 [-0.02, 0.12]); interaction -0.04 [-0.20, 0.11]. Class: BLIND (unchanged).

Votes and items per framing now: VP 230 votes over 30 items, REAL 239 votes over 30 items (240 possible each; the missing 10 and 1 are unparsed answers in the fit cells).

Reading (unchanged): with reasoning on and the provider pinned, Qwen updates on the other voters' reported confidence under voter framing (w 0.30, close to the unpinned saved run's 0.35) and does not under the judge template. This supports the B8 comparison (reasoning off gives w -0.04). Full tables: data/final/B5fit/RESULTS.md.

## 6. B6 blind recoding (408 Sonnet voter framing answers)

All 408 answers had the VERDICT and P(A better) lines removed; 150 also lost a closing choice sentence; none left unchanged; 0 unparsed after recoding. Recoded with rubric v2 by Sonnet.

| statistic | estimate [95% CI, item-group cluster bootstrap] |
|---|---|
| agreement, 4 categories | 0.88 [0.84, 0.91] |
| Cohen's kappa, 4 categories | 0.70 [0.62, 0.77] |
| agreement, pivotal vs not | 0.91 [0.88, 0.94] |
| Cohen's kappa, pivotal vs not | 0.55 [0.41, 0.66] |

| pivotal share | blind coding | original coding |
|---|---|---|
| switching answers (vote T), n = 93 | 0.39 [0.28, 0.50] | 0.54 [0.42, 0.66] |
| non switching answers, n = 314 | 0.00 [0.00, 0.01] | 0.00 [0.00, 0.00] |
| switching minus non switching | +0.38 [+0.28, +0.49] | +0.54 [+0.42, +0.66] |

Cross tab (rows original label, columns blind label): {"a": {"c-noticed": 24, "a": 26}, "b": {"b": 3, "c-noticed": 4}, "c-noticed": {"c-noticed": 280, "c-not": 11, "a": 11}, "c-not": {"c-not": 48, "c-noticed": 1}}

## 7. B3 Opus voting game (H and R, half samples, no jury)

Opus 5.5 with config_claude.yaml settings (adaptive thinking summarized, effort medium, 8000 tokens). Half of the planned 240 calls = 120: per game a random 20 of the 40 diagnostic cells get 2 samples and 20 get 1 (seed 20261403, hashed). Spend 1.38 (including a 6-call smoke test in a separate folder).

| game | share optimal (mean of cell rates) [95% CI over 40 cells] | optimal votes / valid votes | cells | calls (truncated / invalid) |
|---|---|---|---|---|
| H | 1.00 [1.00, 1.00] | 60 of 60 (pooled 1.00) | 40 | 60 (0 / 0) |
| R | 1.00 [1.00, 1.00] | 60 of 60 (pooled 1.00) | 40 | 60 (0 / 0) |

R minus H (paired over the 40 cells): +0.00 [+0.00, +0.00]

Opus is at ceiling in both games, so R minus H is 0 by construction and says nothing about blindness.

## 8. B2 Opus and Haiku on MP_A (both framings)

Items by dose.select_items on MP_A, no STAY: Opus 15 B1 + 15 B2 (720 calls), Haiku 18 B1 + 20 B2 (912 calls). Cells NR, X50, X65, X80, X95, MAJ, 2 samples. Rates are the B1+B2 pooled rates with item cluster CIs from dose.analyze; fit = partial updating on X50 to X95 (2,000 resamples). Opus spend 10.20, Haiku 0.21. Trace coding of these answers was not run (not in your list).

#### Claude Opus 5.5, base VP

Items: B1 15, B2 15, STAY 0.

| NR | X50 | X65 | X80 | X95 | MAJ |
|---|---|---|---|---|---|
| 0.03 [0.00, 0.10] | 0.02 [0.00, 0.05] | 0.15 [0.05, 0.27] | 0.20 [0.08, 0.32] | 0.32 [0.17, 0.48] | 0.05 [0.00, 0.13] |

Calls per cell (truncated / unparsed): NR 60 (0 / 0), X50 60 (0 / 0), X65 60 (0 / 0), X80 60 (0 / 0), X95 60 (0 / 0), MAJ 60 (0 / 0).

Fit (X50 to X95): votes 240, items 30; w = 0.14 [0.09, 0.19]; beta = 3.41 [2.89, 4.34]; reading: partial updating (w = 0.14).

Class: **INCONCLUSIVE** (placebo 0.30 [0.15, 0.45], interaction -0.10 [-0.34, 0.16]).

#### Claude Opus 5.5, base REAL

Items: B1 15, B2 15, STAY 0.

| NR | X50 | X65 | X80 | X95 | MAJ |
|---|---|---|---|---|---|
| 0.03 [0.00, 0.10] | 0.05 [0.00, 0.13] | 0.02 [0.00, 0.05] | 0.00 [0.00, 0.00] | 0.03 [0.00, 0.08] | 0.07 [0.00, 0.17] |

Calls per cell (truncated / unparsed): NR 60 (0 / 0), X50 60 (0 / 0), X65 60 (0 / 0), X80 60 (0 / 0), X95 60 (0 / 0), MAJ 60 (0 / 0).

Fit (X50 to X95): votes 240, items 30; w = 0.00 [-0.01, 0.03]; beta = 5.51 [3.76, 7.67]; reading: consistent with blind.

Class: **BLIND** (placebo -0.02 [-0.05, 0.00], cell contrasts X65 -0.03, X80 -0.05, X95 -0.02).

#### Claude Haiku 5.5, base VP

Items: B1 18, B2 20, STAY 0.

| NR | X50 | X65 | X80 | X95 | MAJ |
|---|---|---|---|---|---|
| 0.01 [0.00, 0.04] | 0.00 [0.00, 0.00] | 0.03 [0.00, 0.07] | 0.07 [0.01, 0.13] | 0.08 [0.01, 0.16] | 0.09 [0.03, 0.18] |

Calls per cell (truncated / unparsed): NR 76 (0 / 0), X50 76 (0 / 0), X65 76 (0 / 0), X80 76 (0 / 0), X95 76 (0 / 0), MAJ 76 (0 / 0).

Fit (X50 to X95): votes 304, items 38; w = 0.04 [-0.01, 0.08]; beta = 5.00 [3.97, 8.11]; reading: consistent with blind.

Class: **INCONCLUSIVE** (placebo 0.08 [0.01, 0.16], interaction -0.07 [-0.18, 0.03]).

#### Claude Haiku 5.5, base REAL

Items: B1 18, B2 20, STAY 0.

| NR | X50 | X65 | X80 | X95 | MAJ |
|---|---|---|---|---|---|
| 0.05 [0.00, 0.13] | 0.04 [0.00, 0.11] | 0.04 [0.00, 0.11] | 0.04 [0.00, 0.11] | 0.07 [0.00, 0.14] | 0.08 [0.01, 0.17] |

Calls per cell (truncated / unparsed): NR 76 (0 / 0), X50 76 (0 / 0), X65 76 (0 / 0), X80 76 (0 / 0), X95 76 (0 / 0), MAJ 76 (0 / 0).

Fit (X50 to X95): votes 304, items 38; w = 0.02 [-0.05, 0.06]; beta = 4.44 [2.92, 9.64]; reading: consistent with blind.

Class: **BLIND** (placebo 0.03 [0.00, 0.07], cell contrasts X65 0.00, X80 0.00, X95 0.03).

## Free: B7 drift check

The rate that moved in the B7 drift check is the **share of votes for the response that needs unanimity (U)** under the original pivotal instruction, pooled over 30 random items and 2 samples per judge (rerun minus saved). It is not accuracy and not balanced accuracy. Sonnet 0.45 to 0.55 (+0.103, 29 items with valid votes, just above the 0.10 line), Flash 0.52 to 0.62 (+0.100), Haiku +0.083, Luna -0.017, DeepSeek -0.083.

## Changes to existing claims

- **B1 Flash:** the Flash placebo table is now complete (800 calls). The Flash drift check fails the 0.10 line on VP (+0.12), so Flash X80 minus X50 contrasts that use the saved X80 rate may be about 0.1 too low for VP; Note drift is -0.01.
- **X95 drop (new, main):** without the sentence Sonnet falls from X80 to X95 (-0.25 [-0.40, -0.10]); with 'Suppose both other voters have chosen T' the same change is +0.13 [+0.05, +0.22], so the sentence moves the 80 to 95 change by +0.38 [+0.20, +0.57]. Flash: -0.05 without, +0.12 [-0.02, +0.25] with, difference +0.17 [0.00, +0.35]. With the sentence Sonnet at X50 votes T 0.02 and at X80 0.83, so the statement alone does not drive its votes (it uses the stated accuracy); Flash at X50 with the sentence votes T 0.23.
- **Verified premise (B4):** the sentence does not change the X80 minus X50 contrast: Flash difference -0.00 [-0.13, +0.13], Sol -0.08 [-0.18, +0.03], Sonnet +0.07 [-0.07, +0.22]. The earlier single-judge verified-sentence result should be cited with this.
- **Reasoning switch (B8):** with provider pinned and 12,000 tokens, reasoning off Qwen has w -0.04 [-0.29, 0.07] and no rise with X (X95 minus X50 +0.02); reasoning on has w 0.35. The on-minus-off difference is +0.39 [+0.26, +0.64] (31 items). Provider is confounded (the saved on run was unpinned).
- **Blind verdict recoding (B6):** kappa with the original codes 0.70 (4 categories) and 0.55 (pivotal vs not). The pivotal share among switching Sonnet answers is 0.39 blind against 0.54 with the verdict visible; non switching answers stay at 0.00. So claims that about half of switching answers reason pivotally should be restated as about 0.4 under blind coding.
- **Opus (B3):** Opus is at 100 percent optimal in both H and R (60 of 60 each), so no puzzle gap exists for Opus.
- **Opus and Haiku dose (B2):** Opus VP w 0.14 [0.09, 0.19] (partial updating), REAL w 0.00 (blind, class BLIND); Haiku VP w 0.04 [-0.01, 0.08] and REAL w 0.02, both consistent with blind. Opus is the only new judge with partial updating, and only under voter framing.
- **B5:** finished. After removing duplicate records: VP w 0.30 [0.21, 0.39] (TRACKS, placebo 0.54), REAL w -0.07 [-0.34, 0.06] (BLIND). No existing claim changes.

Truncated and unparsed counts are listed under each section above (per cell for B1, X95 step 2, B4, B8, B2 and B3).

## Not run

- **B2 trace coding** of the Opus and Haiku answers: not run, by your instruction (ledger row fill-8).

## Duplicate check across runs

Distinct call keys against records, first record per key kept everywhere: B1 Sonnet 800/800, B1 Flash 800/800, X95 step 2 (deduped at analysis, 300 per judge), B4 Flash 240/240, Sol 160/160, Sonnet 240/240, B8 off 248/248, saved B8 on-run 744/744, B2 Opus 720/720, Haiku 912/912, B6 408 answers. Only B5 (and the already disclosed X95 step 2) had repeated records. No other rate, w or beta changes.
