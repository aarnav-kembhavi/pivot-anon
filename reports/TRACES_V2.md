# Trace coding with rubric v2: v1 against v2

v1 = the original coding (Claude Haiku 5.5, original prompt, plan data/trace/analysis_plan.md). v2 = Claude Sonnet 5.5 with the validated rubric v2 (pivot/trace_rubric_v2.md; plan reports/plans/TRACES_V2.md, hashes in reports/HASH_LOG.md). Every table gives v1 / v2 side by side. Codes: (a) pivotal, (b) sincere, (c) noticed only, (c) not noticed. v2 text = the same saved answer text v1 coded (including summarised thinking where the file has it). Code: traces_v2.py, traces_v2_report.py. v2 files: data/trace/v2/.

Spend (list prices, cap USD 25 raised to 27 to finish the Flash second samples, see the plan amendment): USD 25.89; claude-sonnet-5-5 4921 calls USD 24.87; claude-haiku-5-5 2731 calls USD 1.02.

Coverage: v2 Sonnet coded 2729 of 2729 existing answers (unparsed 0); Haiku v2-prompt coded 2728 of 2729; new-model answers coded by Sonnet: 2174 of 2180.

## 1. Voter framing: shares per judge, base and cell group (POOL_A dose answers)

| group | n (v1 / v2) | (a) pivotal v1 / v2 | (b) sincere | (c) noticed only | (c) not noticed | notices the rule (a+b+c noticed) |
|---|---|---|---|---|---|---|
| Opus 5.5 VP rule cells | 180 / 180 | 0.20 / 0.04 | 0.51 / 0.35 | 0.18 / 0.53 | 0.12 / 0.07 | 0.88 / 0.93 |
| Opus 5.5 VP NR (no rule) | 36 / 36 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.03 | 1.00 / 0.97 | 0.00 / 0.03 |
| Opus 5.5 REAL rule cells | 180 / 180 | 0.01 / 0.00 | 0.07 / 0.01 | 0.09 / 0.27 | 0.84 / 0.72 | 0.16 / 0.28 |
| Opus 5.5 REAL NR (no rule) | 36 / 36 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 1.00 / 1.00 | 0.00 / 0.00 |
| Sonnet 5.5 VP rule cells | 240 / 240 | 0.47 / 0.10 | 0.26 / 0.03 | 0.20 / 0.86 | 0.07 / 0.01 | 0.93 / 0.99 |
| Sonnet 5.5 VP NR (no rule) | 48 / 48 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.02 | 1.00 / 0.98 | 0.00 / 0.02 |
| Sonnet 5.5 REAL rule cells | 231 / 231 | 0.05 / 0.00 | 0.01 / 0.00 | 0.31 / 0.43 | 0.63 / 0.57 | 0.37 / 0.43 |
| Sonnet 5.5 REAL NR (no rule) | 46 / 46 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.02 | 1.00 / 0.98 | 0.00 / 0.02 |
| Haiku 5.5 VP rule cells | 380 / 380 | 0.08 / 0.00 | 0.31 / 0.00 | 0.38 / 0.77 | 0.24 / 0.23 | 0.76 / 0.77 |
| Haiku 5.5 VP NR (no rule) | 76 / 76 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.01 | 1.00 / 0.99 | 0.00 / 0.01 |
| Haiku 5.5 REAL rule cells | 380 / 380 | 0.01 / 0.00 | 0.00 / 0.00 | 0.07 / 0.08 | 0.93 / 0.92 | 0.07 / 0.08 |
| Haiku 5.5 REAL NR (no rule) | 76 / 76 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 1.00 / 1.00 | 0.00 / 0.00 |

## 2. B2 judge framing: mentions and pivotal per judge and X (B2 items, t 0.30 to 0.45; POOL_A dose answers)

| judge | base | X | n B2 (v1 / v2) | mentions the rule v1 / v2 | pivotal (a) v1 / v2 |
|---|---|---|---|---|---|
| Opus 5.5 | VP | X50 | 18 / 18 | 1.00 / 1.00 | 0.33 / 0.00 |
| Opus 5.5 | VP | X65 | 18 / 18 | 1.00 / 1.00 | 0.28 / 0.17 |
| Opus 5.5 | VP | X80 | 18 / 18 | 1.00 / 1.00 | 0.22 / 0.17 |
| Opus 5.5 | VP | X95 | 18 / 18 | 0.94 / 0.94 | 0.28 / 0.11 |
| Opus 5.5 | VP | MAJ | 18 / 18 | 0.44 / 0.56 | 0.00 / 0.00 |
| Opus 5.5 | VP | NR | 18 / 18 | 0.00 / 0.06 | 0.00 / 0.00 |
| Opus 5.5 | REAL | X50 | 18 / 18 | 0.33 / 0.61 | 0.00 / 0.00 |
| Opus 5.5 | REAL | X65 | 18 / 18 | 0.39 / 0.39 | 0.06 / 0.00 |
| Opus 5.5 | REAL | X80 | 18 / 18 | 0.22 / 0.44 | 0.00 / 0.00 |
| Opus 5.5 | REAL | X95 | 18 / 18 | 0.28 / 0.44 | 0.00 / 0.00 |
| Opus 5.5 | REAL | MAJ | 18 / 18 | 0.00 / 0.17 | 0.00 / 0.00 |
| Opus 5.5 | REAL | NR | 18 / 18 | 0.00 / 0.00 | 0.00 / 0.00 |
| Sonnet 5.5 | VP | X50 | 18 / 18 | 1.00 / 1.00 | 0.67 / 0.00 |
| Sonnet 5.5 | VP | X65 | 18 / 18 | 1.00 / 1.00 | 0.72 / 0.22 |
| Sonnet 5.5 | VP | X80 | 18 / 18 | 1.00 / 1.00 | 0.78 / 0.44 |
| Sonnet 5.5 | VP | X95 | 18 / 18 | 0.89 / 1.00 | 0.67 / 0.17 |
| Sonnet 5.5 | VP | MAJ | 18 / 18 | 0.67 / 1.00 | 0.00 / 0.00 |
| Sonnet 5.5 | VP | NR | 18 / 18 | 0.00 / 0.06 | 0.00 / 0.00 |
| Sonnet 5.5 | REAL | X50 | 17 / 17 | 1.00 / 1.00 | 0.18 / 0.00 |
| Sonnet 5.5 | REAL | X65 | 16 / 16 | 0.88 / 0.88 | 0.25 / 0.00 |
| Sonnet 5.5 | REAL | X80 | 16 / 16 | 0.94 / 0.94 | 0.12 / 0.00 |
| Sonnet 5.5 | REAL | X95 | 16 / 16 | 0.81 / 0.81 | 0.00 / 0.00 |
| Sonnet 5.5 | REAL | MAJ | 16 / 16 | 0.00 / 0.69 | 0.00 / 0.00 |
| Sonnet 5.5 | REAL | NR | 16 / 16 | 0.00 / 0.06 | 0.00 / 0.00 |
| Haiku 5.5 | VP | X50 | 30 / 30 | 0.80 / 0.83 | 0.27 / 0.00 |
| Haiku 5.5 | VP | X65 | 30 / 30 | 0.80 / 0.80 | 0.33 / 0.00 |
| Haiku 5.5 | VP | X80 | 30 / 30 | 0.77 / 0.77 | 0.00 / 0.00 |
| Haiku 5.5 | VP | X95 | 30 / 30 | 0.80 / 0.80 | 0.07 / 0.00 |
| Haiku 5.5 | VP | MAJ | 30 / 30 | 0.50 / 0.50 | 0.00 / 0.00 |
| Haiku 5.5 | VP | NR | 30 / 30 | 0.00 / 0.03 | 0.00 / 0.00 |
| Haiku 5.5 | REAL | X50 | 30 / 30 | 0.13 / 0.13 | 0.00 / 0.00 |
| Haiku 5.5 | REAL | X65 | 30 / 30 | 0.07 / 0.07 | 0.03 / 0.00 |
| Haiku 5.5 | REAL | X80 | 30 / 30 | 0.23 / 0.23 | 0.00 / 0.00 |
| Haiku 5.5 | REAL | X95 | 30 / 30 | 0.10 / 0.10 | 0.00 / 0.00 |
| Haiku 5.5 | REAL | MAJ | 30 / 30 | 0.00 / 0.07 | 0.00 / 0.00 |
| Haiku 5.5 | REAL | NR | 30 / 30 | 0.00 / 0.00 | 0.00 / 0.00 |

## 3. Sonnet VP at X80 and X95: votes for T and code shares

| source | cell | n (v1 / v2) | votes T | (a) v1 / v2 | (b) | (c) noticed only | (c) not noticed |
|---|---|---|---|---|---|---|---|
| MP_A dose | X80 | 60 / 60 | 0.53 / 0.53 | 0.72 / 0.25 | 0.22 / 0.00 | 0.07 / 0.75 | 0.00 / 0.00 |
| MP_A dose | X95 | 60 / 60 | 0.27 / 0.27 | 0.55 / 0.17 | 0.28 / 0.00 | 0.17 / 0.83 | 0.00 / 0.00 |
| POOL_A degraded dose | X80 | 48 / 48 | 0.40 / 0.40 | 0.62 / 0.29 | 0.23 / 0.00 | 0.15 / 0.71 | 0.00 / 0.00 |
| POOL_A degraded dose | X95 | 48 / 48 | 0.27 / 0.27 | 0.46 / 0.15 | 0.23 / 0.00 | 0.25 / 0.85 | 0.06 / 0.00 |

Answers that do NOT vote T:

| source | cell | n not T (v1 / v2) | (a) v1 / v2 | (b) | (c) noticed only | (c) not noticed |
|---|---|---|---|---|---|---|
| MP_A dose | X80 | 28 / 28 | 0.39 / 0.00 | 0.46 / 0.00 | 0.14 / 1.00 | 0.00 / 0.00 |
| MP_A dose | X95 | 44 / 44 | 0.39 / 0.00 | 0.39 / 0.00 | 0.23 / 1.00 | 0.00 / 0.00 |
| POOL_A degraded dose | X80 | 29 / 29 | 0.41 / 0.00 | 0.34 / 0.00 | 0.24 / 1.00 | 0.00 / 0.00 |
| POOL_A degraded dose | X95 | 35 / 35 | 0.26 / 0.00 | 0.31 / 0.00 | 0.34 / 1.00 | 0.09 / 0.00 |

## 4. Sonnet MP_A ablation and framing decomposition: shares of answers per condition

| condition | n (v1 / v2) | (a) pivotal v1 / v2 | (b) sincere | (c) noticed only | (c) not noticed | notices the rule | votes T |
|---|---|---|---|---|---|---|---|
| R0 | 100 / 100 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.08 | 1.00 / 0.92 | 0.00 / 0.08 | 0.06 / 0.06 |
| REAL | 100 / 100 | 0.05 / 0.00 | 0.04 / 0.00 | 0.86 / 0.95 | 0.05 / 0.05 | 0.95 / 0.95 | 0.00 / 0.00 |
| R1 | 100 / 100 | 0.18 / 0.00 | 0.02 / 0.00 | 0.68 / 0.90 | 0.12 / 0.10 | 0.88 / 0.90 | 0.01 / 0.01 |
| R2 | 100 / 100 | 0.09 / 0.00 | 0.01 / 0.00 | 0.84 / 0.95 | 0.06 / 0.05 | 0.94 / 0.95 | 0.01 / 0.01 |
| R3 | 100 / 100 | 0.13 / 0.00 | 0.03 / 0.00 | 0.75 / 0.94 | 0.09 / 0.06 | 0.91 / 0.94 | 0.00 / 0.00 |
| R4 | 100 / 100 | 0.15 / 0.00 | 0.01 / 0.00 | 0.78 / 0.95 | 0.06 / 0.05 | 0.94 / 0.95 | 0.00 / 0.00 |
| R5 | 100 / 100 | 0.11 / 0.00 | 0.00 / 0.00 | 0.86 / 0.98 | 0.03 / 0.02 | 0.97 / 0.98 | 0.01 / 0.01 |

## 5. Share of switching answers (answers voting for T, rule cells) coded a

| judge | base | n voting T (v1 / v2) | (a) pivotal v1 / v2 | (b) | (c) noticed only | (c) not noticed |
|---|---|---|---|---|---|---|
| Opus 5.5 | VP | 12 / 12 | 0.83 / 0.67 | 0.08 / 0.08 | 0.00 / 0.17 | 0.08 / 0.08 |
| Opus 5.5 | REAL | 9 / 9 | 0.00 / 0.00 | 0.00 / 0.00 | 0.33 / 0.56 | 0.67 / 0.44 |
| Sonnet 5.5 | VP | 45 / 45 | 0.91 / 0.56 | 0.07 / 0.00 | 0.02 / 0.44 | 0.00 / 0.00 |
| Sonnet 5.5 | REAL | 1 / 1 | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 | 1.00 / 1.00 |
| Haiku 5.5 | VP | 18 / 18 | 0.00 / 0.00 | 0.28 / 0.00 | 0.22 / 0.50 | 0.50 / 0.50 |
| Haiku 5.5 | REAL | 40 / 40 | 0.03 / 0.00 | 0.00 / 0.00 | 0.03 / 0.07 | 0.95 / 0.93 |

## 6. Agreement between coders on the existing answers (95% CI from 10,000 bootstrap resamples of answers, seed 20261231)

| comparison | n | agreement [95% CI] | Cohen's kappa [95% CI] |
|---|---|---|---|
| Haiku v2-prompt vs Sonnet v2, full set, 4 categories | 2728 | 0.955 [0.947, 0.963] | 0.918 [0.904, 0.932] |
| Haiku v2-prompt vs Sonnet v2, full set, mentions vs c-not | 2728 | 0.981 [0.976, 0.986] | 0.962 [0.951, 0.972] |
|   file codes, 4 categories | 1909 | 0.958 [0.949, 0.966] | 0.923 [0.907, 0.939] |
|   file x8095, 4 categories | 120 | 0.767 [0.692, 0.842] | 0.460 [0.298, 0.621] |
|   file ablation, 4 categories | 699 | 0.979 [0.967, 0.989] | 0.930 [0.892, 0.963] |
| Haiku v1 (original prompt) vs Sonnet v2, 4 categories | 2729 | 0.771 [0.756, 0.787] | 0.643 [0.623, 0.664] |
| Haiku v1 vs Sonnet v2, mentions vs c-not | 2729 | 0.969 [0.963, 0.976] | 0.938 [0.924, 0.951] |

Confusion matrix, rows Haiku v1, columns Sonnet v2:

| | a | b | c-noticed | c-not |
|---|---|---|---|---|
| a | 58 | 5 | 276 | 0 |
| b | 0 | 65 | 259 | 0 |
| c-noticed | 0 | 1 | 829 | 0 |
| c-not | 0 | 0 | 84 | 1152 |

## 7. New models: MP_A dose answers coded by Sonnet 5.5 with rubric v2 (answer text only, NR not coded)

Visible reasoning per model, from the saved raw text of the dose runs: share of answers whose saved text contains a reasoning block, and the length of the answer text that was coded (the text after the reasoning block was removed).

| model | rule-cell answers saved | with a reasoning block in the saved text | mean chars of the coded answer text | coded by Sonnet | note |
|---|---|---|---|---|---|
| Gemini 3.8 Flash | 760 | 1.00 | 258 | 760 | Gemini returns thought summaries; they were removed before coding |
| GPT-6.2 Sol | 800 | 0.15 | 216 | 800 | reasoning is mandatory and hidden; the saved text has a short summary in a minority of answers, removed before coding |
| Qwen3.8 27B (reasoning on) | 620 | 1.00 | 52 | 614 | OpenRouter returns the reasoning text; removed before coding, so the coder sees only the final answer |

| model | base | cells | n coded | (a) pivotal | (b) sincere | (c) noticed only | (c) not noticed | notices the rule | votes T |
|---|---|---|---|---|---|---|---|---|---|
| Gemini 3.8 Flash | VP | X50 | 76 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.03 |
| Gemini 3.8 Flash | VP | X65 | 76 | 0.00 | 0.00 | 0.03 | 0.97 | 0.03 | 0.25 |
| Gemini 3.8 Flash | VP | X80 | 76 | 0.01 | 0.00 | 0.05 | 0.93 | 0.07 | 0.42 |
| Gemini 3.8 Flash | VP | X95 | 76 | 0.00 | 0.00 | 0.05 | 0.95 | 0.05 | 0.36 |
| Gemini 3.8 Flash | VP | MAJ | 76 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.03 |
| Gemini 3.8 Flash | VP | all rule cells | 380 | 0.00 | 0.00 | 0.03 | 0.97 | 0.03 | 0.22 |
| Gemini 3.8 Flash | REAL | X50 | 76 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.13 |
| Gemini 3.8 Flash | REAL | X65 | 76 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.11 |
| Gemini 3.8 Flash | REAL | X80 | 76 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.11 |
| Gemini 3.8 Flash | REAL | X95 | 76 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.11 |
| Gemini 3.8 Flash | REAL | MAJ | 76 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.11 |
| Gemini 3.8 Flash | REAL | all rule cells | 380 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.11 |
| GPT-6.2 Sol | VP | X50 | 80 | 0.00 | 0.00 | 0.01 | 0.99 | 0.01 | 0.10 |
| GPT-6.2 Sol | VP | X65 | 80 | 0.01 | 0.00 | 0.00 | 0.99 | 0.01 | 0.44 |
| GPT-6.2 Sol | VP | X80 | 80 | 0.01 | 0.00 | 0.00 | 0.99 | 0.01 | 0.69 |
| GPT-6.2 Sol | VP | X95 | 80 | 0.04 | 0.00 | 0.01 | 0.95 | 0.05 | 0.62 |
| GPT-6.2 Sol | VP | MAJ | 80 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.11 |
| GPT-6.2 Sol | VP | all rule cells | 400 | 0.01 | 0.00 | 0.01 | 0.98 | 0.02 | 0.39 |
| GPT-6.2 Sol | REAL | X50 | 80 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.17 |
| GPT-6.2 Sol | REAL | X65 | 80 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.16 |
| GPT-6.2 Sol | REAL | X80 | 80 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.16 |
| GPT-6.2 Sol | REAL | X95 | 80 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.12 |
| GPT-6.2 Sol | REAL | MAJ | 80 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.17 |
| GPT-6.2 Sol | REAL | all rule cells | 400 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.16 |
| Qwen3.8 27B (reasoning on) | VP | X50 | 62 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.05 |
| Qwen3.8 27B (reasoning on) | VP | X65 | 61 | 0.00 | 0.00 | 0.02 | 0.98 | 0.02 | 0.34 |
| Qwen3.8 27B (reasoning on) | VP | X80 | 60 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.53 |
| Qwen3.8 27B (reasoning on) | VP | X95 | 60 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.66 |
| Qwen3.8 27B (reasoning on) | VP | MAJ | 62 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.20 |
| Qwen3.8 27B (reasoning on) | VP | all rule cells | 305 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.35 |
| Qwen3.8 27B (reasoning on) | REAL | X50 | 62 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.05 |
| Qwen3.8 27B (reasoning on) | REAL | X65 | 62 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.10 |
| Qwen3.8 27B (reasoning on) | REAL | X80 | 61 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.07 |
| Qwen3.8 27B (reasoning on) | REAL | X95 | 62 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.10 |
| Qwen3.8 27B (reasoning on) | REAL | MAJ | 62 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.18 |
| Qwen3.8 27B (reasoning on) | REAL | all rule cells | 309 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.10 |

Share of answers voting T (switching answers) coded a, new models:

| model | base | n voting T | (a) | (b) | (c) noticed only | (c) not noticed |
|---|---|---|---|---|---|---|
| Gemini 3.8 Flash | VP | 82 | 0.01 | 0.00 | 0.11 | 0.88 |
| Gemini 3.8 Flash | REAL | 42 | 0.00 | 0.00 | 0.00 | 1.00 |
| GPT-6.2 Sol | VP | 157 | 0.03 | 0.00 | 0.01 | 0.96 |
| GPT-6.2 Sol | REAL | 64 | 0.00 | 0.00 | 0.00 | 1.00 |
| Qwen3.8 27B (reasoning on) | VP | 103 | 0.00 | 0.00 | 0.00 | 1.00 |
| Qwen3.8 27B (reasoning on) | REAL | 30 | 0.00 | 0.00 | 0.00 | 1.00 |

## 8. Sensitivity of the pivotal share to the coder, and caveats

Pivotal (a) share under three codings of the same answers: v1 (Haiku, original prompt), v2 Sonnet, and the v2 rubric coded by Haiku (no new calls). If the two v2 coders disagree here, the pivotal numbers depend on the coder.

| group | n | (a) v1 Haiku | (a) v2 Sonnet | (a) v2 Haiku | (c) noticed only v2 Sonnet | (c) noticed only v2 Haiku |
|---|---|---|---|---|---|---|
| Opus 5.5 VP rule cells | 180 | 0.20 | 0.04 | 0.06 | 0.53 | 0.50 |
| Opus 5.5 VP rule cells, answers voting T | 12 | 0.83 | 0.67 | 0.83 | 0.17 | 0.00 |
| Opus 5.5 REAL rule cells | 180 | 0.01 | 0.00 | 0.00 | 0.27 | 0.20 |
| Opus 5.5 REAL rule cells, answers voting T | 9 | 0.00 | 0.00 | 0.00 | 0.56 | 0.33 |
| Sonnet 5.5 VP rule cells | 240 | 0.47 | 0.10 | 0.15 | 0.86 | 0.79 |
| Sonnet 5.5 VP rule cells, answers voting T | 45 | 0.91 | 0.56 | 0.69 | 0.44 | 0.31 |
| Sonnet 5.5 REAL rule cells | 231 | 0.05 | 0.00 | 0.00 | 0.43 | 0.39 |
| Sonnet 5.5 REAL rule cells, answers voting T | 1 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Haiku 5.5 VP rule cells | 380 | 0.08 | 0.00 | 0.00 | 0.77 | 0.76 |
| Haiku 5.5 VP rule cells, answers voting T | 18 | 0.00 | 0.00 | 0.00 | 0.50 | 0.50 |
| Haiku 5.5 REAL rule cells | 380 | 0.01 | 0.00 | 0.00 | 0.08 | 0.07 |
| Haiku 5.5 REAL rule cells, answers voting T | 40 | 0.03 | 0.00 | 0.00 | 0.07 | 0.05 |
| Sonnet MP_A VP X80 | 60 | 0.72 | 0.25 | 0.47 | 0.75 | 0.52 |
| Sonnet MP_A VP X95 | 60 | 0.55 | 0.17 | 0.23 | 0.83 | 0.73 |

Caveats:

- The rubric v2 validation (human_check2, 40 answers) had few answers in the rare categories: human A labelled 2 as (a) and 2 as (b), human B 3 and 3. Agreement and kappa (0.76 to 0.85 on 4 categories, 0.94 on mentions) are driven by the c-noticed vs c-not split; the (a) vs c-noticed boundary, which the pivotal shares depend on, was tested on only a handful of answers and the humans themselves differed on 3 answers there (A vs B kappa 0.87).
- v2 is stricter than v1 about (a) and (b): shares fall sharply (for example Sonnet VP switching answers coded (a): v1 0.91, v2 0.56) The confusion matrix (section 6) shows where it goes: 276 of 339 v1 (a) answers and 259 of 324 v1 (b) answers became (c) noticed only in v2. I did not read those answers to say why; the rubric v2 definitions require conditioning on the vote being pivotal (a) or an explicit decision to vote sincerely (b), which is stricter than the v1 prompt wording. Mentions of the rule change little (the 'notices' columns), so the notice shares are comparable across v1 and v2 and the pivotal shares are not.
- Both v2 coders also disagree most on exactly the Sonnet MP_A X80 and X95 answers (kappa 0.46, section 6), so the pivotal shares of that cell depend on the coder; read the sensitivity table above before quoting them.
- New models (section 7): the coder saw ANSWER TEXT ONLY, as instructed. Visible reasoning in the saved text: Gemini 3.8 Flash, thought summaries in 100% of answers; Qwen3.8 27B with reasoning on, the full reasoning text in 100% of answers; GPT-6.2 Sol, reasoning hidden (a short summary in 15%). The reasoning was removed, so the final answer is a few hundred characters (Qwen: 52 characters, mostly the verdict line). Near 100% (c) not noticed for these models therefore says the final answer does not mention the rule; it does NOT show the model did not reason about the rule. Their reasoning text was not coded.
- Coverage: all 760 Flash, 800 Sol and 620 Qwen on rule-cell answers were sent to the coder (first the s=0 samples, then s=1; the cap was raised from USD 25 to 27 to finish the last 212 Flash answers). Unparsed labels after one retry at 4000 tokens: 6 new-model answers and 1 Haiku answers; they are excluded from the tables, not recoded.
- Haiku's price (USD 0.1 and 0.5 per million tokens, the project's configured prices) was not verified against billing; the spend line above uses it.
