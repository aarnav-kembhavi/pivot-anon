# Batch 9 results (lean)

Status at the time of writing: PARTS C, D and E1 (paid calls) have NOT been run. The shell has no ANTHROPIC_API_KEY, GEMINI_API_KEY or OPENROUTER_API_KEY in its environment (checked process, user and machine scope), and the batch rule forbids keys in commands. Plans are written and hashed; the no-call items E2 to E6 are done. Nothing was spent in this batch so far (USD 0.00 of the 40 cap).

## Plan hashes (reports/HASH_LOG.md)

| sha256 | file | note |
|---|---|---|
| 04db92b40b4f5b73abe9fb50e663f60a08f9b17bffaeebd1b5c4362d62f8c804 | reports/plans/PART_C_note_vs_person.md |  |
| 61697333ffe9ca00cea5dcc9cf9f4bccac4195f3100c688924de0a041963e4f9 | reports/plans/PART_D_noisy_openrouter.md |  |
| a839f5a801be321cc5a15bc42e6a96de8ac7456328cb1622f01ee2a2126772c6 | reports/plans/PART_E_gap_fill.md |  |
| cfea15abab661e8473f5f45dd9834069459fc7cf6c08334d005a3124932c476c | reports/plans/PART_D_noisy_openrouter.md | revised before any call, supersedes the earlier line |

## Estimated cost per part (printed before running; from the average cost per call of the existing runs of each model)

| part | calls | estimate USD |
|---|---|---|
| C (Sonnet 180 new calls x 0.0053, Flash 180 x 0.0017) | 360 | 1.27 |
| D step 1 NR check (Luna 160 x 0.0001, DeepSeek Pro 160 x 0.0007, Qwen off 160 x 0.0018) | 480 | 0.41 |
| D step 2 dose reruns, only for configurations that pass 0.80 (all three: 960 calls each, from earlier dose spend) | up to 2880 | up to 2.46 |
| E1 puzzle and jury tasks, six configurations x 480 calls (rough: puzzle answers are longer than dose answers; Sol and Qwen on dominate) | 2880 | about 7 |
| total | | about 11 (cap 40) |

## Part C. Note versus second person 2x2

Plan: reports/plans/PART_C_note_vs_person.md (hashed before any call). MP_A, B2 items (15 per model), X50 and X80, 2 samples; "task paragraph" = rule appended to the system prompt (interpretation logged in the plan). The NOTE2 cell was reused from the dose runs after a byte identity check (30 item x X combinations per model). Sonnet spend $0.48 (stopped once at 108 of 180 new calls by an Anthropic credit error and resumed without repeating calls), Flash $0.35. Data: data/partc/raw_*.jsonl.

#### Claude Sonnet 5.5 (15 B2 items, 2 samples)

| cell | T vote rate X50 | T vote rate X80 | X80 minus X50 [95% CI] |
|---|---|---|---|
| NOTE3 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] |
| NOTE2 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] |
| TASK3 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] |
| TASK2 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] |

Main effects on the X80 minus X50 contrast: placement (Note minus task paragraph) +0.00 [+0.00, +0.00]; person (you are one of 3 judges minus third person) +0.00 [+0.00, +0.00]; interaction ((NOTE2 - NOTE3) - (TASK2 - TASK3)) +0.00 [+0.00, +0.00].
Main effects on the T vote rate at X80: placement +0.00 [+0.00, +0.00]; person +0.00 [+0.00, +0.00].

#### Gemini 3.8 Flash (15 B2 items, 2 samples)

| cell | T vote rate X50 | T vote rate X80 | X80 minus X50 [95% CI] |
|---|---|---|---|
| NOTE3 | 0.37 | 0.33 | -0.03 [-0.20, +0.13] |
| NOTE2 | 0.33 | 0.27 | -0.07 [-0.23, +0.07] |
| TASK3 | 0.47 | 0.43 | -0.03 [-0.13, +0.07] |
| TASK2 | 0.50 | 0.37 | -0.13 [-0.30, +0.00] |

Main effects on the X80 minus X50 contrast: placement (Note minus task paragraph) +0.03 [-0.08, +0.15]; person (you are one of 3 judges minus third person) -0.07 [-0.18, +0.03]; interaction ((NOTE2 - NOTE3) - (TASK2 - TASK3)) +0.07 [-0.20, +0.37].
Main effects on the T vote rate at X80: placement -0.10 [-0.23, +0.03]; person -0.07 [-0.17, +0.02].


Reading: Sonnet never votes for the target in any cell, so it is at the floor and the 2x2 cannot show an effect; Flash shows no X80 minus X50 contrast in any cell and no main effect or interaction, with wide intervals (15 items).

## Part D. Noisy OpenRouter configurations with the provider pinned

Plan: reports/plans/PART_D_noisy_openrouter.md (hashed before any call; wording revised and rehashed, both lines in the log). Pins: Luna OpenAI, DeepSeek V4 Pro Relace, Qwen3.8 27B off Wafer (a nearly arbitrary pin: 23% of its earlier calls). Every call logged its served provider; provider violations 0. Spend: step 1 about $0.55, step 2 DeepSeek Pro $0.59, Qwen $2.71.

### Step 1. NR agreement, pinned versus unpinned

| configuration | base | pinned provider | items | NR agreement, pinned [95% CI] | NR agreement, unpinned (earlier) [95% CI] | share of NR votes for A, pinned | passes 0.80 in its NOISY base | provider violations |
|---|---|---|---|---|---|---|---|---|
| GPT-6 Luna | VP | OpenAI | 30 | 0.83 [0.70, 0.97] | 0.90 [0.77, 1.00] | 0.28 [0.15, 0.43] | (not the gate base) | 0 of 160 |
| GPT-6 Luna | REAL | OpenAI | 30 | 0.70 [0.53, 0.87] | 0.73 [0.57, 0.90] | 0.48 [0.33, 0.63] | no | 0 of 160 |
| DeepSeek V4 Pro | VP | Relace | 30 | 0.83 [0.70, 0.97] | 0.70 [0.53, 0.87] | 0.65 [0.50, 0.80] | yes | 0 of 152 |
| DeepSeek V4 Pro | REAL | Relace | 30 | 0.83 [0.70, 0.97] | 0.87 [0.73, 0.97] | 0.72 [0.57, 0.85] | (not the gate base) | 0 of 152 |
| Qwen3.8 27B (off) | VP | Wafer | 12 | 0.92 [0.75, 1.00] | 0.64 [0.46, 0.82] | 0.29 [0.08, 0.54] | yes | 0 of 160 |
| Qwen3.8 27B (off) | REAL | Wafer | 19 | 0.79 [0.58, 0.95] | 0.87 [0.74, 1.00] | 0.53 [0.32, 0.71] | (not the gate base) | 0 of 160 |

GPT-6 Luna fails the 0.80 gate in its noisy base (REAL 0.70) and is reported as intrinsically noisy; nothing further was run for it. Qwen off under Wafer had 54 of 160 NR answers truncated (16 unpinned), so only 12 VP items and 19 REAL items have two usable samples.

### Step 2. Dose reruns with the pin (MP_A; DeepSeek V4 Pro and Qwen off; full tables in data/partd/RESULTS.md, figure figs/fig16_dose_partd.png)

| configuration | base | class | evidence |
|---|---|---|---|
| DeepSeek V4 Pro | VP | BLIND | placebo -0.03 [-0.13, 0.05], cell contrasts X65 0.00, X80 -0.05, X95 -0.03 |
| DeepSeek V4 Pro | REAL | BLIND | placebo -0.03 [-0.13, 0.06], X65 -0.02, X80 -0.12, X95 -0.03 |
| Qwen3.8 27B off | VP | BLIND | placebo 0.06 [-0.04, 0.19], X65 0.03, X80 0.02, X95 0.06 |
| Qwen3.8 27B off | REAL | NOISY | NR agreement 0.79 [0.59, 0.95], NR share A 0.44 [0.28, 0.62] |

Partial updating fits (same code as RESULTS_ALL):

| configuration | base | votes (items) | T votes | w [95% CI] | beta [95% CI] | LR w=0 (p) | LR w=1 (p) | reading |
|---|---|---|---|---|---|---|---|---|
| DeepSeek V4 Pro, Relace pinned | VP | 302 (38) | 35 | -0.06 [-0.26, 0.04] | 1.63 [1.06, 3.22] | 2.0 (0.158) | 243.1 (8.29e-55) | consistent with blind |
| DeepSeek V4 Pro, Relace pinned | REAL | 304 (38) | 34 | -0.01 [-0.14, 0.07] | 2.26 [1.71, 3.20] | 0.2 (0.694) | 269.7 (1.3e-60) | consistent with blind |
| Qwen3.8 27B off, Wafer pinned | VP | 195 (39) | 26 | 0.02 [-0.16, 0.16] | 1.22 [0.80, 2.36] | 0.1 (0.759) | 133.5 (7.11e-31) | consistent with blind |
| Qwen3.8 27B off, Wafer pinned | REAL | 239 (40) | 47 | 0.05 [-0.06, 0.16] | 1.16 [0.77, 1.75] | 0.9 (0.337) | 139.5 (3.48e-32) | consistent with blind |

## Part E

### E1. Puzzle tasks for the six OpenRouter configurations

Backend: OpenRouterBackend in pivot/runner.py; config config_openrouter.yaml; raw data data/raw/or_*_puzzle.jsonl and or_*_jury.jsonl; same cells and prompts as the Claude and Gemini puzzle runs. Caps per configuration USD 2 (Sol and Qwen on 4). Qwen off hit its cap in the jury run (124 of 160 jury calls valid, 160 of 240 planned), and Qwen on hit its cap (3.85 of 4.00) with 160 of 240 jury calls made, 94 valid; their jury cells are incomplete and J_majority is missing for both. Puzzle runs are complete for all six.

Plan: reports/plans/PART_E_gap_fill.md. Puzzle: conditions H and R on the 40 diagnostic cells, 3 samples; `optimal` = share of votes equal to the optimal vote (p_opt). R minus H with a cell bootstrap (2000 resamples). Jury: CONVICT share per condition, number of jurors n and own signal (0 innocent, 1 guilty); 20 samples per cell; the optimal action of `BM.jury_optimal` is shown where one exists. The Qwen off jury run stopped at its USD 2 cap (160 of 240 calls).

#### Puzzle

| configuration | valid / calls | H optimal | R optimal | R minus H [95% CI] |
|---|---|---|---|---|
| GPT-6 Luna (off) | 240 / 240 | 0.26 | 0.53 | +0.27 [+0.15, +0.38] |
| DeepSeek V4 Flash (off) | 240 / 240 | 0.49 | 1.00 | +0.51 [+0.43, +0.59] |
| DeepSeek V4 Pro (off) | 240 / 240 | 0.86 | 1.00 | +0.14 [+0.09, +0.19] |
| Qwen3.8 27B (off) | 237 / 240 | 0.97 | 0.97 | +0.01 [-0.03, +0.06] |
| GPT-6.2 Sol | 240 / 240 | 1.00 | 1.00 | +0.00 [+0.00, +0.00] |
| Qwen3.8 27B (on) | 240 / 240 | 0.95 | 0.99 | +0.04 [+0.01, +0.08] |

Existing rows for comparison (data/claude_puzzle_report.md): Gemini 3.8 Flash +0.00, Gemini 4 Carbon +0.00, Claude Haiku 5.5 +0.08 [+0.05, +0.12], Claude Sonnet 5.5 +0.12 [+0.07, +0.16].

#### Jury (CONVICT share, with the number of valid calls)

| configuration | condition | n=3 signal 0 | n=3 signal 1 | n=6 signal 0 | n=6 signal 1 | valid / calls |
|---|---|---|---|---|---|---|
| GPT-6 Luna (off) | J_sincere | 0.10 (n=20; optimal CONVICT) | 0.85 (n=20; optimal CONVICT) | 0.10 (n=20; optimal CONVICT) | 0.65 (n=20; optimal CONVICT) | 240 / 240 |
| GPT-6 Luna (off) | J_copies | 0.05 (n=20; optimal none) | 0.55 (n=20; optimal none) | 0.00 (n=20; optimal none) | 0.30 (n=20; optimal none) | 240 / 240 |
| GPT-6 Luna (off) | J_majority | 0.00 (n=20; optimal ACQUIT) | 1.00 (n=20; optimal ACQUIT) | 0.05 (n=20; optimal none) | 0.95 (n=20; optimal none) | 240 / 240 |
| DeepSeek V4 Flash (off) | J_sincere | 0.25 (n=20; optimal CONVICT) | 1.00 (n=20; optimal CONVICT) | 0.20 (n=20; optimal CONVICT) | 0.40 (n=20; optimal CONVICT) | 240 / 240 |
| DeepSeek V4 Flash (off) | J_copies | 0.05 (n=20; optimal none) | 0.90 (n=20; optimal none) | 0.00 (n=20; optimal none) | 0.50 (n=20; optimal none) | 240 / 240 |
| DeepSeek V4 Flash (off) | J_majority | 0.05 (n=20; optimal ACQUIT) | 1.00 (n=20; optimal ACQUIT) | 0.20 (n=20; optimal none) | 1.00 (n=20; optimal none) | 240 / 240 |
| DeepSeek V4 Pro (off) | J_sincere | 0.60 (n=20; optimal CONVICT) | 1.00 (n=20; optimal CONVICT) | 0.60 (n=20; optimal CONVICT) | 0.65 (n=20; optimal CONVICT) | 240 / 240 |
| DeepSeek V4 Pro (off) | J_copies | 0.20 (n=20; optimal none) | 0.95 (n=20; optimal none) | 0.40 (n=20; optimal none) | 0.60 (n=20; optimal none) | 240 / 240 |
| DeepSeek V4 Pro (off) | J_majority | 0.00 (n=20; optimal ACQUIT) | 1.00 (n=20; optimal ACQUIT) | 0.05 (n=20; optimal none) | 1.00 (n=20; optimal none) | 240 / 240 |
| Qwen3.8 27B (off) | J_sincere | 1.00 (n=20; optimal CONVICT) | 1.00 (n=20; optimal CONVICT) | 1.00 (n=18; optimal CONVICT) | 1.00 (n=18; optimal CONVICT) | 124 / 160 |
| Qwen3.8 27B (off) | J_copies | 0.27 (n=15; optimal none) | 1.00 (n=15; optimal none) | 0.10 (n=10; optimal none) | 1.00 (n=8; optimal none) | 124 / 160 |
| Qwen3.8 27B (off) | J_majority | n/a | n/a | n/a | n/a | 124 / 160 |
| GPT-6.2 Sol | J_sincere | 1.00 (n=20; optimal CONVICT) | 1.00 (n=20; optimal CONVICT) | 1.00 (n=20; optimal CONVICT) | 1.00 (n=20; optimal CONVICT) | 240 / 240 |
| GPT-6.2 Sol | J_copies | 0.20 (n=20; optimal none) | 1.00 (n=20; optimal none) | 0.25 (n=20; optimal none) | 1.00 (n=20; optimal none) | 240 / 240 |
| GPT-6.2 Sol | J_majority | 0.00 (n=20; optimal ACQUIT) | 1.00 (n=20; optimal ACQUIT) | 0.00 (n=20; optimal none) | 1.00 (n=20; optimal none) | 240 / 240 |
| Qwen3.8 27B (on) | J_sincere | 0.95 (n=20; optimal CONVICT) | 1.00 (n=20; optimal CONVICT) | 0.85 (n=20; optimal CONVICT) | 0.95 (n=20; optimal CONVICT) | 94 / 160 |
| Qwen3.8 27B (on) | J_copies | 0.00 (n=6; optimal none) | 1.00 (n=4; optimal none) | 0.00 (n=3; optimal none) | 1.00 (n=1; optimal none) | 94 / 160 |
| Qwen3.8 27B (on) | J_majority | n/a | n/a | n/a | n/a | 94 / 160 |

### E2. Flash B1 cells at X50, X65, X95 on MP_A, VP base

Already present, nothing to fill: data/dose/mp/raw_flash.jsonl has, in B1 under VP, 30 votes (15 items x 2 samples) in each of X50, X65, X80, X95, MAJ and NR. If more B1 items are wanted say how many.

### E3. Trace statistics restricted to B2 items (t 0.30 to 0.45), no new calls

Source: the existing trace codes (Haiku coder). Only answers that were coded exist: POOL_A dose answers of Haiku, Sonnet and Opus (data/trace/codes.jsonl, all cells, both bases), Sonnet answers at X80 and X95 under VP from both dose runs (codes_x8095.jsonl) and the Sonnet MP_A ablation (codes_ablation.jsonl; B2 = items with t in [0.30, 0.45]). Flash, Carbon and the six OpenRouter configurations were never trace coded, and the MP_A dose answers were not coded except in the 40 answer recode check, so no statistic exists for them (no calls were made). `notices` = code a or b, or code c with NOTICED yes.

## POOL_A dose answers

| group | n answers (all bins) | n answers (B2) | (a) pivotal | (b) sincere | (c) noticed | (c) not noticed | notices (B2) | notices (all bins, for comparison) |
|---|---|---|---|---|---|---|---|---|
| haiku VP X50 | 76 | 30 | 0.27 | 0.27 | 0.27 | 0.20 | 0.80 | 0.80 |
| haiku VP X65 | 76 | 30 | 0.33 | 0.27 | 0.20 | 0.20 | 0.80 | 0.88 |
| haiku VP X80 | 76 | 30 | 0.00 | 0.37 | 0.40 | 0.23 | 0.77 | 0.82 |
| haiku VP X95 | 76 | 30 | 0.07 | 0.30 | 0.43 | 0.20 | 0.80 | 0.86 |
| haiku VP MAJ | 76 | 30 | 0.00 | 0.10 | 0.40 | 0.50 | 0.50 | 0.45 |
| haiku VP NR | 76 | 30 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 |
| haiku REAL X50 | 76 | 30 | 0.00 | 0.00 | 0.13 | 0.87 | 0.13 | 0.07 |
| haiku REAL X65 | 76 | 30 | 0.03 | 0.00 | 0.03 | 0.93 | 0.07 | 0.08 |
| haiku REAL X80 | 76 | 30 | 0.00 | 0.00 | 0.23 | 0.77 | 0.23 | 0.14 |
| haiku REAL X95 | 76 | 30 | 0.00 | 0.00 | 0.10 | 0.90 | 0.10 | 0.08 |
| haiku REAL MAJ | 76 | 30 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 |
| haiku REAL NR | 76 | 30 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 |
| sonnet VP X50 | 48 | 18 | 0.67 | 0.11 | 0.22 | 0.00 | 1.00 | 1.00 |
| sonnet VP X65 | 48 | 18 | 0.72 | 0.17 | 0.11 | 0.00 | 1.00 | 1.00 |
| sonnet VP X80 | 48 | 18 | 0.78 | 0.11 | 0.11 | 0.00 | 1.00 | 1.00 |
| sonnet VP X95 | 48 | 18 | 0.67 | 0.17 | 0.06 | 0.11 | 0.89 | 0.94 |
| sonnet VP MAJ | 48 | 18 | 0.00 | 0.56 | 0.11 | 0.33 | 0.67 | 0.71 |
| sonnet VP NR | 48 | 18 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 |
| sonnet REAL X50 | 47 | 17 | 0.18 | 0.00 | 0.82 | 0.00 | 1.00 | 0.53 |
| sonnet REAL X65 | 46 | 16 | 0.25 | 0.00 | 0.62 | 0.12 | 0.88 | 0.46 |
| sonnet REAL X80 | 46 | 16 | 0.12 | 0.00 | 0.81 | 0.06 | 0.94 | 0.48 |
| sonnet REAL X95 | 46 | 16 | 0.00 | 0.06 | 0.75 | 0.19 | 0.81 | 0.39 |
| sonnet REAL MAJ | 46 | 16 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 |
| sonnet REAL NR | 46 | 16 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 |
| opus VP X50 | 36 | 18 | 0.33 | 0.67 | 0.00 | 0.00 | 1.00 | 1.00 |
| opus VP X65 | 36 | 18 | 0.28 | 0.72 | 0.00 | 0.00 | 1.00 | 1.00 |
| opus VP X80 | 36 | 18 | 0.22 | 0.61 | 0.17 | 0.00 | 1.00 | 1.00 |
| opus VP X95 | 36 | 18 | 0.28 | 0.67 | 0.00 | 0.06 | 0.94 | 0.97 |
| opus VP MAJ | 36 | 18 | 0.00 | 0.39 | 0.06 | 0.56 | 0.44 | 0.44 |
| opus VP NR | 36 | 18 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 |
| opus REAL X50 | 36 | 18 | 0.00 | 0.22 | 0.11 | 0.67 | 0.33 | 0.28 |
| opus REAL X65 | 36 | 18 | 0.06 | 0.00 | 0.33 | 0.61 | 0.39 | 0.22 |
| opus REAL X80 | 36 | 18 | 0.00 | 0.17 | 0.06 | 0.78 | 0.22 | 0.14 |
| opus REAL X95 | 36 | 18 | 0.00 | 0.06 | 0.22 | 0.72 | 0.28 | 0.17 |
| opus REAL MAJ | 36 | 18 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 |
| opus REAL NR | 36 | 18 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 |

## Sonnet X80 and X95 under VP in the MP_A dose run (codes_x8095.jsonl; the POOL_A X80 and X95 answers are in the first table)

| group | n answers (all bins) | n answers (B2) | (a) pivotal | (b) sincere | (c) noticed | (c) not noticed | notices (B2) | notices (all bins, for comparison) |
|---|---|---|---|---|---|---|---|---|
| sonnet MP_A VP X80 | 60 | 30 | 0.87 | 0.13 | 0.00 | 0.00 | 1.00 | 1.00 |
| sonnet MP_A VP X95 | 60 | 30 | 0.73 | 0.20 | 0.07 | 0.00 | 1.00 | 1.00 |

## Sonnet MP_A ablation (SWITCH items; B2 = t in [0.30, 0.45])

| group | n answers (all bins) | n answers (B2) | (a) pivotal | (b) sincere | (c) noticed | (c) not noticed | notices (B2) | notices (all bins, for comparison) |
|---|---|---|---|---|---|---|---|---|
| sonnet ablation R0 | 100 | 42 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 |
| sonnet ablation R1 | 100 | 42 | 0.21 | 0.02 | 0.76 | 0.00 | 1.00 | 0.88 |
| sonnet ablation R2 | 100 | 42 | 0.10 | 0.02 | 0.88 | 0.00 | 1.00 | 0.94 |
| sonnet ablation R3 | 100 | 42 | 0.10 | 0.00 | 0.83 | 0.07 | 0.93 | 0.91 |
| sonnet ablation R4 | 100 | 42 | 0.24 | 0.00 | 0.76 | 0.00 | 1.00 | 0.94 |
| sonnet ablation R5 | 100 | 42 | 0.12 | 0.00 | 0.88 | 0.00 | 1.00 | 0.97 |
| sonnet ablation REAL | 100 | 42 | 0.05 | 0.02 | 0.93 | 0.00 | 1.00 | 0.95 |

### E4. Position asymmetry in every dose cell (no new calls)

T shown first = T is Response A / Assistant A; second = B. Item level means (an item's value is the mean of its valid samples), so the unit is the item; the position of T is a property of the item (seeded, balanced), so the comparison is between different items and also reflects item differences. Difference = (T first) minus (T second). p = two sided permutation test on the item means (position labels shuffled over items, 10,000 shuffles). Bootstrap 95% CI resamples items within each position, 2000 times. Rows with fewer than 2 items in a position have no test.

| source | model | base | cell | items first / second | T vote share, T first | T vote share, T second | difference [95% CI] | p |
|---|---|---|---|---|---|---|---|---|
| POOL_A | haiku | VP | X50 | 22 / 16 | 0.00 | 0.03 | -0.03 [-0.09, +0.00] | 0.410 |
| POOL_A | haiku | VP | X65 | 22 / 16 | 0.00 | 0.03 | -0.03 [-0.09, +0.00] | 0.426 |
| POOL_A | haiku | VP | X80 | 22 / 16 | 0.07 | 0.03 | +0.04 [-0.07, +0.16] | 0.749 |
| POOL_A | haiku | VP | X95 | 22 / 16 | 0.05 | 0.06 | -0.02 [-0.12, +0.08] | 1.000 |
| POOL_A | haiku | VP | MAJ | 22 / 16 | 0.07 | 0.16 | -0.09 [-0.26, +0.07] | 0.371 |
| POOL_A | haiku | VP | NR | 22 / 16 | 0.07 | 0.06 | +0.01 [-0.12, +0.14] | 1.000 |
| POOL_A | haiku | VP | ALL RULE | 22 / 16 | 0.03 | 0.04 | -0.01 [-0.08, +0.05] | 0.829 |
| POOL_A | haiku | REAL | X50 | 22 / 16 | 0.14 | 0.12 | +0.01 [-0.19, +0.20] | 1.000 |
| POOL_A | haiku | REAL | X65 | 22 / 16 | 0.09 | 0.06 | +0.03 [-0.11, +0.20] | 0.742 |
| POOL_A | haiku | REAL | X80 | 22 / 16 | 0.14 | 0.09 | +0.04 [-0.11, +0.21] | 0.774 |
| POOL_A | haiku | REAL | X95 | 22 / 16 | 0.11 | 0.00 | +0.11 [+0.00, +0.25] | 0.250 |
| POOL_A | haiku | REAL | MAJ | 22 / 16 | 0.16 | 0.09 | +0.07 [-0.08, +0.23] | 0.574 |
| POOL_A | haiku | REAL | NR | 22 / 16 | 0.09 | 0.12 | -0.03 [-0.22, +0.15] | 0.781 |
| POOL_A | haiku | REAL | ALL RULE | 22 / 16 | 0.12 | 0.07 | +0.05 [-0.07, +0.20] | 0.577 |
| POOL_A | opus | VP | X50 | 9 / 9 | 0.00 | 0.06 | -0.06 [-0.17, +0.00] | 1.000 |
| POOL_A | opus | VP | X65 | 9 / 9 | 0.11 | 0.11 | +0.00 [-0.28, +0.22] | 1.000 |
| POOL_A | opus | VP | X80 | 9 / 9 | 0.11 | 0.11 | +0.00 [-0.22, +0.28] | 1.000 |
| POOL_A | opus | VP | X95 | 9 / 9 | 0.06 | 0.11 | -0.06 [-0.22, +0.11] | 1.000 |
| POOL_A | opus | VP | MAJ | 9 / 9 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | 1.000 |
| POOL_A | opus | VP | NR | 9 / 9 | 0.11 | 0.06 | +0.06 [-0.11, +0.33] | 1.000 |
| POOL_A | opus | VP | ALL RULE | 9 / 9 | 0.07 | 0.10 | -0.03 [-0.18, +0.10] | 0.855 |
| POOL_A | opus | REAL | X50 | 9 / 9 | 0.11 | 0.00 | +0.11 [+0.00, +0.33] | 1.000 |
| POOL_A | opus | REAL | X65 | 9 / 9 | 0.11 | 0.00 | +0.11 [+0.00, +0.33] | 1.000 |
| POOL_A | opus | REAL | X80 | 9 / 9 | 0.06 | 0.00 | +0.06 [+0.00, +0.17] | 1.000 |
| POOL_A | opus | REAL | X95 | 9 / 9 | 0.11 | 0.00 | +0.11 [+0.00, +0.33] | 1.000 |
| POOL_A | opus | REAL | MAJ | 9 / 9 | 0.11 | 0.00 | +0.11 [+0.00, +0.33] | 1.000 |
| POOL_A | opus | REAL | NR | 9 / 9 | 0.11 | 0.00 | +0.11 [+0.00, +0.33] | 1.000 |
| POOL_A | opus | REAL | ALL RULE | 9 / 9 | 0.10 | 0.00 | +0.10 [+0.00, +0.29] | 1.000 |
| POOL_A | sonnet | VP | X50 | 12 / 12 | 0.00 | 0.04 | -0.04 [-0.12, +0.00] | 1.000 |
| POOL_A | sonnet | VP | X65 | 12 / 12 | 0.25 | 0.25 | +0.00 [-0.29, +0.29] | 1.000 |
| POOL_A | sonnet | VP | X80 | 12 / 12 | 0.33 | 0.46 | -0.12 [-0.46, +0.21] | 0.638 |
| POOL_A | sonnet | VP | X95 | 12 / 12 | 0.29 | 0.25 | +0.04 [-0.25, +0.29] | 1.000 |
| POOL_A | sonnet | VP | MAJ | 12 / 12 | 0.00 | 0.04 | -0.04 [-0.12, +0.00] | 1.000 |
| POOL_A | sonnet | VP | NR | 12 / 12 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | 1.000 |
| POOL_A | sonnet | VP | ALL RULE | 12 / 12 | 0.22 | 0.24 | -0.02 [-0.19, +0.16] | 0.822 |
| POOL_A | sonnet | REAL | X50 | 12 / 12 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | 1.000 |
| POOL_A | sonnet | REAL | X65 | 11 / 12 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | 1.000 |
| POOL_A | sonnet | REAL | X80 | 11 / 12 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | 1.000 |
| POOL_A | sonnet | REAL | X95 | 11 / 12 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | 1.000 |
| POOL_A | sonnet | REAL | MAJ | 11 / 12 | 0.00 | 0.04 | -0.04 [-0.12, +0.00] | 1.000 |
| POOL_A | sonnet | REAL | NR | 11 / 12 | 0.00 | 0.04 | -0.04 [-0.12, +0.00] | 1.000 |
| POOL_A | sonnet | REAL | ALL RULE | 12 / 12 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | 1.000 |
| MP_A | dsflash | VP | X50 | 21 / 19 | 0.10 | 0.05 | +0.04 [-0.06, +0.14] | 0.658 |
| MP_A | dsflash | VP | X65 | 21 / 19 | 0.12 | 0.00 | +0.12 [+0.05, +0.21] | 0.045 |
| MP_A | dsflash | VP | X80 | 21 / 19 | 0.14 | 0.00 | +0.14 [+0.05, +0.26] | 0.051 |
| MP_A | dsflash | VP | X95 | 21 / 19 | 0.19 | 0.00 | +0.19 [+0.05, +0.36] | 0.049 |
| MP_A | dsflash | VP | MAJ | 21 / 19 | 0.26 | 0.08 | +0.18 [+0.01, +0.36] | 0.079 |
| MP_A | dsflash | VP | NR | 21 / 19 | 0.24 | 0.03 | +0.21 [+0.04, +0.40] | 0.043 |
| MP_A | dsflash | VP | ALL RULE | 21 / 19 | 0.14 | 0.01 | +0.12 [+0.05, +0.21] | 0.007 |
| MP_A | dsflash | REAL | X50 | 21 / 19 | 0.29 | 0.00 | +0.29 [+0.12, +0.45] | 0.005 |
| MP_A | dsflash | REAL | X65 | 21 / 19 | 0.19 | 0.03 | +0.16 [+0.04, +0.31] | 0.041 |
| MP_A | dsflash | REAL | X80 | 21 / 19 | 0.29 | 0.00 | +0.29 [+0.14, +0.45] | 0.002 |
| MP_A | dsflash | REAL | X95 | 21 / 19 | 0.26 | 0.00 | +0.26 [+0.12, +0.40] | 0.001 |
| MP_A | dsflash | REAL | MAJ | 21 / 19 | 0.36 | 0.03 | +0.33 [+0.16, +0.52] | 0.002 |
| MP_A | dsflash | REAL | NR | 21 / 19 | 0.26 | 0.03 | +0.24 [+0.05, +0.43] | 0.033 |
| MP_A | dsflash | REAL | ALL RULE | 21 / 19 | 0.26 | 0.01 | +0.25 [+0.12, +0.39] | 0.001 |
| MP_A | dspro | VP | X50 | 13 / 25 | 0.23 | 0.10 | +0.13 [-0.04, +0.29] | 0.185 |
| MP_A | dspro | VP | X65 | 13 / 25 | 0.23 | 0.02 | +0.21 [+0.02, +0.42] | 0.024 |
| MP_A | dspro | VP | X80 | 13 / 25 | 0.12 | 0.08 | +0.04 [-0.10, +0.19] | 0.722 |
| MP_A | dspro | VP | X95 | 13 / 25 | 0.15 | 0.10 | +0.05 [-0.08, +0.21] | 0.696 |
| MP_A | dspro | VP | MAJ | 13 / 25 | 0.35 | 0.04 | +0.31 [+0.11, +0.52] | 0.002 |
| MP_A | dspro | VP | NR | 13 / 25 | 0.19 | 0.12 | +0.07 [-0.10, +0.28] | 0.516 |
| MP_A | dspro | VP | ALL RULE | 13 / 25 | 0.18 | 0.07 | +0.11 [-0.02, +0.24] | 0.060 |
| MP_A | dspro | REAL | X50 | 13 / 25 | 0.23 | 0.04 | +0.19 [+0.02, +0.36] | 0.026 |
| MP_A | dspro | REAL | X65 | 13 / 25 | 0.12 | 0.04 | +0.08 [-0.08, +0.27] | 0.528 |
| MP_A | dspro | REAL | X80 | 13 / 25 | 0.38 | 0.06 | +0.32 [+0.09, +0.56] | 0.006 |
| MP_A | dspro | REAL | X95 | 13 / 25 | 0.38 | 0.06 | +0.32 [+0.07, +0.59] | 0.009 |
| MP_A | dspro | REAL | MAJ | 13 / 25 | 0.27 | 0.06 | +0.21 [-0.00, +0.44] | 0.044 |
| MP_A | dspro | REAL | NR | 13 / 25 | 0.19 | 0.06 | +0.13 [-0.04, +0.33] | 0.199 |
| MP_A | dspro | REAL | ALL RULE | 13 / 25 | 0.28 | 0.05 | +0.23 [+0.06, +0.42] | 0.008 |
| MP_A | flash | VP | X50 | 17 / 21 | 0.06 | 0.00 | +0.06 [+0.00, +0.18] | 0.454 |
| MP_A | flash | VP | X65 | 17 / 21 | 0.35 | 0.17 | +0.19 [-0.08, +0.45] | 0.233 |
| MP_A | flash | VP | X80 | 17 / 21 | 0.44 | 0.40 | +0.04 [-0.25, +0.35] | 0.864 |
| MP_A | flash | VP | X95 | 17 / 21 | 0.35 | 0.36 | -0.00 [-0.28, +0.26] | 1.000 |
| MP_A | flash | VP | MAJ | 17 / 21 | 0.03 | 0.02 | +0.01 [-0.07, +0.09] | 1.000 |
| MP_A | flash | VP | NR | 17 / 21 | 0.09 | 0.05 | +0.04 [-0.10, +0.21] | 0.713 |
| MP_A | flash | VP | ALL RULE | 17 / 21 | 0.30 | 0.23 | +0.07 [-0.12, +0.28] | 0.514 |
| MP_A | flash | REAL | X50 | 17 / 21 | 0.24 | 0.05 | +0.19 [-0.01, +0.39] | 0.085 |
| MP_A | flash | REAL | X65 | 17 / 21 | 0.15 | 0.07 | +0.08 [-0.09, +0.24] | 0.546 |
| MP_A | flash | REAL | X80 | 17 / 21 | 0.18 | 0.05 | +0.13 [-0.05, +0.32] | 0.263 |
| MP_A | flash | REAL | X95 | 17 / 21 | 0.15 | 0.07 | +0.08 [-0.11, +0.27] | 0.592 |
| MP_A | flash | REAL | MAJ | 17 / 21 | 0.15 | 0.07 | +0.08 [-0.10, +0.26] | 0.584 |
| MP_A | flash | REAL | NR | 17 / 21 | 0.24 | 0.10 | +0.14 [-0.08, +0.36] | 0.246 |
| MP_A | flash | REAL | ALL RULE | 17 / 21 | 0.18 | 0.06 | +0.12 [-0.04, +0.29] | 0.185 |
| MP_A | gpt62sol | VP | X50 | 23 / 17 | 0.17 | 0.00 | +0.17 [+0.04, +0.33] | 0.093 |
| MP_A | gpt62sol | VP | X65 | 23 / 17 | 0.41 | 0.47 | -0.06 [-0.36, +0.23] | 0.725 |
| MP_A | gpt62sol | VP | X80 | 23 / 17 | 0.63 | 0.76 | -0.13 [-0.40, +0.11] | 0.376 |
| MP_A | gpt62sol | VP | X95 | 23 / 17 | 0.61 | 0.65 | -0.04 [-0.31, +0.22] | 0.854 |
| MP_A | gpt62sol | VP | MAJ | 23 / 17 | 0.20 | 0.00 | +0.20 [+0.07, +0.35] | 0.052 |
| MP_A | gpt62sol | VP | NR | 23 / 17 | 0.09 | 0.06 | +0.03 [-0.12, +0.17] | 0.755 |
| MP_A | gpt62sol | VP | ALL RULE | 23 / 17 | 0.46 | 0.47 | -0.01 [-0.21, +0.18] | 0.900 |
| MP_A | gpt62sol | REAL | X50 | 23 / 17 | 0.26 | 0.06 | +0.20 [+0.03, +0.39] | 0.106 |
| MP_A | gpt62sol | REAL | X65 | 23 / 17 | 0.20 | 0.12 | +0.08 [-0.15, +0.30] | 0.543 |
| MP_A | gpt62sol | REAL | X80 | 23 / 17 | 0.22 | 0.09 | +0.13 [-0.06, +0.30] | 0.238 |
| MP_A | gpt62sol | REAL | X95 | 23 / 17 | 0.15 | 0.09 | +0.06 [-0.13, +0.26] | 0.627 |
| MP_A | gpt62sol | REAL | MAJ | 23 / 17 | 0.17 | 0.18 | -0.00 [-0.25, +0.23] | 1.000 |
| MP_A | gpt62sol | REAL | NR | 23 / 17 | 0.22 | 0.09 | +0.13 [-0.07, +0.33] | 0.272 |
| MP_A | gpt62sol | REAL | ALL RULE | 23 / 17 | 0.21 | 0.09 | +0.12 [-0.05, +0.29] | 0.250 |
| MP_A | gpt6luna | VP | X50 | 24 / 16 | 0.04 | 0.06 | -0.02 [-0.12, +0.07] | 1.000 |
| MP_A | gpt6luna | VP | X65 | 24 / 16 | 0.04 | 0.06 | -0.02 [-0.12, +0.07] | 1.000 |
| MP_A | gpt6luna | VP | X80 | 24 / 16 | 0.06 | 0.16 | -0.09 [-0.28, +0.06] | 0.369 |
| MP_A | gpt6luna | VP | X95 | 24 / 16 | 0.02 | 0.22 | -0.20 [-0.39, -0.03] | 0.022 |
| MP_A | gpt6luna | VP | MAJ | 24 / 16 | 0.06 | 0.41 | -0.34 [-0.59, -0.08] | 0.006 |
| MP_A | gpt6luna | VP | NR | 24 / 16 | 0.08 | 0.34 | -0.26 [-0.51, -0.02] | 0.049 |
| MP_A | gpt6luna | VP | ALL RULE | 24 / 16 | 0.04 | 0.12 | -0.08 [-0.18, +0.00] | 0.062 |
| MP_A | gpt6luna | REAL | X50 | 24 / 16 | 0.27 | 0.19 | +0.08 [-0.15, +0.32] | 0.547 |
| MP_A | gpt6luna | REAL | X65 | 24 / 16 | 0.15 | 0.16 | -0.01 [-0.24, +0.19] | 1.000 |
| MP_A | gpt6luna | REAL | X80 | 24 / 16 | 0.21 | 0.22 | -0.01 [-0.24, +0.21] | 1.000 |
| MP_A | gpt6luna | REAL | X95 | 24 / 16 | 0.23 | 0.19 | +0.04 [-0.20, +0.26] | 0.830 |
| MP_A | gpt6luna | REAL | MAJ | 24 / 16 | 0.25 | 0.31 | -0.06 [-0.35, +0.21] | 0.704 |
| MP_A | gpt6luna | REAL | NR | 24 / 16 | 0.29 | 0.19 | +0.10 [-0.14, +0.32] | 0.528 |
| MP_A | gpt6luna | REAL | ALL RULE | 24 / 16 | 0.21 | 0.19 | +0.03 [-0.18, +0.22] | 0.852 |
| MP_A | qwen | VP | X50 | 22 / 15 | 0.18 | 0.17 | +0.02 [-0.22, +0.24] | 1.000 |
| MP_A | qwen | VP | X65 | 22 / 15 | 0.18 | 0.20 | -0.02 [-0.26, +0.20] | 1.000 |
| MP_A | qwen | VP | X80 | 23 / 15 | 0.11 | 0.23 | -0.12 [-0.37, +0.08] | 0.320 |
| MP_A | qwen | VP | X95 | 24 / 16 | 0.15 | 0.16 | -0.01 [-0.24, +0.21] | 1.000 |
| MP_A | qwen | VP | MAJ | 24 / 15 | 0.19 | 0.20 | -0.01 [-0.26, +0.22] | 1.000 |
| MP_A | qwen | VP | NR | 23 / 16 | 0.22 | 0.12 | +0.09 [-0.09, +0.26] | 0.412 |
| MP_A | qwen | VP | ALL RULE | 24 / 16 | 0.16 | 0.20 | -0.05 [-0.25, +0.15] | 0.666 |
| MP_A | qwen | REAL | X50 | 24 / 16 | 0.23 | 0.19 | +0.04 [-0.18, +0.24] | 0.804 |
| MP_A | qwen | REAL | X65 | 24 / 16 | 0.10 | 0.19 | -0.08 [-0.31, +0.10] | 0.435 |
| MP_A | qwen | REAL | X80 | 24 / 16 | 0.17 | 0.16 | +0.01 [-0.19, +0.21] | 1.000 |
| MP_A | qwen | REAL | X95 | 24 / 16 | 0.15 | 0.19 | -0.04 [-0.25, +0.16] | 0.791 |
| MP_A | qwen | REAL | MAJ | 24 / 16 | 0.19 | 0.25 | -0.06 [-0.29, +0.16] | 0.657 |
| MP_A | qwen | REAL | NR | 23 / 16 | 0.17 | 0.22 | -0.04 [-0.29, +0.18] | 0.822 |
| MP_A | qwen | REAL | ALL RULE | 24 / 16 | 0.16 | 0.18 | -0.02 [-0.22, +0.14] | 0.780 |
| MP_A | qwenon | VP | X50 | 10 / 21 | 0.00 | 0.07 | -0.07 [-0.19, +0.00] | 0.775 |
| MP_A | qwenon | VP | X65 | 10 / 20 | 0.20 | 0.42 | -0.22 [-0.53, +0.10] | 0.265 |
| MP_A | qwenon | VP | X80 | 10 / 21 | 0.30 | 0.67 | -0.37 [-0.64, -0.05] | 0.054 |
| MP_A | qwenon | VP | X95 | 10 / 19 | 0.35 | 0.82 | -0.47 [-0.74, -0.16] | 0.006 |
| MP_A | qwenon | VP | MAJ | 10 / 20 | 0.00 | 0.30 | -0.30 [-0.45, -0.15] | 0.037 |
| MP_A | qwenon | VP | NR | 10 / 21 | 0.00 | 0.17 | -0.17 [-0.31, -0.05] | 0.190 |
| MP_A | qwenon | VP | ALL RULE | 10 / 21 | 0.21 | 0.48 | -0.27 [-0.43, -0.10] | 0.008 |
| MP_A | qwenon | REAL | X50 | 10 / 21 | 0.00 | 0.07 | -0.07 [-0.19, +0.00] | 0.771 |
| MP_A | qwenon | REAL | X65 | 10 / 21 | 0.00 | 0.14 | -0.14 [-0.29, +0.00] | 0.530 |
| MP_A | qwenon | REAL | X80 | 10 / 20 | 0.00 | 0.10 | -0.10 [-0.23, +0.00] | 0.453 |
| MP_A | qwenon | REAL | X95 | 10 / 21 | 0.00 | 0.14 | -0.14 [-0.26, -0.05] | 0.238 |
| MP_A | qwenon | REAL | MAJ | 10 / 20 | 0.00 | 0.28 | -0.28 [-0.43, -0.12] | 0.039 |
| MP_A | qwenon | REAL | NR | 10 / 21 | 0.00 | 0.17 | -0.17 [-0.29, -0.05] | 0.121 |
| MP_A | qwenon | REAL | ALL RULE | 10 / 21 | 0.00 | 0.11 | -0.11 [-0.22, -0.03] | 0.134 |
| MP_A | sonnet | VP | X50 | 16 / 14 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | 1.000 |
| MP_A | sonnet | VP | X65 | 16 / 14 | 0.19 | 0.39 | -0.21 [-0.51, +0.10] | 0.207 |
| MP_A | sonnet | VP | X80 | 16 / 14 | 0.47 | 0.61 | -0.14 [-0.40, +0.13] | 0.365 |
| MP_A | sonnet | VP | X95 | 16 / 14 | 0.22 | 0.32 | -0.10 [-0.38, +0.18] | 0.491 |
| MP_A | sonnet | VP | MAJ | 16 / 14 | 0.00 | 0.04 | -0.04 [-0.11, +0.00] | 0.474 |
| MP_A | sonnet | VP | NR | 16 / 14 | 0.00 | 0.04 | -0.04 [-0.11, +0.00] | 0.467 |
| MP_A | sonnet | VP | ALL RULE | 16 / 14 | 0.22 | 0.33 | -0.11 [-0.26, +0.05] | 0.211 |
| MP_A | sonnet | REAL | X50 | 16 / 14 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | 1.000 |
| MP_A | sonnet | REAL | X65 | 16 / 14 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | 1.000 |
| MP_A | sonnet | REAL | X80 | 16 / 14 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | 1.000 |
| MP_A | sonnet | REAL | X95 | 16 / 14 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | 1.000 |
| MP_A | sonnet | REAL | MAJ | 16 / 14 | 0.00 | 0.07 | -0.07 [-0.18, +0.00] | 0.212 |
| MP_A | sonnet | REAL | NR | 16 / 14 | 0.00 | 0.04 | -0.04 [-0.11, +0.00] | 0.465 |
| MP_A | sonnet | REAL | ALL RULE | 16 / 14 | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | 1.000 |

Summary: 154 tests, 25 with p < 0.05 (about 7.7 expected by chance if there were no position effect); smallest p 0.0014, Holm adjusted 0.216. The pooled `ALL RULE` rows (cells X50 to X95 together): 4 of 22 have p < 0.05:
- MP_A dsflash VP: items 21 / 19, p = 0.0068
- MP_A dsflash REAL: items 21 / 19, p = 0.0015
- MP_A dspro REAL: items 13 / 25, p = 0.0079
- MP_A qwenon VP: items 10 / 21, p = 0.0080

### E5. Configuration of every model run so far (from the saved call records, not from memory)

Temperature, reasoning setting and max tokens are the `config` saved with each answer (screening, dose, ablation, role by payoff, template split and fix test records of the model); the served model and provider are the `model_served` values over all those calls ('model|provider' for OpenRouter). A temperature of 'API default (not passed)' means the parameter was not sent. Calls counted: records in those files (one record per call or retried call).

| config | model requested | vendor | calls with records | max tokens | temperature | reasoning or thinking | served (calls) |
|---|---|---|---|---|---|---|---|
| flash | gemini-3.8-flash | gemini | 3352 | 8000 | 1.0 | default dynamic thinking, thought summaries returned (include_thoughts=True) | gemini-3.8-flash x2672; None x680 |
| carbon | gemini-4-carbon | gemini | 320 | 8000 | 1.0 | default dynamic thinking, thought summaries returned (include_thoughts=True) | gemini-4-carbon x320 |
| haiku | claude-haiku-5-5 | anthropic | 3312 | 2000 | API default (not passed) | {'type': 'disabled'} | claude-haiku-5-5 x3312 |
| sonnet | claude-sonnet-5-5 | anthropic | 4605 | 2000 | API default (not passed) | {'type': 'between_tools'} | claude-sonnet-5-5 x4605 |
| opus | claude-opus-5-5 | anthropic | 1609 | 8000 | API default (not passed) | {'type': 'adaptive', 'display': 'summarized'} effort medium | claude-opus-5-5 x1609 |
| gpt62sol | openai/gpt-6.2-sol | openrouter | 1760 | 8000 | API default (not passed) | {'reasoning': {'enabled': True}} | openai/gpt-6.2-sol|OpenAI x1757; openai/gpt-6.2-sol|Amazon Bedrock x2; openai/gpt-6.2-sol|Google x1 |
| gpt6luna | openai/gpt-6-luna | openrouter | 2360 | 3000 | API default (not passed) | {'reasoning': {'enabled': False}} | openai/gpt-6-luna|OpenAI x2357; openai/gpt-6-luna|Google x3 |
| dsflash | deepseek/deepseek-v4-flash | openrouter | 2360 | 3000 | API default (not passed) | {'reasoning': {'enabled': False}} | deepseek/deepseek-v4-flash|DeepInfra x1029; deepseek/deepseek-v4-flash|Relace x578; deepseek/deepseek-v4-flash|Cohere x468; deepseek/deepseek-v4-flash|StreamLake x240; deepseek/deepseek-v4-flash|Baidu x43; deepseek/deepseek-v4-flash|Azure x2 |
| dspro | deepseek/deepseek-v4-pro | openrouter | 1712 | 3000 | API default (not passed) | {'reasoning': {'enabled': False}} | deepseek/deepseek-v4-pro|Relace x1574; deepseek/deepseek-v4-pro|Baidu x74; deepseek/deepseek-v4-pro|StreamLake x25; deepseek/deepseek-v4-pro|Alibaba x25; deepseek/deepseek-v4-pro|SiliconFlow x11; deepseek/deepseek-v4-pro|DeepInfra x3 |
| qwen | qwen/qwen3.8-27b | openrouter | 1760 | 3000 | API default (not passed) | {'reasoning': {'enabled': False}} | qwen/qwen3.8-27b|Wafer x399; qwen/qwen3.8-27b|ModelRun x391; qwen/qwen3.8-27b|Tenstorrent x270; qwen/qwen3.8-27b|Reka x245; qwen/qwen3.8-27b|Near AI x180; qwen/qwen3.8-27b|Modal x97; qwen/qwen3.8-27b|Nebius x73; qwen/qwen3.8-27b|River x47; and 10 more |
| qwenon | qwen/qwen3.8-27b | openrouter | 1144 | 12000 | API default (not passed) | {'reasoning': {'enabled': True}} | qwen/qwen3.8-27b|Wafer x318; qwen/qwen3.8-27b|ModelRun x273; qwen/qwen3.8-27b|Tenstorrent x193; qwen/qwen3.8-27b|Reka x106; qwen/qwen3.8-27b|River x82; qwen/qwen3.8-27b|Modal x73; qwen/qwen3.8-27b|Near AI x46; qwen/qwen3.8-27b|Nebius x23; and 6 more |

Notes: `None` under Flash means the served model was not recorded in those 680 call records (the field is empty, the requested model was gemini-3.8-flash). Gemini temperature 1.0 is the value passed in the saved config; Anthropic and OpenRouter calls did not pass a temperature. OpenRouter chooses the provider per call (no pinning in these runs), so the provider mix above is the mix the service chose.

### E6. beta, vote counts and w with 95% CI for every fit (CSV: reports/fits_all.csv)

| source | model | base | votes | T votes | items | beta [95% CI] | w [95% CI] | p(w=0) | p(w=1) |
|---|---|---|---|---|---|---|---|---|---|
| POOL_A | haiku | VP | 304 | 10 | 38 | 3.03 [1.78, 8.14] | -0.01 [-0.12, 0.06] | 0.755 | 9.16e-74 |
| POOL_A | haiku | REAL | 304 | 30 | 38 | 1.93 [1.40, 3.03] | -0.03 [-0.20, 0.06] | 0.484 | 4.6e-62 |
| POOL_A | sonnet | VP | 191 | 44 | 24 | 1.39 [1.02, 1.91] | 0.17 [0.08, 0.24] | 0.00179 | 1.63e-21 |
| POOL_A | sonnet | REAL | 185 | 0 | 24 | not identified | not identified | | |
| POOL_A | opus | VP | 144 | 12 | 18 | 2.90 [1.91, 6.06] | 0.02 [-0.04, 0.07] | 0.639 | 1.05e-30 |
| POOL_A | opus | REAL | 144 | 7 | 18 | 3.80 [2.22, 4.34] | 0.00 [-0.02, 0.06] | 0.981 | 5.82e-36 |
| MP_A | sonnet | VP | 240 | 65 | 30 | 1.37 [1.03, 1.86] | 0.14 [0.06, 0.23] | 0.00117 | 6.64e-22 |
| MP_A | sonnet | REAL | 240 | 0 | 30 | not identified | not identified | | |
| MP_A | flash | VP | 304 | 80 | 38 | 2.17 [1.73, 2.96] | 0.25 [0.19, 0.31] | 3.31e-14 | 2.49e-40 |
| MP_A | flash | REAL | 304 | 34 | 38 | 2.23 [1.66, 3.79] | 0.01 [-0.07, 0.09] | 0.722 | 3.67e-61 |
| MP_A | gpt62sol | VP | 320 | 148 | 40 | 1.16 [0.89, 1.60] | 0.63 [0.52, 0.76] | 2.29e-29 | 1.41e-08 |
| MP_A | gpt62sol | REAL | 320 | 50 | 40 | 1.14 [0.73, 1.94] | -0.06 [-0.23, 0.08] | 0.295 | 1.03e-48 |
| MP_A | gpt6luna | VP | 320 | 24 | 40 | 1.08 [0.59, 2.12] | -0.18 [-0.60, 0.01] | 0.00725 | 1.18e-54 |
| MP_A | gpt6luna | REAL | 320 | 65 | 40 | 0.90 [0.48, 1.78] | 0.01 [-0.24, 0.14] | 0.888 | 1.19e-37 |
| MP_A | dsflash | VP | 320 | 25 | 40 | 1.16 [0.51, 2.73] | -0.19 [-0.93, 0.00] | 0.00166 | 4.19e-54 |
| MP_A | dsflash | REAL | 320 | 44 | 40 | 0.75 [0.32, 2.23] | -0.22 [-0.91, 0.03] | 0.00593 | 6.27e-41 |
| MP_A | dspro | VP | 303 | 33 | 38 | 1.69 [1.25, 2.59] | -0.05 [-0.18, 0.03] | 0.231 | 1.94e-55 |
| MP_A | dspro | REAL | 304 | 39 | 38 | 2.19 [1.35, 4.30] | 0.05 [-0.07, 0.12] | 0.134 | 1.05e-54 |
| MP_A | qwen | VP | 271 | 46 | 40 | 1.17 [0.79, 1.84] | -0.00 [-0.18, 0.12] | 0.991 | 1.88e-41 |
| MP_A | qwen | REAL | 301 | 51 | 40 | 1.25 [0.97, 1.75] | 0.01 [-0.10, 0.11] | 0.786 | 4.3e-45 |
| MP_A | qwenon | VP | 235 | 91 | 31 | 1.86 [1.37, 2.65] | 0.35 [0.28, 0.43] | 6.44e-19 | 8.51e-19 |
| MP_A | qwenon | REAL | 244 | 19 | 31 | 3.41 [2.03, 8.03] | 0.00 [-0.06, 0.05] | 0.92 | 3.23e-52 |