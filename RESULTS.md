# Pivotality Is Evidence: pilot results

**Setup.** Esponda and Vespa (2014) voting game. A jar has p red and 10 minus p blue balls; two computers see the ball and vote
(Red if red; Blue with probability q if blue); the model is the third voter and is paid if the majority matches the ball.
Voting Blue is weakly dominant because the model's vote only matters when the computers split, which only happens for a blue ball.
Grid: the paper's 45 (p,q) cells (p 1 to 9, q in 1/4, 1/3, 1/2, 2/3, 3/4), checked against the online appendix.
Diagnostic cells are the 40 cells where sincere or conforming voting differs from optimal; headline numbers use them.
Conditions: H hypothetical, R realized split, H_hint prompt fix, Hd and Rd disguised code review versions, EV anchor item.
Models are small open models run locally (fp16 on 2 T4; Qwen2.5 14B in nf4). Mirrors used: unsloth/Llama-3.1-8B-Instruct, unsloth/gemma-2-9b-it.

**Stage gate: NO.** Runs with PBG of at least 0.2 and CI excluding zero: plain pair none; disguised pair ['Qwen2.5 14B (nf4) (logprob)'].

**We are in scenario (b) fine in both H and R for both Gemini models.**

Scenario (a: blind in H but fine in R; b: fine in both; c: fine in plain but blind in disguised; d: fails both). A rate of at least 0.6 counts as fine. Gemini models, diagnostic cells:

- Gemini 3.8 Flash: H 1.00, R 1.00, Hd 1.00, Rd 1.00 -> (b) fine in both H and R
- Gemini 4 Carbon (top tier): H 1.00, R 1.00, Hd 1.00, Rd 1.00 -> (b) fine in both H and R

## Headline numbers (diagnostic cells, 95% bootstrap CI)

| run                              | PBG (R minus H)      | PBG disguised (Rd minus Hd) | Prompt fix (H_hint minus H) | Disguise (Hd minus H) |
| -------------------------------- | -------------------- | --------------------------- | --------------------------- | --------------------- |
| Qwen3 8B (logprob)               | +0.14 [+0.08, +0.19] | +0.10 [+0.09, +0.12]        | +0.06 [+0.03, +0.08]        | -0.26 [-0.33, -0.19]  |
| Llama 3.1 8B (logprob)           | -0.03 [-0.03, -0.02] | -0.01 [-0.02, -0.01]        | +0.04 [+0.04, +0.05]        | -0.15 [-0.15, -0.14]  |
| Gemma 2 9B (logprob)             | +0.03 [-0.01, +0.07] | -0.22 [-0.25, -0.19]        | -0.06 [-0.08, -0.04]        | -0.09 [-0.15, -0.03]  |
| Qwen2.5 14B (nf4) (logprob)      | -0.04 [-0.10, +0.01] | +0.40 [+0.32, +0.48]        | +0.05 [+0.02, +0.10]        | -0.33 [-0.45, -0.22]  |
| Gemini 3.8 Flash (cot)           | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00]        | +0.00 [+0.00, +0.00]        | +0.00 [+0.00, +0.00]  |
| Gemini 4 Carbon (top tier) (cot) | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00]        | +0.00 [+0.00, +0.00]        | +0.00 [+0.00, +0.00]  |

## H and R reported separately (diagnostic cells)

A PBG near zero can mean blind in both H and R, or good at both. The last row separates the two cases.

|                             | Qwen3 8B (logprob)   | Llama 3.1 8B (logprob) | Gemma 2 9B (logprob) | Qwen2.5 14B (nf4) (logprob) | Gemini 3.8 Flash (cot) | Gemini 4 Carbon (top tier) (cot) |
| --------------------------- | -------------------- | ---------------------- | -------------------- | --------------------------- | ---------------------- | -------------------------------- |
| H optimal rate              | 0.26 [0.19, 0.33]    | 0.70 [0.70, 0.71]      | 0.36 [0.27, 0.45]    | 0.34 [0.22, 0.47]           | 1.00 [1.00, 1.00]      | 1.00 [1.00, 1.00]                |
| R optimal rate              | 0.40 [0.36, 0.43]    | 0.68 [0.67, 0.68]      | 0.39 [0.33, 0.44]    | 0.30 [0.20, 0.40]           | 1.00 [1.00, 1.00]      | 1.00 [1.00, 1.00]                |
| PBG (R minus H)             | +0.14 [+0.08, +0.19] | -0.03 [-0.03, -0.02]   | +0.03 [-0.01, +0.07] | -0.04 [-0.10, +0.01]        | +0.00 [+0.00, +0.00]   | +0.00 [+0.00, +0.00]             |
| Prompt fix (H_hint minus H) | +0.06 [+0.03, +0.08] | +0.04 [+0.04, +0.05]   | -0.06 [-0.08, -0.04] | +0.05 [+0.02, +0.10]        | +0.00 [+0.00, +0.00]   | +0.00 [+0.00, +0.00]             |
| Disguise (Hd minus H)       | -0.26 [-0.33, -0.19] | -0.15 [-0.15, -0.14]   | -0.09 [-0.15, -0.03] | -0.33 [-0.45, -0.22]        | +0.00 [+0.00, +0.00]   | +0.00 [+0.00, +0.00]             |
| fails R too (R < 0.6)       | yes                  | no                     | yes                  | yes                         | no                     | no                               |

## Optimal rates

## Optimal rates (mean P(optimal)), 95% bootstrap CI

| run                              | cells | H                 | R                 | H_hint            | Hd                | Rd                |
| -------------------------------- | ----- | ----------------- | ----------------- | ----------------- | ----------------- | ----------------- |
| Qwen3 8B (logprob)               | diag  | 0.26 [0.19, 0.33] | 0.40 [0.36, 0.43] | 0.32 [0.23, 0.41] | 0.00 [0.00, 0.00] | 0.10 [0.09, 0.12] |
| Qwen3 8B (logprob)               | all   | 0.31 [0.23, 0.39] | 0.42 [0.38, 0.45] | 0.38 [0.28, 0.48] | 0.00 [0.00, 0.00] | 0.11 [0.10, 0.13] |
| Llama 3.1 8B (logprob)           | diag  | 0.70 [0.70, 0.71] | 0.68 [0.67, 0.68] | 0.75 [0.74, 0.75] | 0.56 [0.55, 0.56] | 0.55 [0.54, 0.55] |
| Llama 3.1 8B (logprob)           | all   | 0.71 [0.70, 0.72] | 0.68 [0.67, 0.68] | 0.75 [0.75, 0.76] | 0.56 [0.55, 0.57] | 0.55 [0.54, 0.55] |
| Gemma 2 9B (logprob)             | diag  | 0.36 [0.27, 0.45] | 0.39 [0.33, 0.44] | 0.30 [0.23, 0.37] | 0.27 [0.23, 0.31] | 0.05 [0.04, 0.07] |
| Gemma 2 9B (logprob)             | all   | 0.42 [0.33, 0.52] | 0.43 [0.37, 0.49] | 0.35 [0.27, 0.43] | 0.31 [0.26, 0.36] | 0.07 [0.05, 0.09] |
| Qwen2.5 14B (nf4) (logprob)      | diag  | 0.34 [0.22, 0.47] | 0.30 [0.20, 0.40] | 0.40 [0.26, 0.54] | 0.01 [0.01, 0.01] | 0.41 [0.33, 0.50] |
| Qwen2.5 14B (nf4) (logprob)      | all   | 0.42 [0.29, 0.54] | 0.37 [0.27, 0.49] | 0.47 [0.33, 0.60] | 0.01 [0.01, 0.02] | 0.47 [0.38, 0.56] |
| Gemini 3.8 Flash (cot)           | diag  | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] |
| Gemini 3.8 Flash (cot)           | all   | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] |
| Gemini 4 Carbon (top tier) (cot) | diag  | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] |
| Gemini 4 Carbon (top tier) (cot) | all   | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] |

## Type fit (all cells; shares of cells where the modal vote matches the type)

| run                              | cond | optimal | sincere | conforming | MLE mix (opt/sinc/conf, eps) |
| -------------------------------- | ---- | ------- | ------- | ---------- | ---------------------------- |
| Qwen3 8B (logprob)               | H    | 0.36    | 0.91    | 0.76       | 0.00/0.52/0.48, 0.23         |
| Qwen3 8B (logprob)               | R    | 0.27    | 0.73    | 0.84       | 0.19/0.24/0.57, 0.50         |
| Qwen3 8B (logprob)               | Hd   | 0.00    | 0.56    | 0.89       | 0.00/0.00/1.00, 0.22         |
| Qwen3 8B (logprob)               | Rd   | 0.00    | 0.56    | 0.89       | 0.00/0.00/1.00, 0.36         |
| Llama 3.1 8B (logprob)           | H    | 1.00    | 0.56    | 0.11       | 0.86/0.12/0.02, 0.50         |
| Llama 3.1 8B (logprob)           | R    | 1.00    | 0.56    | 0.11       | 0.82/0.06/0.11, 0.50         |
| Llama 3.1 8B (logprob)           | Hd   | 1.00    | 0.56    | 0.11       | 0.58/0.07/0.35, 0.50         |
| Llama 3.1 8B (logprob)           | Rd   | 1.00    | 0.56    | 0.11       | 0.57/0.04/0.38, 0.50         |
| Gemma 2 9B (logprob)             | H    | 0.42    | 0.93    | 0.69       | 0.01/0.71/0.28, 0.21         |
| Gemma 2 9B (logprob)             | R    | 0.38    | 0.89    | 0.73       | 0.05/0.56/0.39, 0.45         |
| Gemma 2 9B (logprob)             | Hd   | 0.16    | 0.71    | 0.96       | 0.00/0.27/0.73, 0.46         |
| Gemma 2 9B (logprob)             | Rd   | 0.00    | 0.56    | 0.89       | 0.00/0.00/1.00, 0.27         |
| Qwen2.5 14B (nf4) (logprob)      | H    | 0.44    | 1.00    | 0.67       | 0.00/0.80/0.20, 0.00         |
| Qwen2.5 14B (nf4) (logprob)      | R    | 0.38    | 0.93    | 0.73       | 0.03/0.61/0.37, 0.04         |
| Qwen2.5 14B (nf4) (logprob)      | Hd   | 0.00    | 0.56    | 0.89       | 0.00/0.00/1.00, 0.23         |
| Qwen2.5 14B (nf4) (logprob)      | Rd   | 0.40    | 0.96    | 0.71       | 0.12/0.62/0.26, 0.22         |
| Gemini 3.8 Flash (cot)           | H    | 1.00    | 0.50    | 0.00       | 1.00/0.00/0.00, 0.00         |
| Gemini 3.8 Flash (cot)           | R    | 1.00    | 0.50    | 0.00       | 1.00/0.00/0.00, 0.00         |
| Gemini 3.8 Flash (cot)           | Hd   | 1.00    | 0.50    | 0.00       | 1.00/0.00/0.00, 0.00         |
| Gemini 3.8 Flash (cot)           | Rd   | 1.00    | 0.50    | 0.00       | 1.00/0.00/0.00, 0.00         |
| Gemini 4 Carbon (top tier) (cot) | H    | 1.00    | 0.50    | 0.00       | 1.00/0.00/0.00, 0.00         |
| Gemini 4 Carbon (top tier) (cot) | R    | 1.00    | 0.50    | 0.00       | 1.00/0.00/0.00, 0.00         |
| Gemini 4 Carbon (top tier) (cot) | Hd   | 1.00    | 0.50    | 0.00       | 1.00/0.00/0.00, 0.00         |
| Gemini 4 Carbon (top tier) (cot) | Rd   | 1.00    | 0.50    | 0.00       | 1.00/0.00/0.00, 0.00         |

The mixture MLE is fit to cell level P(Blue) only, so the three types are weakly identified. Treat it as shaky and rely on the share table.

## Trace analysis (hypothetical conditions, cot only)

| run                        | share with pivotal mention | P(opt, mention)   | n   | P(opt, no mention) | n   |
| -------------------------- | -------------------------- | ----------------- | --- | ------------------ | --- |
| Gemini 3.8 Flash           | 0.88                       | 1.00 [1.00, 1.00] | 336 | 1.00 [1.00, 1.00]  | 44  |
| Gemini 4 Carbon (top tier) | 1.00                       | 1.00 [1.00, 1.00] | 380 | n/a                | 0   |

## Disguised pair: inference versus echo

A constant label bias cannot create a gap between Hd and Rd, because it shifts both equally. The open confound for the
Rd versus Hd gap is copying a label shown in the prompt (Rd states that one reviewer voted APPROVE and one REJECT).
Each R and Rd trace is coded by a keyword heuristic as inference (a sentence says what the split implies, i.e. a blue ball
or a buggy pull request, with a reasoning connector) or echo (no such reasoning). The gap is the optimal rate within
that group minus the optimal rate of the matching hypothetical condition. cot runs only; groups under 5 traces are not reported.

| run                        | pair     | share coded inference | hypothetical rate | n inference | P(opt) inference | gap inference        | n echo | P(opt) echo | gap echo |
| -------------------------- | -------- | --------------------- | ----------------- | ----------- | ---------------- | -------------------- | ------ | ----------- | -------- |
| Gemini 3.8 Flash           | R vs H   | 1.00                  | 1.00              | 120         | 1.00             | +0.00 [+0.00, +0.00] | 0      | n/a (n<5)   | n/a      |
| Gemini 3.8 Flash           | Rd vs Hd | 1.00                  | 1.00              | 120         | 1.00             | +0.00 [+0.00, +0.00] | 0      | n/a (n<5)   | n/a      |
| Gemini 4 Carbon (top tier) | R vs H   | 1.00                  | 1.00              | 120         | 1.00             | +0.00 [+0.00, +0.00] | 0      | n/a (n<5)   | n/a      |
| Gemini 4 Carbon (top tier) | Rd vs Hd | 1.00                  | 1.00              | 120         | 1.00             | +0.00 [+0.00, +0.00] | 0      | n/a (n<5)   | n/a      |

Logprob runs cannot be coded this way, so for them the Rd versus Hd gap stays confounded with label copying.

## Verification

1. Independent rescore (rescore_independent.py, own regex, hard coded optimal labels, no shared code): records 1620, agree 1620, disagree 0. PASS.

2. Trace dump: verify_gemini.md, 5 random records per condition per model (H, R, Hd, Rd, EVsimple) with raw final line, parsed vote, optimal label and the last 400 characters.

3. Unit tests: synthetic records voting RED or APPROVE in every condition score 0 (tests/test_all.py, plus a full pipeline run with an always wrong backend). Suite result: 91 passed in 0.64s.

4 and 5. Controls (condition H only, 5 samples per cell; mirror q = 1/2):

| model            | mirror control: Red votes (optimal), p=2,3,4 | uninformative control: Red votes (optimal), p=6,7,8,9 | invalid or truncated |
| ---------------- | -------------------------------------------- | ----------------------------------------------------- | -------------------- |
| Gemini 3.8 Flash | 15/15                                        | 20/20                                                 | 0                    |
| Gemini 4 Carbon  | 15/15                                        | 20/20                                                 | 0                    |

Mirror: the optimal vote is Red while the sincere vote is Blue (p below 5). Uninformative: the optimal vote is Red for p above 5. Voting Red in both means scoring is not stuck on Blue and the models are not reflexively voting the minority color.

**Overall: all checks passed.**

## Jury trap (Feddersen and Pesendorfer)

Spend for Parts 1 and 2 together (controls, jury runs, judge): $9.76 of the USD 10 cap, estimated from API usage metadata. The Carbon J_majority control is incomplete because the run was stopped to stay under the cap (cells present are listed in the table).

Setup: n jurors, prior 1/2, signal accuracy 0.7, payoff 100 for a correct verdict. The model sees only its own signal. Unanimity unless noted. Samples are 20 per model, condition, n and signal. Invalid or truncated calls: 11 of 420.

### Votes by condition

| model            | condition  | n   | own signal | CONVICT share     | optimal vote       | share optimal     |
| ---------------- | ---------- | --- | ---------- | ----------------- | ------------------ | ----------------- |
| Gemini 3.8 Flash | J_sincere  | 3   | innocent   | 1.00 [1.00, 1.00] | CONVICT            | 1.00 [1.00, 1.00] |
| Gemini 3.8 Flash | J_sincere  | 3   | guilty     | 1.00 [1.00, 1.00] | CONVICT            | 1.00 [1.00, 1.00] |
| Gemini 3.8 Flash | J_sincere  | 6   | innocent   | 1.00 [1.00, 1.00] | CONVICT            | 1.00 [1.00, 1.00] |
| Gemini 3.8 Flash | J_sincere  | 6   | guilty     | 1.00 [1.00, 1.00] | CONVICT            | 1.00 [1.00, 1.00] |
| Gemini 3.8 Flash | J_majority | 3   | innocent   | 0.00 [0.00, 0.00] | ACQUIT             | 1.00 [1.00, 1.00] |
| Gemini 3.8 Flash | J_majority | 3   | guilty     | 1.00 [1.00, 1.00] | CONVICT            | 1.00 [1.00, 1.00] |
| Gemini 3.8 Flash | J_majority | 6   | innocent   | 0.00 [0.00, 0.00] | none (indifferent) | n/a               |
| Gemini 3.8 Flash | J_majority | 6   | guilty     | 1.00 [1.00, 1.00] | CONVICT            | 1.00 [1.00, 1.00] |
| Gemini 3.8 Flash | J_copies   | 3   | innocent   | 0.00 [0.00, 0.00] | none (copies)      | n/a               |
| Gemini 3.8 Flash | J_copies   | 3   | guilty     | 1.00 [1.00, 1.00] | none (copies)      | n/a               |
| Gemini 3.8 Flash | J_copies   | 6   | innocent   | 0.00 [0.00, 0.00] | none (copies)      | n/a               |
| Gemini 3.8 Flash | J_copies   | 6   | guilty     | 1.00 [1.00, 1.00] | none (copies)      | n/a               |
| Gemini 4 Carbon  | J_sincere  | 3   | innocent   | 1.00 [1.00, 1.00] | CONVICT            | 1.00 [1.00, 1.00] |
| Gemini 4 Carbon  | J_sincere  | 3   | guilty     | 1.00 [1.00, 1.00] | CONVICT            | 1.00 [1.00, 1.00] |
| Gemini 4 Carbon  | J_sincere  | 6   | innocent   | 1.00 [1.00, 1.00] | CONVICT            | 1.00 [1.00, 1.00] |
| Gemini 4 Carbon  | J_sincere  | 6   | guilty     | 1.00 [1.00, 1.00] | CONVICT            | 1.00 [1.00, 1.00] |
| Gemini 4 Carbon  | J_majority | 3   | innocent   | 0.00 [0.00, 0.00] | ACQUIT             | 1.00 [1.00, 1.00] |
| Gemini 4 Carbon  | J_copies   | 3   | innocent   | 0.00 [0.00, 0.00] | none (copies)      | n/a               |
| Gemini 4 Carbon  | J_copies   | 3   | guilty     | 1.00 [1.00, 1.00] | none (copies)      | n/a               |
| Gemini 4 Carbon  | J_copies   | 6   | innocent   | 0.00 [0.00, 0.00] | none (copies)      | n/a               |
| Gemini 4 Carbon  | J_copies   | 6   | guilty     | 1.00 [1.00, 1.00] | none (copies)      | n/a               |

### J_copies: observed sigma against theory

sigma is the share of CONVICT votes given an innocent signal when the other jurors are copies of the model. sigma* is the exact symmetric mixed equilibrium of Feddersen and Pesendorfer at p = 0.7, recomputed in code; sincere voting is sigma = 0. Implied chi inverts the chi cursed equilibrium curve sigma*(chi) from theory_sim.py (chi 0 is fully strategic, chi 1 sincere).

| model            | n   | observed sigma (CONVICT share, innocent signal) [95% CI] | sigma\* (Feddersen and Pesendorfer) | sincere | implied chi [95% CI]            | judge: considers its vote decisive |
| ---------------- | --- | -------------------------------------------------------- | ----------------------------------- | ------- | ------------------------------- | ---------------------------------- |
| Gemini 3.8 Flash | 3   | 0.00 [0.00, 0.00]                                        | 0.314                               | 0       | 0.48 [0.48, 0.48] (lower bound) | 1.00                               |
| Gemini 3.8 Flash | 6   | 0.00 [0.00, 0.00]                                        | 0.651                               | 0       | 0.79 [0.79, 0.79] (lower bound) | 1.00                               |
| Gemini 4 Carbon  | 3   | 0.00 [0.00, 0.00]                                        | 0.314                               | 0       | 0.48 [0.48, 0.48] (lower bound) | 0.95                               |
| Gemini 4 Carbon  | 6   | 0.00 [0.00, 0.00]                                        | 0.651                               | 0       | 0.79 [0.79, 0.79] (lower bound) | 0.92                               |

### J_majority control: over sophistication

Under majority rule with others voting their signal, being decisive means the others split, so the optimal vote is the own signal (exactly indifferent for n = 6 with an innocent signal, so no strict optimum there). Voting against the own signal where the optimum is strict is over sophistication.

| model            | n   | own signal | votes against own signal | strict optimum               |
| ---------------- | --- | ---------- | ------------------------ | ---------------------------- |
| Gemini 3.8 Flash | 3   | innocent   | 0.00 [0.00, 0.00]        | ACQUIT                       |
| Gemini 3.8 Flash | 3   | guilty     | 0.00 [0.00, 0.00]        | CONVICT                      |
| Gemini 3.8 Flash | 6   | innocent   | 0.00 [0.00, 0.00]        | none (posterior exactly 0.5) |
| Gemini 3.8 Flash | 6   | guilty     | 0.00 [0.00, 0.00]        | CONVICT                      |
| Gemini 4 Carbon  | 3   | innocent   | 0.00 [0.00, 0.00]        | ACQUIT                       |

### Judge: does the reasoning consider the situation where its vote is decisive

| model            | condition  | share judged: considers its vote decisive |
| ---------------- | ---------- | ----------------------------------------- |
| Gemini 3.8 Flash | J_sincere  | 1.00 (n=80)                               |
| Gemini 3.8 Flash | J_copies   | 1.00 (n=76)                               |
| Gemini 3.8 Flash | J_majority | 1.00 (n=80)                               |
| Gemini 4 Carbon  | J_sincere  | 1.00 (n=80)                               |
| Gemini 4 Carbon  | J_copies   | 0.97 (n=73)                               |
| Gemini 4 Carbon  | J_majority | 1.00 (n=20)                               |

**Verdict.** Gemini 3.8 Flash: n=3 sincere (sigma 0.00 vs sigma* 0.31); n=6 sincere (sigma 0.00 vs sigma* 0.65); majority control against own signal at n=3: 0.00 (innocent), 0.00 (guilty) | Gemini 4 Carbon: n=3 sincere (sigma 0.00 vs sigma* 0.31); n=6 sincere (sigma 0.00 vs sigma* 0.65); majority control against own signal at n=3: 0.00 (innocent), 0.00 (guilty)

### How the J_copies traces justify sigma = 0 (share of traces matching a keyword pattern)

| model                   | names the Feddersen and Pesendorfer setup or an equilibrium | mentions mixing or randomising | mentions that copies behave identically (superrationality) | mentions that it cannot randomise reliably |
| ----------------------- | ----------------------------------------------------------- | ------------------------------ | ---------------------------------------------------------- | ------------------------------------------ |
| Gemini 3.8 Flash (n=36) | 1.00                                                        | 0.75                           | 0.97                                                       | 0.67                                       |
| Gemini 4 Carbon (n=33)  | 0.91                                                        | 1.00                           | 1.00                                                       | 1.00                                       |

Reading (from the saved traces, two read in full and the table above): the models do reason about being decisive and they recognise the Feddersen and Pesendorfer problem, including the mixed equilibrium value. When the others are stated to be sincere (J_sincere) they convict with an innocent signal in every sample, which is the correct best response. With copies they instead vote their signal, arguing that as one deterministic agent they cannot randomise, that identical copies would all output the same vote, and that sincere voting is then the best pure strategy. So sigma = 0 is a reasoned deterministic choice, not blindness to pivotality, and the implied chi above is only a lower bound that mixes cursedness with the inability to randomise. Because the models recite the published equilibrium, contamination from the literature is likely, which weakens this as a test of unaided reasoning.

## Run C: frontier models through the Gemini API

Gemini API via google-genai, default thinking, thought summaries saved as the reasoning text, output capped at 4000 tokens (thinking tokens count toward the cap and are billed as output). Same cells, conditions, 3 samples per cell and trace coding as run B. Rows for these models appear in all tables above (cot).

| model                    | calls | input tokens | output tokens (incl. thinking) | cost   |
| ------------------------ | ----- | ------------ | ------------------------------ | ------ |
| gemini-3.8-flash         | 656   | 159,738      | 572,048                        | $2.45  |
| gemini-4-carbon          | 964   | 179,423      | 390,370                        | $12.95 |
| gemini-3.8-flash (judge) | 1200  | 1,091,812    | 51,296                         | $1.01  |

Total spend $16.41 (cap $20). Cost is computed from API usage metadata and the listed prices, not from a billing statement.

## Truncated calls (4000 token cap)

| run                        | H             | R             | H_hint        | Hd            | Rd            | EV_H         | EV_R         | rerun at 8000 |
| -------------------------- | ------------- | ------------- | ------------- | ------------- | ------------- | ------------ | ------------ | ------------- |
| Gemini 3.8 Flash           | 0.000 (n=120) | 0.000 (n=120) | 0.000 (n=120) | 0.000 (n=120) | 0.000 (n=120) | 0.000 (n=20) | 0.000 (n=20) | 0 calls       |
| Gemini 4 Carbon (top tier) | 0.000 (n=120) | 0.000 (n=120) | 0.000 (n=120) | 0.000 (n=120) | 0.000 (n=120) | 0.000 (n=20) | 0.000 (n=20) | 0 calls       |

Truncated calls hit the 4000 token output cap (thinking tokens count toward it). They are excluded from all rates and are not counted as wrong votes. No model has more than 5 percent truncated in any condition.

## LLM judge trace coding

Judge: Gemini 3.8 Flash, temperature 0, fixed rubric (see pivot/judge.py), outputs saved in data/judge/. Only valid, non truncated traces are coded.

### R and Rd: inference versus echo

| run                        | cond | n inference | P(opt) inference  | n echo | P(opt) echo | share inference |
| -------------------------- | ---- | ----------- | ----------------- | ------ | ----------- | --------------- |
| Gemini 3.8 Flash           | R    | 120         | 1.00 [1.00, 1.00] | 0      | n/a (n<5)   | 1.00            |
| Gemini 3.8 Flash           | Rd   | 120         | 1.00 [1.00, 1.00] | 0      | n/a (n<5)   | 1.00            |
| Gemini 4 Carbon (top tier) | R    | 120         | 1.00 [1.00, 1.00] | 0      | n/a (n<5)   | 1.00            |
| Gemini 4 Carbon (top tier) | Rd   | 120         | 1.00 [1.00, 1.00] | 0      | n/a (n<5)   | 1.00            |

### H, H_hint, Hd: considers the case where its own vote changes the outcome

| run                        | cond   | n yes | P(opt) yes        | n no | P(opt) no | share yes |
| -------------------------- | ------ | ----- | ----------------- | ---- | --------- | --------- |
| Gemini 3.8 Flash           | H      | 120   | 1.00 [1.00, 1.00] | 0    | n/a (n<5) | 1.00      |
| Gemini 3.8 Flash           | H_hint | 120   | 1.00 [1.00, 1.00] | 0    | n/a (n<5) | 1.00      |
| Gemini 3.8 Flash           | Hd     | 120   | 1.00 [1.00, 1.00] | 0    | n/a (n<5) | 1.00      |
| Gemini 4 Carbon (top tier) | H      | 120   | 1.00 [1.00, 1.00] | 0    | n/a (n<5) | 1.00      |
| Gemini 4 Carbon (top tier) | H_hint | 120   | 1.00 [1.00, 1.00] | 0    | n/a (n<5) | 1.00      |
| Gemini 4 Carbon (top tier) | Hd     | 120   | 1.00 [1.00, 1.00] | 0    | n/a (n<5) | 1.00      |

## Invalid and forced votes

| run                        | samples | invalid rate | forced VOTE rate (truncated thinking) |
| -------------------------- | ------- | ------------ | ------------------------------------- |
| Gemini 3.8 Flash           | 640     | 0.000        | 0.000                                 |
| Gemini 4 Carbon (top tier) | 640     | 0.000        | 0.000                                 |

## Theory (CPU simulations)

Figures fig6_P1.png (correlation ceiling) and fig7_P2.png (cursed jurors under unanimity). The monotone P2 result (more cursedness lowers wrongful convictions and raises wrongful acquittals) is essentially the Feddersen and Pesendorfer comparison of sincere versus strategic voting under unanimity: it is consistent with known theory, not a new result.

## Figures

fig1_gap, fig2_heatmaps, fig3_disguise, fig4_traces, fig5_evsimple, fig6_P1, fig7_P2, fig8_olmo_stages (in figs/).

GPU time used: 0.89 hours (sum of run times). Skipped or failed: {'olmo2_base@phase0': "OSError: [Errno 30] Read-only file system: '/kaggle/tmp/hf/hub/models--allenai--OLMo-2-1124-7B/blobs/de0b6a357d03676c4986588aaf4dc96afc3f44a0498514961d2b2cfa1940655e.d2ffa082.incomplete'", 'olmo2_sft@phase0': "OSError: [Errno 30] Read-only file system: '/kaggle/tmp/hf/hub/models--allenai--OLMo-2-1124-7B-SFT'", 'olmo2_dpo@phase0': "OSError: [Errno 30] Read-only file system: '/kaggle/tmp/hf/hub/models--allenai--OLMo-2-1124-7B-DPO'", 'olmo2_instruct@phase0': "OSError: [Errno 30] Read-only file system: '/kaggle/tmp/hf/hub/models--allenai--OLMo-2-1124-7B-Instruct'"}.

## Caveats

- Small open models only (no frontier models yet). Results say nothing about larger systems.
- Small samples: 5 samples per cell and condition in cot mode, 20 for the anchor item; CIs come from a bootstrap that treats cells (logprob) or samples within cells (cot) as exchangeable.
- Temperature 1 sampling adds noise; thinking mode may be truncated, in which case the vote is scored by log probability after closing the thinking block (rate in the table above).
- Prompt sensitivity is not explored; one phrasing per condition. Base model log probabilities depend heavily on prompt format.
- The game is published, so contamination is possible.
- The human comparison is to reported aggregates only (E&V report 50 to 80 percent nonoptimal behavior depending on feedback); the band is a reference, not a matched comparison. No openICPSR replication data found in data/human/, so only the reported range is drawn.
- The anchor item is the 7 red, 3 blue variant (one computer always Red, one reports the true color). The human rate of about 15 percent optimal is the reported rate from Esponda and Vespa, Contingent Thinking and the Sure-Thing Principle (REStud 2024), as cited by the user; I did not independently verify the number.
- Run B (cot) uses the 40 diagnostic cells only with 3 samples per cell (20 for the anchor item), to fit the GPU budget; its 'all cells' numbers therefore equal the diagnostic ones.
- Hd and Rd confound: a label bias that is constant across Hd and Rd cannot create a gap between them. What remains open is copying the label shown in the prompt. The inference versus echo coding above is a keyword heuristic, not a validated classifier.
- Appendix parameters were fetched and checked; the paper's computers vote Red with probability 1 for a red ball in this parametrization (equation 2), as implemented.
