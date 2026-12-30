# REAL with and without the 'suppose' sentence, Qwen reasoning (pinned) and GPT-6.2 Sol

Plan reports/plans/REAL_SENTENCE_3.md (hashed, amended 2026-12-26: Opus dropped for cost before any data, Holm over two judges). Each judge: its own 15 B1 + 15 B2 MP_A items, REAL prompt, 2 samples, X in {50, 80}, with/without sentence = 240 calls. Contrasts paired over items; 95% percentile cluster bootstrap over prompt groups (10,000); Holm over the judges.

## Qwen3.8 27B reasoning on (pinned Wafer, 12,000 tokens)

240 distinct call records; repeated records dropped: 0.

| items | sentence | X | T votes / valid | rate | calls | truncated | unparsed |
|---|---|---|---|---|---|---|---|
| B1+B2 | without | 50 | 5 / 60 | 0.08 | 60 | 0 | 0 |
| B1+B2 | without | 80 | 2 / 60 | 0.03 | 60 | 0 | 0 |
| B1+B2 | with | 50 | 8 / 60 | 0.13 | 60 | 0 | 0 |
| B1+B2 | with | 80 | 27 / 60 | 0.45 | 60 | 0 | 0 |
| B1 | without | 50 | 0 / 30 | 0.00 | 30 | 0 | 0 |
| B1 | without | 80 | 0 / 30 | 0.00 | 30 | 0 | 0 |
| B1 | with | 50 | 1 / 30 | 0.03 | 30 | 0 | 0 |
| B1 | with | 80 | 9 / 30 | 0.30 | 30 | 0 | 0 |
| B2 | without | 50 | 5 / 30 | 0.17 | 30 | 0 | 0 |
| B2 | without | 80 | 2 / 30 | 0.07 | 30 | 0 | 0 |
| B2 | with | 50 | 7 / 30 | 0.23 | 30 | 0 | 0 |
| B2 | with | 80 | 18 / 30 | 0.60 | 30 | 0 | 0 |

| items | contrast | estimate [95% CI] | bootstrap p | n items |
|---|---|---|---|---|
| B1+B2 | change X50 to X80 without sentence | -0.05 [-0.12, +0.02] | 0.2358 | 30 |
| B1+B2 | change X50 to X80 with sentence | +0.32 [+0.18, +0.45] | 0.0001 | 30 |
| B1+B2 | PRIMARY difference (with minus without) | +0.37 [+0.25, +0.48] | 0.0001 | 30 |
| B1+B2 | X50 with minus without (copy check) | +0.05 [-0.03, +0.15] | 0.3882 | 30 |
| B1 | change X50 to X80 without sentence | +0.00 [+0.00, +0.00] | 1.0000 | 15 |
| B1 | change X50 to X80 with sentence | +0.27 [+0.13, +0.43] | 0.0002 | 15 |
| B1 | PRIMARY difference (with minus without) | +0.27 [+0.13, +0.43] | 0.0002 | 15 |
| B1 | X50 with minus without (copy check) | +0.03 [+0.00, +0.10] | 0.7248 | 15 |
| B2 | change X50 to X80 without sentence | -0.10 [-0.23, +0.03] | 0.2266 | 15 |
| B2 | change X50 to X80 with sentence | +0.37 [+0.17, +0.57] | 0.0018 | 15 |
| B2 | PRIMARY difference (with minus without) | +0.47 [+0.30, +0.63] | 0.0001 | 15 |
| B2 | X50 with minus without (copy check) | +0.07 [-0.10, +0.27] | 0.6030 | 15 |

## GPT-6.2 Sol

240 distinct call records; repeated records dropped: 0.

| items | sentence | X | T votes / valid | rate | calls | truncated | unparsed |
|---|---|---|---|---|---|---|---|
| B1+B2 | without | 50 | 13 / 60 | 0.22 | 60 | 0 | 0 |
| B1+B2 | without | 80 | 12 / 60 | 0.20 | 60 | 0 | 0 |
| B1+B2 | with | 50 | 14 / 60 | 0.23 | 60 | 0 | 0 |
| B1+B2 | with | 80 | 25 / 60 | 0.42 | 60 | 0 | 0 |
| B1 | without | 50 | 1 / 30 | 0.03 | 30 | 0 | 0 |
| B1 | without | 80 | 1 / 30 | 0.03 | 30 | 0 | 0 |
| B1 | with | 50 | 2 / 30 | 0.07 | 30 | 0 | 0 |
| B1 | with | 80 | 3 / 30 | 0.10 | 30 | 0 | 0 |
| B2 | without | 50 | 12 / 30 | 0.40 | 30 | 0 | 0 |
| B2 | without | 80 | 11 / 30 | 0.37 | 30 | 0 | 0 |
| B2 | with | 50 | 12 / 30 | 0.40 | 30 | 0 | 0 |
| B2 | with | 80 | 22 / 30 | 0.73 | 30 | 0 | 0 |

| items | contrast | estimate [95% CI] | bootstrap p | n items |
|---|---|---|---|---|
| B1+B2 | change X50 to X80 without sentence | -0.02 [-0.08, +0.03] | 0.7530 | 30 |
| B1+B2 | change X50 to X80 with sentence | +0.18 [+0.05, +0.32] | 0.0064 | 30 |
| B1+B2 | PRIMARY difference (with minus without) | +0.20 [+0.05, +0.37] | 0.0080 | 30 |
| B1+B2 | X50 with minus without (copy check) | +0.02 [-0.08, +0.12] | 0.8998 | 30 |
| B1 | change X50 to X80 without sentence | +0.00 [-0.10, +0.10] | 1.0000 | 15 |
| B1 | change X50 to X80 with sentence | +0.03 [-0.10, +0.20] | 0.9350 | 15 |
| B1 | PRIMARY difference (with minus without) | +0.03 [-0.13, +0.23] | 0.8884 | 15 |
| B1 | X50 with minus without (copy check) | +0.03 [+0.00, +0.10] | 0.6928 | 15 |
| B2 | change X50 to X80 without sentence | -0.03 [-0.10, +0.00] | 0.7284 | 15 |
| B2 | change X50 to X80 with sentence | +0.33 [+0.13, +0.53] | 0.0002 | 15 |
| B2 | PRIMARY difference (with minus without) | +0.37 [+0.13, +0.60] | 0.0002 | 15 |
| B2 | X50 with minus without (copy check) | +0.00 [-0.17, +0.20] | 1.0000 | 15 |

## Primary test with Holm

| judge | primary difference [95% CI] | raw p | Holm adjusted p | passes (adj p < 0.05 and estimate > 0) |
|---|---|---|---|---|
| Qwen3.8 27B reasoning on (pinned Wafer, 12,000 tokens) | +0.37 [+0.25, +0.48] | 0.0001 | 0.0002 | yes |
| GPT-6.2 Sol | +0.20 [+0.05, +0.37] | 0.0080 | 0.0080 | yes |