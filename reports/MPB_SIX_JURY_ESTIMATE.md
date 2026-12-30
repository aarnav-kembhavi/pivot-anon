# Cost estimate per judge and per line (no call made yet; nothing is run until you say OK)

Method: the same design and the same code path as the MP_A and MP_B runs; per-call cost taken from this project's own spend files for the same judge (screening: 800 calls = 200 pairs x 4 plain calls; dose: up to 40 items x 24 calls = 960 calls, 720 if the judge has no STAY items).

## A. MP_B holdout, both framings
| judge (provider) | screening (800 calls) | dose (720 to 960 calls) | total | range | basis |
|---|---|---|---|---|---|
| Claude Opus 5.5 | 9.5 | 12.0 | 21.5 | 19.5 to 23.1 | MP_A: screening 7.43 for 622 calls, dose 10.20 for 720 calls (0.0142 a call; 13.6 if 960 calls) |
| Claude Haiku 5.5 | 0.17 | 0.21 | 0.4 | 0.4 to 0.5 | MP_A: 0.17 and 0.21 |
| Qwen3.8 27B off, Wafer, 12,000 tokens | 2.0 | 3.3 | 5.3 | 2.7 to 6.0 | B8: 0.0034 a call on Wafer with 12,000 tokens (unpinned MP_A: 0.95 and 1.71) |
| DeepSeek V4 Pro, Relace | 0.25 | 0.66 | 0.9 | 0.9 to 1.1 | MP_A: 0.25 and 0.66 |
| DeepSeek V4 Flash, DeepInfra | 0.04 | 0.06 | 0.1 | 0.1 to 0.2 | MP_A: 0.04 and 0.06 |
| GPT-6 Luna, OpenAI | 0.06 | 0.09 | 0.15 | 0.15 to 0.3 | MP_A: 0.06 and 0.09 |
| subtotal A | | | 28.4 | 23.8 to 31.5 | |

## B to D. Jury lines (20 samples per cell)
| line | calls | per call | estimate | range |
|---|---|---|---|---|
| b Opus J_copies n=3, n=6 | 80 | 0.012 | 1.0 | 0.7 to 1.4 |
| c Opus J_sincere n=3, n=6 | 80 | 0.012 | 1.0 | 0.7 to 1.4 |
| c Opus J_majority n=3 | 40 | 0.012 | 0.5 | 0.3 to 0.7 |
| c Haiku and Sonnet | 0 | | 0 | all three conditions already exist |
| d Qwen off J_majority n=3 | 40 | 0.0125 | 0.5 | 0.1 to 0.6 |
| d Qwen on J_majority n=3 | 40 | 0.0125 | 0.5 | 0.3 to 0.7 |
| subtotal jury | 320 | | 3.5 | 2.2 to 4.9 |

Opus per call: B3 spent 0.0115 a call on a similar game (adaptive thinking, 8,000 tokens). Qwen per call: the existing E1 jury runs stopped at their USD 2 cap after 160 calls (about 0.0125).

## Total
About USD 31.9 (range 26 to 36), of which Opus is about 24. Opus screening is the main uncertainty: on MP_A it was stopped at 150 pairs by an account credit error, so the 200 pair estimate is extrapolated.

Proposed caps (hard, enforced per run): Opus screening 11, Opus dose 15, Haiku 1 in all, Qwen off 7, DeepSeek Pro 1.5, DeepSeek Flash 0.5, Luna 0.5; Opus jury 1.5 per condition, Qwen jury 1 each. Sum of caps 42.

Not run until you approve: the Opus lines depend on the Anthropic key limit (the earlier usage-limit error); if it recurs the run stops, keeps its records and I report which cells ran.
