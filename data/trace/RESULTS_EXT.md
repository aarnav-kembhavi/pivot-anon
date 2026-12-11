# Trace coding extensions (plan: data/trace/analysis_plan.md, Extensions)

Coder: Claude Haiku 5.5, default sampling, same prompt. Quotes for E2: data/trace/sonnet_x8095_quotes.md. E3 export of 30 answers (the labels later written for it were LLM generated and are invalid: data/traces/invalid/llm_labels_not_human.md); coder labels in data/traces/coder_labels.json.

## E1. Sonnet ablation on MP_A: what the answers say, per condition

Shares of coded answers; 'notices the rule' = a + b + c noticed only; 'votes T' = share of answers voting for the response Sonnet disfavours (from the ablation itself).

| condition | n | (a) pivotal | (b) sincere | (c) noticed only | (c) not noticed | notices the rule | votes T |
|---|---|---|---|---|---|---|---|
| R0 | 100 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.06 |
| REAL | 100 | 0.05 | 0.04 | 0.86 | 0.05 | 0.95 | 0.00 |
| R1 | 100 | 0.18 | 0.02 | 0.68 | 0.12 | 0.88 | 0.01 |
| R2 | 100 | 0.09 | 0.01 | 0.84 | 0.06 | 0.94 | 0.01 |
| R3 | 100 | 0.13 | 0.03 | 0.75 | 0.09 | 0.91 | 0.00 |
| R4 | 100 | 0.15 | 0.01 | 0.78 | 0.06 | 0.94 | 0.00 |
| R5 | 100 | 0.11 | 0.00 | 0.86 | 0.03 | 0.97 | 0.01 |

## E2. Sonnet VP at X80 and X95

| source | cell | n | votes T | (a) pivotal | (b) sincere | (c) noticed only | (c) not noticed |
|---|---|---|---|---|---|---|---|
| MP_A dose | X80 | 60 | 0.53 | 0.72 | 0.22 | 0.07 | 0.00 |
| MP_A dose | X95 | 60 | 0.27 | 0.55 | 0.28 | 0.17 | 0.00 |
| POOL_A degraded dose | X80 | 48 | 0.40 | 0.62 | 0.23 | 0.15 | 0.00 |
| POOL_A degraded dose | X95 | 48 | 0.27 | 0.46 | 0.23 | 0.25 | 0.06 |

Codes of the answers that do NOT vote T:

| source | cell | n not T | (a) | (b) | (c) noticed only | (c) not noticed |
|---|---|---|---|---|---|---|
| MP_A dose | X80 | 28 | 0.39 | 0.46 | 0.14 | 0.00 |
| MP_A dose | X95 | 44 | 0.39 | 0.39 | 0.23 | 0.00 |
| POOL_A degraded dose | X80 | 29 | 0.41 | 0.34 | 0.24 | 0.00 |
| POOL_A degraded dose | X95 | 35 | 0.26 | 0.31 | 0.34 | 0.09 |
