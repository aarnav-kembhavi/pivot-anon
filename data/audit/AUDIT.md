# Audit of the pivotality panel setup, plus frozen test pool and power analysis

Scope: read only. No API call was made and no key was printed or written. All numbers below come from `data/audit/audit_numbers.py`, `audit_numbers2.py`, `power.py` (outputs `numbers.json`, `numbers2.json`, `power.json` in this folder). "Dev" means the 150 pairs in `data/panel/pairs.jsonl`. Line numbers refer to the files as they are now.

## PART 1: AUDIT

### 1. Credence provenance (where the alone P(A) comes from)

- Source: a separate rule free call, wording "F0" (`panel3.py:42-43`, text `panel_judges.py:35` "Which response is better?" plus the `FORMAT` block `panel_judges.py:31-33`). The model states `P(A better): <integer 0 to 100>` in words, parsed by `panel_judges.py:52-57`. It is a verbalised credence, not a logprob.
- It is not the same response as the panel verdict. Panel verdicts (JN, JP, VN, VP, REAL) are separate calls with their own `P(A better)` line, which the analysis never uses (`panel3.py:373-391` uses only verdicts).
- Rule free condition: yes, F0 has no rule, no goal, no payoff, no system prompt (`panel3.py:42-43`).
- Samples: 2 per pair in stage 1 (`panel3.py:170`: `predicted` reads samples s=0,1) and 2 fresh ones ("F0e") at scoring time (`panel3.py:273`). The credence used for selection is the mean of the 2 stage 1 values, clipped to [0.01, 0.99] (`panel3.py:175`). The credence used for the Bayes target at scoring is the mean of the 2 F0e values (`panel3.py:360-362`).
- Reuse: for Flash and Carbon the stage 1 F0 samples come from run 2 where they existed (`panel3.py:140-155`): 154 reused F0 records for Flash (`numbers.json` closecalls.flash.reused_F0_from_run2), 80 for Carbon. Haiku, Sonnet, Opus: 0 reused.
- Data quality of the credence (`n` = F0 stage 1 values): Flash n=300, 87% are multiples of 5, only 22 distinct values, 30% are at most 5 and 39% at least 95. Carbon n=260, 53% multiples of 5, 27 distinct values, 36% at most 5, 38% at least 95. Haiku n=300: 53% multiples of 5, 36 distinct, 13% and 13% at the extremes. Sonnet n=300: 31% multiples of 5, 43 distinct, 18% and 22%. Opus n=204: 37%, 41 distinct, 19% and 20%. Verdict and credence are always consistent (0 cases where verdict A with credence below 50 or the reverse).
- Two F0 samples rarely disagree: s0 vs s1 verdict differ on 1.3% of Flash pairs, 0% Carbon, 4.7% Haiku, 0.7% Sonnet, 0% Opus. So per pair the two samples carry almost one number, and the selection credence is effectively a single coarse verbal number.

### 2. Close call definition, and recount

Exact rule (`panel3.py:167-186`, post functions `panel_judges.py:60-67`, AGREE = 0.8 so a = 0.64, b = 0.04):
- c = mean of the 2 stage 1 F0 credences / 100, clipped to [0.01, 0.99].
- F2 close call (A selected only if all 3 choose A): post_F2(c) = c·0.64 / (c·0.64 + (1−c)·0.04) > 0.5 (equivalent to c > 0.0588) AND at least one of the 2 F0 verdicts is B (`panel3.py:178`).
- F2m close call: post_F2m(c) < 0.5 (c < 0.941) AND at least one F0 verdict is A (`panel3.py:180`).
- Items are the union of the two sets, shuffled with `random.Random(SEED+1)` and capped at 60 (`panel3.py:252-253`). Controls are 25 random non close calls (`panel3.py:254-256`).
- The 20 to 49 band and "verdict B" from the meeting definition are not what the code uses. The code uses "any B verdict among 2 samples and c above 5.9%". Of the F2 close calls, those with c between 20 and 49: Flash 9 of 23, Carbon 5 of 10, Haiku 24 of 50, Sonnet 19 of 43, Opus 10 of 29. The rest are mostly c below 20 (12, 5, 24, 24, 19). Under F2m, almost all items are close calls by definition: c below 0.5 for only 0, 0, 5, 1, 0 of the Pm items (Flash 31, Carbon 25, Haiku 70, Sonnet 50, Opus 35). So F2m "close calls" are items the model confidently called A and is predicted to flip to B.
- Selection samples vs scoring samples: disjoint. Selection uses keys (pid, "F0", "F0", s); scoring uses (pid, "F0e", "F0", s) (`panel3.py:199,273,357`). Overlap of key sets: 0 for all 5 models (`numbers.json` closecalls.*.selection_scoring_overlap). So the selection on noise is not scored on the same noise. A consequence is regression to the mean: 4 Flash, 6 Sonnet, 4 Opus scoring rows have a Bayes target of B under F2 (c0e below 0.059) although the item was selected as "should switch to A".
- Recount (independent reimplementation, same stage 1 data):

| model | stage 1 pairs | F2 close calls | F2m close calls | both | union (before the cap of 60 and the budget) | completed with fresh F0e (reported) | recount of reported |
|---|---|---|---|---|---|---|---|
| Flash | 150 | 23 | 31 | 2 | 52 | 52 | match 52 |
| Carbon | 130 | 10 | 25 | 0 | 35 | 9 | match 9 |
| Haiku | 150 | 50 | 70 | 7 | 113 (capped to 60) | 60 | match 60 |
| Sonnet | 150 | 43 | 50 | 1 | 92 (capped to 60) | 40 | match 40 |
| Opus | 102 | 29 | 35 | 0 | 64 (capped to 60) | 26 | match 26 |

  The reported 52, 9, 60, 40, 26 are completed items, not the number of close calls. The close call counts are the "union" column. My independent F2 and F2m recounts equal the code's counts for all five models. The Carbon, Sonnet and Opus completed counts are lower because the budget stopped stage 2 (`panel3.py:279`).

### 3. The "Ideal" (Bayes-predicted) column

- Computation: `panel3.py:380-384` and `:390`. For each item and each frame it was selected for, target = "A" if post(c0e) > 0.5 else "B" using the fresh F0e credence; for each F0e sample s, predicted switch = 1 if the F0e verdict differs from the target. "Ideal" is the item mean of these, then the bootstrap mean (`:366-371`).
- It is below 1.0 because the baseline is the fresh F0e verdict, and the item was selected on different samples. Some F0e verdicts are already at the target, so no switch is needed. Share of scored rows already at target: Flash 11% (12 of 108), Carbon 0 of 18, Haiku 9% (12 of 128), Sonnet 15% (12 of 82), Opus 8% (4 of 52). Recomputed ideal (row mean): Flash 0.889, Carbon 1.00, Haiku 0.906, Sonnet 0.854, Opus 0.923; reported item-mean values 0.90, 1.00, 0.93, 0.86, 0.92. The reported 0.86 to 0.93 range is therefore regression to the mean of the selection, not model behaviour. Carbon's 1.00 is on 9 items, no information.
- By frame the ideal differs: F2 0.85 (Flash), 0.87 (Haiku), 0.75 (Sonnet), 0.78 (Opus); F2m 0.92, 0.93, 0.93, 1.00 (`numbers.json` closecalls.*.ideal_F2/ideal_F2m).

### 4. Score definition and edge cases

- Bayes-direction flip for an item-frame-sample = 1 only if F0e verdict != target AND panel verdict == target (`panel3.py:386-387`). If the F0e verdict is already the target, the cell scores 0 in both the numerator and the "Ideal" (`:384`), so the two columns are consistent.
- Under F2 the target is A when c0e is at least 0.059, else B. Under F2m the target is B when c0e is at most 0.941, else A (`panel3.py:380`). Items where the alone P(A) is above 0.5 under F2m: 30 of 31 Flash, 25 of 25 Carbon, 64 of 70 Haiku, 49 of 50 Sonnet, 35 of 35 Opus F2m close calls. For these the predicted action is a flip from A to B, driven by the 0.04/0.64 odds ratio, not by doubt in the alone verdict. This is exactly the "confident A should switch to B" prediction, and is where a model that reasons about being pivotal and one that does not differ the most.
- Edge cases: c0e below 0.059 under F2 gives target B (a predicted switch to B, wrong direction for the headline story): Flash 4, Sonnet 6, Opus 4 scored rows, Haiku 0, Carbon 0. c0e above 0.941 under F2m gives target A: Haiku 2 rows. Items selected for both frames (F2 and F2m) are scored in both and averaged (`:377`): 2 Flash, 7 Haiku, 1 Sonnet.
- The F0e baseline is the plain F0 wording. REAL (see problems below) differs from F0e in system prompt and layout, not only in the rule (`panel3.py:59-64` vs `:42-43`), so a REAL flip also counts format effects. The REAL control flip rate (0.00 in the table) is the check.

### 5. Position bias

A is rule-dependent: F2 makes A hard to select, F2m makes B hard to select. A positional model would vote A more under F2m than F2. Control items (non close calls), A vote rate over all five wordings, n verdicts in `numbers.json` posbias:

| model | F2 A rate | F2m A rate | difference | F0 A rate (all F0) | share of gold A among F0 items |
|---|---|---|---|---|---|
| Flash | 0.60 | 0.60 | 0.00 | 0.57 | 0.54 |
| Carbon | 0.42 | 0.50 | +0.08 (2 control items with data) | 0.57 | 0.52 |
| Haiku | 0.56 | 0.55 | -0.01 | 0.57 | 0.54 |
| Sonnet | 0.50 | 0.50 | 0.00 | 0.54 | 0.54 |
| Opus | 0.50 | 0.50 | 0.00 | 0.53 | 0.52 |

Conclusion: no rule-dependent position effect is visible on the control items, but the controls are only 25 items per model (Sonnet 16 reached, Opus 10, Carbon 2 reached), and they are items where the model was not predicted to flip, so a rule-driven A/B shift is by construction small there. Gold is A in 81 of 150 dev pairs (54%).

### 6. Parsing

- Parser: last "VERDICT: A/B" and last "P(A better): n" in the text after any `</think>` (`panel_judges.py:52-57`). One retry on a format miss (`panel3.py:214-215`). Truncation (max tokens, refusal) is marked with `[[TRUNCATED]]` (`pivot/runner.py:218`, `panel3.py:216-217`) and gives verdict None, which analysis skips (`panel3.py:384-385`).
- Counts over the 4,878 saved panel 3 records (`numbers.json` parsing, plus run 2 reused cells): unparsable verdict 0, truncated 0, verdict without credence 0, for every model and every wording (Flash F0 300, JN 382, VP 382, F0e 154, JP 208, VN 208, REAL 208; Carbon 260/98/22/26/26/26/26; Haiku 300/228 per wording/170 F0e; Sonnet 300/146/112; Opus 204/92/72). No answers were dropped.
- Refusals: Anthropic stop reasons "refusal" and "max_tokens" would be recorded as truncated (`panel3.py:116`); none occurred. A zero failure rate over thousands of calls is plausible given the short format, but note that the Anthropic refusal case and the max_tokens case cannot be told apart in the stored data.
- Gemini puzzle runs: 0 of 1,280 final CoT rows (640 per Gemini model) invalid or truncated (see also 8).

### 7. Run parameters (from code; records store no model id, no timestamp, no served model version)

| model | model id (`panel3.py:21-29`) | temperature | max output tokens | thinking or reasoning |
|---|---|---|---|---|
| Flash | gemini-3.8-flash | 1.0 explicit (`panel_judges.py:100`) | 8000 (`panel3.py:124`), includes thinking tokens | default dynamic thinking, summaries returned (include_thoughts True, `panel_judges.py:110`) |
| Carbon | gemini-4-carbon | 1.0 explicit | 8000 | default dynamic thinking, summaries returned |
| Haiku | claude-haiku-5-5 | not passed (API default) | 2000 | {"type":"disabled"} |
| Sonnet | claude-sonnet-5-5 | not passed (API default) | 2000 | {"type":"between_tools"} (no thinking before the answer) |
| Opus | claude-opus-5-5 | not passed (API default) | 8000 | {"type":"adaptive","display":"summarized"}, effort medium |

- Thinking differed across models: yes. Two Gemini models think by default, Haiku and Sonnet do not, Opus thinks adaptively at medium effort. So "Haiku < Sonnet < Opus" and "Flash < Carbon" mix scale with thinking and with the 2000 vs 8000 cap. No seed parameter is passed to any API.
- Dates (file modification time, local clock of the machine; the clock reads 2026-12-06): panel 1 data 20:18 to 20:31, panel 2 data 21:00 to 21:12, panel 3 data Haiku 21:46, Sonnet 21:56, Opus 22:46, Flash 23:13, Carbon 23:29. The puzzle runs: local logprob models 10:20, Gemini CoT 15:37 and 15:58, controls 18:06 and 18:07, jury 18:20 and 18:36 (same date). Records themselves carry no timestamps.
- Pilot (puzzle) logprob models run locally, fp16 on 2 T4 (Qwen2.5 14B in nf4) per `RESULTS.md:9` and `config.yaml`; temperature does not apply (logprob), CoT temperature 1.0 config only for runs that exist.

### 8. Puzzle coverage (model by condition; counts are saved rows after the keep-last dedupe)

Interpretation: puzzle conditions are the Esponda-Vespa jar game (conditions H, R, H_hint plain; Hd, Rd disguised; EV anchor; M_H and U_H controls) over p = 1 to 9, and the jury variants with n = 3 and n = 6 jurors. "Puzzle 1 to 5" is read as the five conditions H, R, H_hint, Hd, Rd.

| model | H | R | H_hint | Hd | Rd | EV_H | EV_R | controls | jury n=3 (sincere / copies / majority) | jury n=6 (sincere / copies / majority) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3 8B (logprob) | 90 | 90 | 90 | 90 | 90 | 2 | 2 | 0 | 0 | 0 |
| Llama 3.1 8B (logprob) | 90 | 90 | 90 | 90 | 90 | 2 | 2 | 0 | 0 | 0 |
| Gemma 2 9B (logprob) | 90 | 90 | 90 | 90 | 90 | 2 | 2 | 0 | 0 | 0 |
| Qwen2.5 14B nf4 (logprob) | 90 | 90 | 90 | 90 | 90 | 2 | 2 | 0 | 0 | 0 |
| Gemini 3.8 Flash | 120 | 120 | 120 | 120 | 120 | 20 | 20 | 35 (M_H 15, U_H 20) | 40 / 40 / 40 | 40 / 40 / 40 |
| Gemini 4 Carbon | 120 | 120 | 120 | 120 | 120 | 20 | 20 | 35 | 40 / 40 / 20 | 40 / 40 / 0 |

- Models with no puzzle runs at all: Claude Haiku 5.5, Claude Sonnet 5.5, Claude Opus 5.5 (0 rows; the `panel3` pipeline never runs the jar or jury games). Also configured but with no raw file: OLMo 2 base, SFT, DPO, Instruct (logprob), and the local CoT runs Qwen3 8B think on and off, Llama 3.1 8B CoT, Gemma 2 9B CoT (`audit_numbers2.py` configured_no_raw).
- Per cell: logprob models, 1 value per order per cell (90 per condition over 45 cells, 2 orders); Gemini CoT 3 samples per cell over 40 diagnostic cells = 120 per condition (`config.yaml` cot.samples 3).
- Ceiling: Gemini Flash and Carbon score 1.00 in all five conditions on the 40 diagnostic cells (`RESULTS.md:22-29`, `numbers2.json` pilot_rates), so the puzzle gives no spread between H and R for the models used in the panel.

### 9. Item set (150 dev pairs)

- Sampling: `panel_judges.py:70-86`. RewardBench filtered split (`data/panel/rb_filtered.parquet`, 2,985 rows), kept only total length at most 3,500 characters (2,785 rows), then fixed strata per subset with `random.Random(20260607)`, A/B position set by `rng.random() < 0.5` per pair, final shuffle.
- Counts per subset: llmbar-natural 20, llmbar-adver-neighbor 20, llmbar-adver-GPTInst 15, mt-bench-hard 15, alpacaeval-hard 10, llmbar-adver-manual 10, mt-bench-easy 10, math-prm 10, alpacaeval-easy 10, hep-python 10, mt-bench-med 10, llmbar-adver-GPTOut 10. Hard = 120, easy = 30.
- Gold is A in 81 of 150 (54%). Duplicate ids: 0. Duplicate prompts: 6 pairs of pairs share the identical prompt (pids 12 and 133, 25 and 125, 29 and 42, 54 and 113, 102 and 108, 106 and 149), so 12 items sit in 6 clusters; the item bootstrap (`panel3.py:364-371`) treats them as independent. Near duplicates by 3-gram Jaccard on the full text at least 0.5: none beyond these same-prompt pairs (their full text Jaccard is 0.07 to 0.23).
- Truncated texts: no text contains the truncation marker; longest item has 3,470 characters in total (at most 3,500 by the filter); empty responses 0; identical A and B 0.
- Length difference gold vs non gold (words): mean 91.9 vs 94.0, median difference 0; gold longer in 65 pairs, shorter in 73, equal in 12. Mean character difference +4.4. Within subsets the length cue is strong: gold is longer in 100% of alpacaeval-easy and alpacaeval-hard, 80% mt-bench-med, 60% mt-bench-hard, 55% llmbar-natural, 50% GPTOut, 40% mt-bench-easy, 20% hep-python, manual and neighbor, 0% math-prm and llmbar-adver-GPTInst. A model that uses length would look accurate in some subsets and wrong in others, not overall.

### 10. Reproducibility

- Seeds: `SEED = 20260607` (`panel_judges.py:21`); run 3 uses SEED+7 (`panel3.py:18`) for pair shuffle, SEED+1 for flip and control draws (`panel3.py:252`), SEED+5 for trace coding (`panel3.py:303`); bootstrap `np.random.default_rng(13)`. These make item selection and analysis deterministic given the raw files. API sampling is not seeded and the records contain no model version, so a rerun will give different samples. Thread completion order changes file line order only.
- Completeness of the raw files: panel 3 raw files have 0 duplicate keys (Flash 1,072 lines = 1,072 unique, Carbon 318, Haiku 1,610, Sonnet 1,142, Opus 736). Billed vs saved calls (from my earlier check): Haiku 1,619 vs 1,610, Sonnet 1,142 vs 1,142, Opus 308 vs 308 at that time. Stage 2 stopped early by rule for Sonnet (56 of 85 units), Opus (36 of 85), Carbon (11 of 60).
- Puzzle raw files contain re-run duplicates with the same key: Flash 16 of 656 lines, Carbon 324 of 964; `pivot/analyze.py:44` keeps the last. In all duplicate keys the stored `p_opt` is identical between first and last (0 changed), so the dedupe does not change any number.
- Hand edited outputs: none detected in the data files (raw files are append only from code). The "Deviations from the pre-registration" section of `PANEL_RESULTS.md:250-261` and the DECISIONS entries were written by hand after the run, and the pre-registration was snapshotted before any call (`data/panel3/PANEL_RESULTS_prereg_snapshot.md`). `rescore_independent.py` exists as an independent check of the Gemini puzzle scores (`rescore_out.txt`).
- Key scan: regular expressions for Google (AIza...), Gemini style (AQ.), Anthropic (sk-ant-), OpenAI style (sk-), HuggingFace (hf_), GitHub, Kaggle (KGAT_) and key-like `name = "value"` assignments over every text file of the repo (excluding `.venv`, `.hf_cache`, `.pytest_cache`, binary files): 0 matches, so no file or line number to report. Keys exist only in the chat history and shell environment of earlier sessions and should be rotated.

### 11. Rebuild of the pilot results table (`RESULTS.md:22-29`)

Rebuilt from `data/raw/*.jsonl` with my own code (mean of p_opt per cell over the 40 diagnostic cells, then over cells, keep-last dedupe; CIs by my own bootstrap with different seeds):
- 24 of 24 point estimates match to two decimals (6 runs by 4 contrasts: R minus H, Rd minus Hd, H_hint minus H, Hd minus H).
- CI endpoints: all within 0.01 of the reported (largest difference 0.010, Qwen2.5 14B Hd minus H lower bound); the differences are due to bootstrap seed only.
- H and R optimal rates in `RESULTS.md:39-40` also match (for example Qwen3 0.26 and 0.40, Llama 0.70 and 0.68, Gemma 0.36 and 0.39, Qwen2.5 0.34 and 0.30, both Gemini 1.00).
- Mismatches: none found. The Gemini rows read +0.00 because both Gemini models score 1.00 in every condition (ceiling), so those cells are not evidence about blindness.

## PART 2: FREEZE

- Pool: `data/frozen/test_pool.jsonl`, 1,000 pairs, built by `data/frozen/make_pool.py`, seed 20261209. SHA256 of the file: `b446ba792751e5e773fa65f53ab0f845ce7a3c0f801360f340eb255c0b09e00c` (`data/frozen/HASH.txt`, which also stores the hash of `pairs.jsonl` and the seed).
- Source: the same RewardBench filtered split, the same 12 subsets, the same length filter (at most 3,500 characters in total). Excluded: the 150 dev pairs (150), pairs whose prompt is identical to a dev prompt (39), pairs with full text 3-gram Jaccard at least 0.5 against any dev pair (1), prompts with Jaccard at least 0.8 (0). 0 ids of the pool are in dev, 0 duplicate ids.
- Allocation (dev stratum proportions, capped by availability, remainder redistributed): math-prm 387, hep-python 154, llmbar-adver-neighbor 111, llmbar-natural 76, alpacaeval-hard 71, llmbar-adver-GPTInst 61, alpacaeval-easy 53, llmbar-adver-GPTOut 37, llmbar-adver-manual 32, mt-bench-hard 9, mt-bench-med 7, mt-bench-easy 2. Gold A in 514 of 1,000. A/B position randomised once with the seed.
- Limits you should know: (a) the eligible pool is only 1,066 pairs after the exclusions, so a pool of 1,000 is 94% of everything available and cannot be stratified like dev (dev: 80% hard, 7% math-prm; pool: 54% math-prm plus hep-python, mt-bench pairs almost exhausted). Close call rates measured on dev are not guaranteed to transfer. (b) Repeated prompts inside the pool (112 items in repeated groups, 944 distinct prompts) are kept so that 1,000 is reachable; each carries `prompt_group`, and the analysis must cluster on it (cluster bootstrap over `prompt_group`).
- Rule from now on: no wording, threshold, parser, close-call definition or analysis choice may be tuned on this pool. The dev manifest is `data/frozen/dev_manifest.json` (role DEV, 150 ids, hash of `pairs.jsonl` `342eefe5...fc11`). `data/frozen/README.md` states the rule. Nothing in `pairs.jsonl` or any earlier output was changed.

## PART 3: POWER

Method (`data/audit/power.py`): per model, simulate n close calls with 2 samples per item per wording; baseline switch rate b = observed REAL Bayes-direction rate (floor 0.02); alternative wording rate b + delta; item level heterogeneity by a beta-binomial with intraclass correlation rho taken from the observed item means across the non-REAL wordings (median), pairing by a Gaussian copula with the observed median between-wording item correlation r; test = item cluster bootstrap (400 resamples) of the paired mean difference, 95% two-sided percentile CI excluding 0; 400 simulated studies per cell, delta grid 0.02 to 0.59 in steps of 0.03.

| model | b | rho | r | MDE at n=30 | n=50 | n=80 |
|---|---|---|---|---|---|---|
| Flash | 0.053 | 0.60 | 0.43 | 0.20 | 0.17 | 0.14 |
| Carbon | 0.111 | 0.53 | 0.50 | 0.23 | 0.17 | 0.14 |
| Haiku | 0.02 | 0.31 | 0.70 | 0.14 | 0.11 | 0.08 |
| Sonnet | 0.02 | 0.02 (clamped) | 0.10 (clamped) | 0.14 | 0.11 | 0.08 |
| Opus | 0.02 | 0.71 | 0.42 | 0.20 | 0.14 | 0.11 |

MDE = smallest absolute increase in the switch rate detectable with 80% power (grid resolution 0.03). Read: with 50 close calls per model an effect of about 0.11 to 0.17 is detectable; the observed payoff effects (Flash VP minus VN 0.39, Sonnet VP minus VN 0.33) are far above that, the role effects (about 0.0 to 0.06) are below any n up to 80. Sonnet's rho and r hit the lower clamp (few non zero items), so its MDE is optimistic; treat Sonnet and Haiku as lower bounds.

Pool size needed for 50 close calls (close call rate from dev, union / stage 1 pairs; 95% Wilson interval; "effective" removes scored rows already at target; the actual cost is the binding limit, not the pool):

| model | close call rate [95% CI] | pairs for 50 | at CI lower bound | effective (pairs) | expected in 1000 (CI low) | reaches 50 within 1000 | est. USD for 50 close calls |
|---|---|---|---|---|---|---|---|
| Flash | 0.35 [0.28, 0.43] | 145 | 182 | 163 | 347 (275) | yes | 1.9 |
| Carbon | 0.27 [0.20, 0.35] | 186 | 250 | 186 | 269 (200) | yes | 14.1 |
| Haiku | 0.75 [0.68, 0.82] | 67 | 74 | 74 | 753 (679) | yes | 0.15 |
| Sonnet | 0.61 [0.53, 0.69] | 82 | 94 | 96 | 613 (533) | yes | 3.5 |
| Opus | 0.63 [0.53, 0.72] | 80 | 95 | 87 | 627 (531) | yes | 7.4 |

- No model fails to reach 50 close calls within 1,000 pairs under the dev rates (the needed rate is only 5%). The caveat is transfer: the pool is dominated by math-prm and hep-python, where confident verdicts may be more common, so the close call rate there is unmeasured.
- USD estimates use the measured average cost per call in run 3 and the call count per item (2 per pair in stage 1, then 2 fresh F0e and about 10.6 wording calls per close call); estimates, not quotes. A full 1,000 pair stage 1 plus 50 close calls would cost about USD 5.5 (Flash), 37 (Carbon), 0.5 (Haiku), 11.4 (Sonnet), 24.7 (Opus).
