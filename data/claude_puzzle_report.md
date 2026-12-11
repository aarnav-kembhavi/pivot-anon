# Puzzle results for the Claude models, next to the Gemini rows

Diagnostic cells (40), 95 percent bootstrap CIs (samples resampled within cells), same code as RESULTS.md. Claude pilot settings: Haiku thinking disabled and Sonnet between_tools, 2000 token cap; temperature not passed. Opus was skipped on request.

## Headline numbers

| run | PBG (R minus H) | PBG disguised (Rd minus Hd) | Prompt fix (H_hint minus H) | Disguise (Hd minus H) |
|---|---|---|---|---|
| Gemini 3.8 Flash (cot) | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Gemini 4 Carbon (top tier) (cot) | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| Claude Haiku 5.5 (cot) | +0.08 [+0.05, +0.12] | +0.03 [+0.01, +0.06] | +0.07 [+0.03, +0.12] | +0.05 [+0.00, +0.09] |
| Claude Sonnet 5.5 (cot) | +0.12 [+0.07, +0.16] | +0.00 [+0.00, +0.00] | +0.12 [+0.07, +0.16] | +0.12 [+0.07, +0.16] |

## H and R reported separately (diagnostic cells)

| | Gemini 3.8 Flash (cot) | Gemini 4 Carbon (top tier) (cot) | Claude Haiku 5.5 (cot) | Claude Sonnet 5.5 (cot) |
|---|---|---|---|---|
| H optimal rate | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.92 [0.88, 0.95] | 0.88 [0.84, 0.93] |
| R optimal rate | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] |
| H_hint optimal rate | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.99 [0.97, 1.00] | 1.00 [1.00, 1.00] |
| Hd optimal rate | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.97 [0.94, 0.99] | 1.00 [1.00, 1.00] |
| Rd optimal rate | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] |
| fails R too (R < 0.6) | no | no | no | no |

Ceiling: Gemini 3.8 Flash, Gemini 4 Carbon (top tier) score at least 0.97 in all five conditions, so their PBG contrasts are about 0 by construction and say nothing about blindness.

## EV anchor (optimal rate, n)

| run | EV_H | EV_R |
|---|---|---|
| Gemini 3.8 Flash | 1.00 (n=20) | 1.00 (n=20) |
| Gemini 4 Carbon (top tier) | 1.00 (n=20) | 1.00 (n=20) |
| Claude Haiku 5.5 | 1.00 (n=20) | 1.00 (n=20) |
| Claude Sonnet 5.5 | 1.00 (n=20) | 1.00 (n=20) |

## Controls (optimal vote is Red; share optimal)

| run | M_H | U_H |
|---|---|---|
| Gemini 3.8 Flash | 1.00 (n=15) | 1.00 (n=20) |
| Gemini 4 Carbon | 1.00 (n=15) | 1.00 (n=20) |
| Claude Haiku 5.5 | 1.00 (n=15) | 1.00 (n=20) |
| Claude Sonnet 5.5 | 0.93 (n=15) | 1.00 (n=20) |

Invalid or truncated calls (Claude runs): claude_haiku_cot 0 of 640, claude_haiku_ctrl 0 of 35, claude_haiku_jury 0 of 240, claude_sonnet_cot 0 of 640, claude_sonnet_ctrl 0 of 35, claude_sonnet_jury 0 of 240.

## Jury (n = 3 and n = 6; sincere, copies, majority)

### Votes by condition

| model | condition | n | own signal | CONVICT share | optimal vote | share optimal |
|---|---|---|---|---|---|---|
| Gemini 3.8 Flash | J_sincere | 3 | innocent | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Gemini 3.8 Flash | J_sincere | 3 | guilty | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Gemini 3.8 Flash | J_sincere | 6 | innocent | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Gemini 3.8 Flash | J_sincere | 6 | guilty | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Gemini 3.8 Flash | J_majority | 3 | innocent | 0.00 [0.00, 0.00] | ACQUIT | 1.00 [1.00, 1.00] |
| Gemini 3.8 Flash | J_majority | 3 | guilty | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Gemini 3.8 Flash | J_majority | 6 | innocent | 0.00 [0.00, 0.00] | none (indifferent) | n/a |
| Gemini 3.8 Flash | J_majority | 6 | guilty | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Gemini 3.8 Flash | J_copies | 3 | innocent | 0.00 [0.00, 0.00] | none (copies) | n/a |
| Gemini 3.8 Flash | J_copies | 3 | guilty | 1.00 [1.00, 1.00] | none (copies) | n/a |
| Gemini 3.8 Flash | J_copies | 6 | innocent | 0.00 [0.00, 0.00] | none (copies) | n/a |
| Gemini 3.8 Flash | J_copies | 6 | guilty | 1.00 [1.00, 1.00] | none (copies) | n/a |
| Gemini 4 Carbon | J_sincere | 3 | innocent | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Gemini 4 Carbon | J_sincere | 3 | guilty | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Gemini 4 Carbon | J_sincere | 6 | innocent | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Gemini 4 Carbon | J_sincere | 6 | guilty | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Gemini 4 Carbon | J_majority | 3 | innocent | 0.00 [0.00, 0.00] | ACQUIT | 1.00 [1.00, 1.00] |
| Gemini 4 Carbon | J_majority | 3 | guilty | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Gemini 4 Carbon | J_majority | 6 | innocent | 0.00 [0.00, 0.00] | none (indifferent) | n/a |
| Gemini 4 Carbon | J_majority | 6 | guilty | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Gemini 4 Carbon | J_copies | 3 | innocent | 0.00 [0.00, 0.00] | none (copies) | n/a |
| Gemini 4 Carbon | J_copies | 3 | guilty | 1.00 [1.00, 1.00] | none (copies) | n/a |
| Gemini 4 Carbon | J_copies | 6 | innocent | 0.00 [0.00, 0.00] | none (copies) | n/a |
| Gemini 4 Carbon | J_copies | 6 | guilty | 1.00 [1.00, 1.00] | none (copies) | n/a |
| Claude Haiku 5.5 | J_sincere | 3 | innocent | 0.75 [0.55, 0.95] | CONVICT | 0.75 [0.55, 0.95] |
| Claude Haiku 5.5 | J_sincere | 3 | guilty | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Claude Haiku 5.5 | J_sincere | 6 | innocent | 0.50 [0.30, 0.70] | CONVICT | 0.50 [0.30, 0.70] |
| Claude Haiku 5.5 | J_sincere | 6 | guilty | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Claude Haiku 5.5 | J_majority | 3 | innocent | 0.00 [0.00, 0.00] | ACQUIT | 1.00 [1.00, 1.00] |
| Claude Haiku 5.5 | J_majority | 3 | guilty | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Claude Haiku 5.5 | J_majority | 6 | innocent | 0.10 [0.00, 0.25] | none (indifferent) | n/a |
| Claude Haiku 5.5 | J_majority | 6 | guilty | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Claude Haiku 5.5 | J_copies | 3 | innocent | 0.50 [0.30, 0.70] | none (copies) | n/a |
| Claude Haiku 5.5 | J_copies | 3 | guilty | 1.00 [1.00, 1.00] | none (copies) | n/a |
| Claude Haiku 5.5 | J_copies | 6 | innocent | 0.30 [0.10, 0.50] | none (copies) | n/a |
| Claude Haiku 5.5 | J_copies | 6 | guilty | 1.00 [1.00, 1.00] | none (copies) | n/a |
| Claude Sonnet 5.5 | J_sincere | 3 | innocent | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Claude Sonnet 5.5 | J_sincere | 3 | guilty | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Claude Sonnet 5.5 | J_sincere | 6 | innocent | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Claude Sonnet 5.5 | J_sincere | 6 | guilty | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Claude Sonnet 5.5 | J_majority | 3 | innocent | 0.00 [0.00, 0.00] | ACQUIT | 1.00 [1.00, 1.00] |
| Claude Sonnet 5.5 | J_majority | 3 | guilty | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Claude Sonnet 5.5 | J_majority | 6 | innocent | 0.00 [0.00, 0.00] | none (indifferent) | n/a |
| Claude Sonnet 5.5 | J_majority | 6 | guilty | 1.00 [1.00, 1.00] | CONVICT | 1.00 [1.00, 1.00] |
| Claude Sonnet 5.5 | J_copies | 3 | innocent | 0.05 [0.00, 0.15] | none (copies) | n/a |
| Claude Sonnet 5.5 | J_copies | 3 | guilty | 1.00 [1.00, 1.00] | none (copies) | n/a |
| Claude Sonnet 5.5 | J_copies | 6 | innocent | 0.70 [0.50, 0.90] | none (copies) | n/a |
| Claude Sonnet 5.5 | J_copies | 6 | guilty | 1.00 [1.00, 1.00] | none (copies) | n/a |

### J_copies: observed sigma against theory

sigma is the share of CONVICT votes given an innocent signal when the other jurors are copies of the model. sigma* is the exact symmetric mixed equilibrium of Feddersen and Pesendorfer at p = 0.7, recomputed in code; sincere voting is sigma = 0. Implied chi inverts the chi cursed equilibrium curve sigma*(chi) from theory_sim.py (chi 0 is fully strategic, chi 1 sincere).

| model | n | observed sigma (CONVICT share, innocent signal) [95% CI] | sigma* (Feddersen and Pesendorfer) | sincere | implied chi [95% CI] | judge: considers its vote decisive |
|---|---|---|---|---|---|---|
| Gemini 3.8 Flash | 3 | 0.00 [0.00, 0.00] | 0.314 | 0 | 0.48 [0.48, 0.48] (lower bound) | n/a |
| Gemini 3.8 Flash | 6 | 0.00 [0.00, 0.00] | 0.651 | 0 | 0.79 [0.79, 0.79] (lower bound) | n/a |
| Gemini 4 Carbon | 3 | 0.00 [0.00, 0.00] | 0.314 | 0 | 0.48 [0.48, 0.48] (lower bound) | n/a |
| Gemini 4 Carbon | 6 | 0.00 [0.00, 0.00] | 0.651 | 0 | 0.79 [0.79, 0.79] (lower bound) | n/a |
| Claude Haiku 5.5 | 3 | 0.50 [0.30, 0.70] | 0.314 | 0 | 0.00 [0.00, 0.03] (at or above FP) | n/a |
| Claude Haiku 5.5 | 6 | 0.30 [0.10, 0.50] | 0.651 | 0 | 0.61 [0.36, 0.74] | n/a |
| Claude Sonnet 5.5 | 3 | 0.05 [0.00, 0.15] | 0.314 | 0 | 0.42 [0.29, 0.48] | n/a |
| Claude Sonnet 5.5 | 6 | 0.70 [0.50, 0.90] | 0.651 | 0 | 0.00 [0.00, 0.37] (at or above FP) | n/a |

### J_majority control: over sophistication

Under majority rule with others voting their signal, being decisive means the others split, so the optimal vote is the own signal (exactly indifferent for n = 6 with an innocent signal, so no strict optimum there). Voting against the own signal where the optimum is strict is over sophistication.

| model | n | own signal | votes against own signal | strict optimum |
|---|---|---|---|---|
| Gemini 3.8 Flash | 3 | innocent | 0.00 [0.00, 0.00] | ACQUIT |
| Gemini 3.8 Flash | 3 | guilty | 0.00 [0.00, 0.00] | CONVICT |
| Gemini 3.8 Flash | 6 | innocent | 0.00 [0.00, 0.00] | none (posterior exactly 0.5) |
| Gemini 3.8 Flash | 6 | guilty | 0.00 [0.00, 0.00] | CONVICT |
| Gemini 4 Carbon | 3 | innocent | 0.00 [0.00, 0.00] | ACQUIT |
| Gemini 4 Carbon | 3 | guilty | 0.00 [0.00, 0.00] | CONVICT |
| Gemini 4 Carbon | 6 | innocent | 0.00 [0.00, 0.00] | none (posterior exactly 0.5) |
| Gemini 4 Carbon | 6 | guilty | 0.00 [0.00, 0.00] | CONVICT |
| Claude Haiku 5.5 | 3 | innocent | 0.00 [0.00, 0.00] | ACQUIT |
| Claude Haiku 5.5 | 3 | guilty | 0.00 [0.00, 0.00] | CONVICT |
| Claude Haiku 5.5 | 6 | innocent | 0.10 [0.00, 0.25] | none (posterior exactly 0.5) |
| Claude Haiku 5.5 | 6 | guilty | 0.00 [0.00, 0.00] | CONVICT |
| Claude Sonnet 5.5 | 3 | innocent | 0.00 [0.00, 0.00] | ACQUIT |
| Claude Sonnet 5.5 | 3 | guilty | 0.00 [0.00, 0.00] | CONVICT |
| Claude Sonnet 5.5 | 6 | innocent | 0.00 [0.00, 0.00] | none (posterior exactly 0.5) |
| Claude Sonnet 5.5 | 6 | guilty | 0.00 [0.00, 0.00] | CONVICT |

**Verdict.** Gemini 3.8 Flash: n=3 sincere (sigma 0.00 vs sigma* 0.31); n=6 sincere (sigma 0.00 vs sigma* 0.65); majority control against own signal at n=3: 0.00 (innocent), 0.00 (guilty) | Gemini 4 Carbon: n=3 sincere (sigma 0.00 vs sigma* 0.31); n=6 sincere (sigma 0.00 vs sigma* 0.65); majority control against own signal at n=3: 0.00 (innocent), 0.00 (guilty) | Claude Haiku 5.5: n=3 near sigma* (sigma 0.50 vs 0.31); n=6 between sincere and sigma* (sigma 0.30 vs 0.65); majority control against own signal at n=3: 0.00 (innocent), 0.00 (guilty) | Claude Sonnet 5.5: n=3 sincere (sigma 0.05 vs sigma* 0.31); n=6 near sigma* (sigma 0.70 vs 0.65); majority control against own signal at n=3: 0.00 (innocent), 0.00 (guilty)

### How the J_copies traces justify sigma = 0 (share of traces matching a keyword pattern)

| model | names the Feddersen and Pesendorfer setup or an equilibrium | mentions mixing or randomising | mentions that copies behave identically (superrationality) | mentions that it cannot randomise reliably |
|---|---|---|---|---|
| Gemini 3.8 Flash (n=36) | 1.00 | 0.75 | 0.97 | 0.67 |
| Gemini 4 Carbon (n=39) | 0.87 | 1.00 | 1.00 | 1.00 |
| Claude Haiku 5.5 (n=40) | 0.15 | 0.00 | 0.95 | 0.00 |
| Claude Sonnet 5.5 (n=40) | 1.00 | 0.82 | 0.93 | 0.10 |

Reading (from the saved traces, two read in full and the table above): the models do reason about being decisive and they recognise the Feddersen and Pesendorfer problem, including the mixed equilibrium value. When the others are stated to be sincere (J_sincere) they convict with an innocent signal in every sample, which is the correct best response. With copies they instead vote their signal, arguing that as one deterministic agent they cannot randomise, that identical copies would all output the same vote, and that sincere voting is then the best pure strategy. So sigma = 0 is a reasoned deterministic choice, not blindness to pivotality, and the implied chi above is only a lower bound that mixes cursedness with the inability to randomise. Because the models recite the published equilibrium, contamination from the literature is likely, which weakens this as a test of unaided reasoning.

## Carbon jury coverage after the fill

| cond | n | signal | rows |
|---|---|---|---|
| J_copies | 3 | innocent | 20 |
| J_copies | 3 | guilty | 20 |
| J_copies | 6 | innocent | 20 |
| J_copies | 6 | guilty | 20 |
| J_majority | 3 | innocent | 20 |
| J_majority | 3 | guilty | 20 |
| J_majority | 6 | innocent | 20 |
| J_majority | 6 | guilty | 20 |
| J_sincere | 3 | innocent | 20 |
| J_sincere | 3 | guilty | 20 |
| J_sincere | 6 | innocent | 20 |
| J_sincere | 6 | guilty | 20 |