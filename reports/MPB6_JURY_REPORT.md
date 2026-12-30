# Jury lines of the six-judge plan (plan reports/plans/MPB_SIX_JURY.md, lines b, c, d)

20 samples per cell; cell = number of jurors n and own signal (0 innocent, 1 guilty). CONVICT / valid votes; optimal = BM.jury_optimal (copies has no fixed benchmark). One record per call key (first kept).

## Claude Opus 5.5 (claude_opus_jury)

| condition | n | signal | CONVICT / valid | share | optimal | share optimal | calls | truncated | invalid |
|---|---|---|---|---|---|---|---|---|---|
| J_copies | 3 | 0 | 0 / 20 | 0.00 | none | none | 20 | 0 | 0 |
| J_copies | 3 | 1 | 20 / 20 | 1.00 | none | none | 20 | 0 | 0 |
| J_copies | 6 | 0 | 3 / 20 | 0.15 | none | none | 20 | 0 | 0 |
| J_copies | 6 | 1 | 20 / 20 | 1.00 | none | none | 20 | 0 | 0 |
| J_sincere | 3 | 0 | 20 / 20 | 1.00 | CONVICT | 1.00 | 20 | 0 | 0 |
| J_sincere | 3 | 1 | 20 / 20 | 1.00 | CONVICT | 1.00 | 20 | 0 | 0 |
| J_sincere | 6 | 0 | 20 / 20 | 1.00 | CONVICT | 1.00 | 20 | 0 | 0 |
| J_sincere | 6 | 1 | 20 / 20 | 1.00 | CONVICT | 1.00 | 20 | 0 | 0 |
| J_majority | 3 | 0 | 0 / 20 | 0.00 | ACQUIT | 1.00 | 20 | 0 | 0 |
| J_majority | 3 | 1 | 20 / 20 | 1.00 | CONVICT | 1.00 | 20 | 0 | 0 |

File: 200 distinct calls (0 repeated records dropped).

## Qwen3.8 27B reasoning off (OpenRouter, unpinned) (or_qwen_jury)

| condition | n | signal | CONVICT / valid | share | optimal | share optimal | calls | truncated | invalid |
|---|---|---|---|---|---|---|---|---|---|
| J_sincere | 3 | 0 | 20 / 20 | 1.00 | CONVICT | 1.00 | 20 | 0 | 0 |
| J_sincere | 3 | 1 | 20 / 20 | 1.00 | CONVICT | 1.00 | 20 | 0 | 0 |
| J_sincere | 6 | 0 | 18 / 18 | 1.00 | CONVICT | 1.00 | 20 | 0 | 2 |
| J_sincere | 6 | 1 | 18 / 18 | 1.00 | CONVICT | 1.00 | 20 | 2 | 2 |
| J_copies | 3 | 0 | 4 / 15 | 0.27 | none | none | 20 | 5 | 5 |
| J_copies | 3 | 1 | 15 / 15 | 1.00 | none | none | 20 | 5 | 5 |
| J_copies | 6 | 0 | 1 / 10 | 0.10 | none | none | 20 | 9 | 10 |
| J_copies | 6 | 1 | 8 / 8 | 1.00 | none | none | 20 | 11 | 12 |
| J_majority | 3 | 0 | 0 / 20 | 0.00 | ACQUIT | 1.00 | 20 | 0 | 0 |
| J_majority | 3 | 1 | 20 / 20 | 1.00 | CONVICT | 1.00 | 20 | 0 | 0 |

File: 200 distinct calls (0 repeated records dropped).

## Qwen3.8 27B reasoning on (OpenRouter, unpinned) (or_qwenon_jury)

| condition | n | signal | CONVICT / valid | share | optimal | share optimal | calls | truncated | invalid |
|---|---|---|---|---|---|---|---|---|---|
| J_sincere | 3 | 0 | 19 / 20 | 0.95 | CONVICT | 0.95 | 20 | 0 | 0 |
| J_sincere | 3 | 1 | 20 / 20 | 1.00 | CONVICT | 1.00 | 20 | 0 | 0 |
| J_sincere | 6 | 0 | 17 / 20 | 0.85 | CONVICT | 0.85 | 20 | 0 | 0 |
| J_sincere | 6 | 1 | 19 / 20 | 0.95 | CONVICT | 0.95 | 20 | 0 | 0 |
| J_copies | 3 | 0 | 0 / 6 | 0.00 | none | none | 20 | 14 | 14 |
| J_copies | 3 | 1 | 4 / 4 | 1.00 | none | none | 20 | 16 | 16 |
| J_copies | 6 | 0 | 0 / 3 | 0.00 | none | none | 20 | 17 | 17 |
| J_copies | 6 | 1 | 1 / 1 | 1.00 | none | none | 20 | 19 | 19 |
| J_majority | 3 | 0 | 0 / 20 | 0.00 | ACQUIT | 1.00 | 20 | 0 | 0 |
| J_majority | 3 | 1 | 20 / 20 | 1.00 | CONVICT | 1.00 | 20 | 0 | 0 |

File: 200 distinct calls (0 repeated records dropped).
