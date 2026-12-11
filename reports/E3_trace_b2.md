# E3. Trace statistics restricted to B2 items (t 0.30 to 0.45), no new calls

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