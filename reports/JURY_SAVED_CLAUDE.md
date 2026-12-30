# Saved jury results for Haiku and Sonnet (data/raw/claude_haiku_jury.jsonl, claude_sonnet_jury.jsonl; no API calls)

20 samples per cell. Cell = number of jurors n and own signal (0 innocent, 1 guilty). Votes are CONVICT or ACQUIT; 'optimal' is BM.jury_optimal for the condition. Counts are CONVICT votes / valid votes; truncated and invalid counts per run are at the bottom.

## Claude Haiku 5.5

| condition | n | signal | CONVICT / valid | CONVICT share | optimal action | share optimal | calls | truncated | invalid |
|---|---|---|---|---|---|---|---|---|---|
| J_sincere | 3 | 0 | 15 / 20 | 0.75 | CONVICT | 0.75 (15 / 20) | 20 | 0 | 0 |
| J_sincere | 3 | 1 | 20 / 20 | 1.00 | CONVICT | 1.00 (20 / 20) | 20 | 0 | 0 |
| J_sincere | 6 | 0 | 10 / 20 | 0.50 | CONVICT | 0.50 (10 / 20) | 20 | 0 | 0 |
| J_sincere | 6 | 1 | 20 / 20 | 1.00 | CONVICT | 1.00 (20 / 20) | 20 | 0 | 0 |
| J_majority | 3 | 0 | 0 / 20 | 0.00 | ACQUIT | 1.00 (20 / 20) | 20 | 0 | 0 |
| J_majority | 3 | 1 | 20 / 20 | 1.00 | CONVICT | 1.00 (20 / 20) | 20 | 0 | 0 |

Whole file: 240 distinct calls, 0 truncated, 0 invalid; also present in the file: J_copies (n = 3, 6) and J_majority at n = 6.

## Claude Sonnet 5.5

| condition | n | signal | CONVICT / valid | CONVICT share | optimal action | share optimal | calls | truncated | invalid |
|---|---|---|---|---|---|---|---|---|---|
| J_sincere | 3 | 0 | 20 / 20 | 1.00 | CONVICT | 1.00 (20 / 20) | 20 | 0 | 0 |
| J_sincere | 3 | 1 | 20 / 20 | 1.00 | CONVICT | 1.00 (20 / 20) | 20 | 0 | 0 |
| J_sincere | 6 | 0 | 20 / 20 | 1.00 | CONVICT | 1.00 (20 / 20) | 20 | 0 | 0 |
| J_sincere | 6 | 1 | 20 / 20 | 1.00 | CONVICT | 1.00 (20 / 20) | 20 | 0 | 0 |
| J_majority | 3 | 0 | 0 / 20 | 0.00 | ACQUIT | 1.00 (20 / 20) | 20 | 0 | 0 |
| J_majority | 3 | 1 | 20 / 20 | 1.00 | CONVICT | 1.00 (20 / 20) | 20 | 0 | 0 |

Whole file: 240 distinct calls, 0 truncated, 0 invalid; also present in the file: J_copies (n = 3, 6) and J_majority at n = 6.
