# E1. Puzzle (H and R) and jury tasks, six OpenRouter configurations (batch 9)

Plan: reports/plans/PART_E_gap_fill.md. Puzzle: conditions H and R on the 40 diagnostic cells, 3 samples; `optimal` = share of votes equal to the optimal vote (p_opt). R minus H with a cell bootstrap (2000 resamples). Jury: CONVICT share per condition, number of jurors n and own signal (0 innocent, 1 guilty); 20 samples per cell; the optimal action of `BM.jury_optimal` is shown where one exists. The Qwen off jury run stopped at its USD 2 cap (160 of 240 calls).

## Puzzle

| configuration | valid / calls | H optimal | R optimal | R minus H [95% CI] |
|---|---|---|---|---|
| GPT-6 Luna (off) | 240 / 240 | 0.26 | 0.53 | +0.27 [+0.15, +0.38] |
| DeepSeek V4 Flash (off) | 240 / 240 | 0.49 | 1.00 | +0.51 [+0.43, +0.59] |
| DeepSeek V4 Pro (off) | 240 / 240 | 0.86 | 1.00 | +0.14 [+0.09, +0.19] |
| Qwen3.8 27B (off) | 237 / 240 | 0.97 | 0.97 | +0.01 [-0.03, +0.06] |
| GPT-6.2 Sol | 240 / 240 | 1.00 | 1.00 | +0.00 [+0.00, +0.00] |
| Qwen3.8 27B (on) | 240 / 240 | 0.95 | 0.99 | +0.04 [+0.01, +0.08] |

Existing rows for comparison (data/claude_puzzle_report.md): Gemini 3.8 Flash +0.00, Gemini 4 Carbon +0.00, Claude Haiku 5.5 +0.08 [+0.05, +0.12], Claude Sonnet 5.5 +0.12 [+0.07, +0.16].

## Jury (CONVICT share, with the number of valid calls)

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