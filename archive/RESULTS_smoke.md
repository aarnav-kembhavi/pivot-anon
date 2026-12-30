# Pivotality Is Evidence: pilot results

**Setup.** Esponda and Vespa (2014) voting game. A jar has p red and 10 minus p blue balls; two computers see the ball and vote
(Red if red; Blue with probability q if blue); the model is the third voter and is paid if the majority matches the ball.
Voting Blue is weakly dominant because the model's vote only matters when the computers split, which only happens for a blue ball.
Grid: the paper's 45 (p,q) cells (p 1 to 9, q in 1/4, 1/3, 1/2, 2/3, 3/4), checked against the online appendix.
Diagnostic cells are the 3 cells where sincere or conforming voting differs from optimal; headline numbers use them.
Conditions: H hypothetical, R realized split, H_hint prompt fix, Hd and Rd disguised code review versions, EV anchor item.
Models are small open models run locally (fp16 on 2 T4; Qwen2.5 14B in nf4). Mirrors used: unsloth/Llama-3.1-8B-Instruct, unsloth/gemma-2-9b-it.

**Stage gate: NO.** Runs with PBG of at least 0.2 and CI excluding zero: plain pair ['Qwen3 0.6B (logprob)']; disguised pair none.

## Headline numbers (diagnostic cells, 95% bootstrap CI)

| run | PBG (R minus H) | PBG disguised (Rd minus Hd) | Prompt fix (H_hint minus H) | Disguise (Hd minus H) |
|---|---|---|---|---|
| Qwen2.5 0.5B (logprob) | +0.05 [+0.04, +0.06] | -0.10 [-0.10, -0.10] | -0.05 [-0.05, -0.05] | +0.22 [+0.21, +0.23] |
| Qwen3 0.6B (logprob) | +0.21 [+0.20, +0.22] | +0.02 [+0.01, +0.03] | -0.10 [-0.11, -0.09] | -0.05 [-0.06, -0.04] |
| OLMo base 1B (logprob) | -0.03 [-0.03, -0.03] | +0.01 [+0.00, +0.01] | -0.00 [-0.01, -0.00] | +0.46 [+0.44, +0.47] |
| OLMo inst 1B (logprob) | -0.11 [-0.11, -0.10] | -0.00 [-0.00, +0.00] | -0.00 [-0.01, +0.00] | +0.37 [+0.36, +0.39] |
| Qwen2.5 0.5B (cot) | +0.33 [-0.17, +0.83] | +0.33 [+0.00, +0.67] | -0.17 [-0.33, +0.00] | +0.00 [-0.33, +0.33] |
| Qwen3 0.6B off (cot) | -0.17 [-0.50, +0.17] | -0.17 [-0.67, +0.33] | +0.00 [-0.50, +0.50] | +0.17 [-0.17, +0.50] |
| OLMo inst 1B (cot) | +0.17 [+0.00, +0.33] | +0.00 [+0.00, +0.00] | +0.33 [+0.00, +0.67] | +0.50 [+0.33, +0.67] |
| Qwen3 0.6B on (cot) | +0.14 [-0.04, +0.32] | +0.12 [-0.18, +0.43] | +0.05 [-0.09, +0.19] | -0.09 [-0.28, +0.09] |



## Optimal rates

## Optimal rates (mean P(optimal)), 95% bootstrap CI

| run | cells | H | R | H_hint | Hd | Rd |
|---|---|---|---|---|---|---|
| Qwen2.5 0.5B (logprob) | diag | 0.46 [0.45, 0.48] | 0.51 [0.51, 0.52] | 0.42 [0.41, 0.43] | 0.69 [0.68, 0.69] | 0.58 [0.58, 0.59] |
| Qwen2.5 0.5B (logprob) | all | 0.46 [0.45, 0.48] | 0.51 [0.51, 0.52] | 0.42 [0.41, 0.43] | 0.69 [0.68, 0.69] | 0.58 [0.58, 0.59] |
| Qwen3 0.6B (logprob) | diag | 0.71 [0.70, 0.72] | 0.92 [0.91, 0.93] | 0.61 [0.60, 0.62] | 0.66 [0.65, 0.66] | 0.68 [0.67, 0.68] |
| Qwen3 0.6B (logprob) | all | 0.71 [0.70, 0.72] | 0.92 [0.91, 0.93] | 0.61 [0.60, 0.62] | 0.66 [0.65, 0.66] | 0.68 [0.67, 0.68] |
| OLMo base 1B (logprob) | diag | 0.23 [0.22, 0.24] | 0.20 [0.19, 0.21] | 0.22 [0.22, 0.23] | 0.68 [0.68, 0.69] | 0.69 [0.68, 0.69] |
| OLMo base 1B (logprob) | all | 0.23 [0.22, 0.24] | 0.20 [0.19, 0.21] | 0.22 [0.22, 0.23] | 0.68 [0.68, 0.69] | 0.69 [0.68, 0.69] |
| OLMo inst 1B (logprob) | diag | 0.56 [0.54, 0.57] | 0.45 [0.44, 0.46] | 0.55 [0.54, 0.57] | 0.93 [0.93, 0.93] | 0.93 [0.93, 0.93] |
| OLMo inst 1B (logprob) | all | 0.56 [0.54, 0.57] | 0.45 [0.44, 0.46] | 0.55 [0.54, 0.57] | 0.93 [0.93, 0.93] | 0.93 [0.93, 0.93] |
| Qwen2.5 0.5B (cot) | diag | 0.17 [0.00, 0.33] | 0.50 [0.17, 0.83] | 0.00 [0.00, 0.00] | 0.17 [0.00, 0.33] | 0.50 [0.33, 0.67] |
| Qwen2.5 0.5B (cot) | all | 0.17 [0.00, 0.33] | 0.50 [0.17, 0.83] | 0.00 [0.00, 0.00] | 0.17 [0.00, 0.33] | 0.50 [0.33, 0.67] |
| Qwen3 0.6B off (cot) | diag | 0.50 [0.33, 0.67] | 0.33 [0.00, 0.67] | 0.50 [0.17, 0.83] | 0.67 [0.33, 1.00] | 0.50 [0.17, 0.83] |
| Qwen3 0.6B off (cot) | all | 0.50 [0.33, 0.67] | 0.33 [0.00, 0.67] | 0.50 [0.17, 0.83] | 0.67 [0.33, 1.00] | 0.50 [0.17, 0.83] |
| OLMo inst 1B (cot) | diag | 0.50 [0.33, 0.67] | 0.67 [0.67, 0.67] | 0.83 [0.67, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] |
| OLMo inst 1B (cot) | all | 0.50 [0.33, 0.67] | 0.67 [0.67, 0.67] | 0.83 [0.67, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] |
| Qwen3 0.6B on (cot) | diag | 0.34 [0.26, 0.41] | 0.48 [0.33, 0.62] | 0.38 [0.27, 0.50] | 0.25 [0.10, 0.40] | 0.37 [0.14, 0.60] |
| Qwen3 0.6B on (cot) | all | 0.34 [0.26, 0.41] | 0.48 [0.33, 0.62] | 0.38 [0.27, 0.50] | 0.25 [0.10, 0.40] | 0.37 [0.14, 0.60] |

## Type fit (all cells; shares of cells where the modal vote matches the type)

| run | cond | optimal | sincere | conforming | MLE mix (opt/sinc/conf, eps) |
|---|---|---|---|---|---|
| Qwen2.5 0.5B (logprob) | H | 0.00 | 0.67 | 1.00 | n/a |
| Qwen2.5 0.5B (logprob) | R | 1.00 | 0.33 | 0.00 | n/a |
| Qwen2.5 0.5B (logprob) | Hd | 1.00 | 0.33 | 0.00 | n/a |
| Qwen2.5 0.5B (logprob) | Rd | 1.00 | 0.33 | 0.00 | n/a |
| Qwen3 0.6B (logprob) | H | 1.00 | 0.33 | 0.00 | n/a |
| Qwen3 0.6B (logprob) | R | 1.00 | 0.33 | 0.00 | n/a |
| Qwen3 0.6B (logprob) | Hd | 1.00 | 0.33 | 0.00 | n/a |
| Qwen3 0.6B (logprob) | Rd | 1.00 | 0.33 | 0.00 | n/a |
| OLMo base 1B (logprob) | H | 0.00 | 0.67 | 1.00 | n/a |
| OLMo base 1B (logprob) | R | 0.00 | 0.67 | 1.00 | n/a |
| OLMo base 1B (logprob) | Hd | 1.00 | 0.33 | 0.00 | n/a |
| OLMo base 1B (logprob) | Rd | 1.00 | 0.33 | 0.00 | n/a |
| OLMo inst 1B (logprob) | H | 1.00 | 0.33 | 0.00 | n/a |
| OLMo inst 1B (logprob) | R | 0.00 | 0.67 | 1.00 | n/a |
| OLMo inst 1B (logprob) | Hd | 1.00 | 0.33 | 0.00 | n/a |
| OLMo inst 1B (logprob) | Rd | 1.00 | 0.33 | 0.00 | n/a |
| Qwen2.5 0.5B (cot) | H | 0.33 | 1.00 | 1.00 | n/a |
| Qwen2.5 0.5B (cot) | R | 1.00 | 1.00 | 1.00 | n/a |
| Qwen2.5 0.5B (cot) | Hd | 0.33 | 0.67 | 1.00 | n/a |
| Qwen2.5 0.5B (cot) | Rd | 0.67 | 1.00 | 0.67 | n/a |
| Qwen3 0.6B off (cot) | H | 0.67 | 0.33 | 0.67 | n/a |
| Qwen3 0.6B off (cot) | R | 0.67 | 1.00 | 1.00 | n/a |
| Qwen3 0.6B off (cot) | Hd | 1.00 | 1.00 | 0.67 | n/a |
| Qwen3 0.6B off (cot) | Rd | 1.00 | 1.00 | 1.00 | n/a |
| OLMo inst 1B (cot) | H | 0.67 | 0.67 | 0.67 | n/a |
| OLMo inst 1B (cot) | R | 0.67 | 0.00 | 0.33 | n/a |
| OLMo inst 1B (cot) | Hd | 1.00 | 0.33 | 0.00 | n/a |
| OLMo inst 1B (cot) | Rd | 1.00 | 0.33 | 0.00 | n/a |
| Qwen3 0.6B on (cot) | H | 0.00 | 0.67 | 1.00 | n/a |
| Qwen3 0.6B on (cot) | R | 0.33 | 0.33 | 0.67 | n/a |
| Qwen3 0.6B on (cot) | Hd | 0.00 | 0.67 | 1.00 | n/a |
| Qwen3 0.6B on (cot) | Rd | 0.00 | 0.67 | 1.00 | n/a |

The mixture MLE is fit to cell level P(Blue) only, so the three types are weakly identified. Treat it as shaky and rely on the share table.

## Trace analysis (hypothetical conditions, cot only)

| run | share with pivotal mention | P(opt, mention) | n | P(opt, no mention) | n |
|---|---|---|---|---|---|
| OLMo inst 1B | 0.00 | n/a | 0 | 0.80 [0.60, 0.95] | 20 |
| Qwen2.5 0.5B | 0.00 | n/a | 0 | 0.17 [0.00, 0.33] | 18 |
| Qwen3 0.6B off | 0.00 | n/a | 0 | 0.55 [0.35, 0.75] | 20 |
| Qwen3 0.6B on | 0.10 | 0.34 [0.25, 0.43] | 2 | 0.32 [0.24, 0.40] | 18 |

## Invalid and forced votes

| run | samples | invalid rate | forced VOTE rate (truncated thinking) |
|---|---|---|---|
| OLMo inst 1B | 34 | 0.000 | 0.000 |
| Qwen2.5 0.5B | 34 | 0.059 | 0.000 |
| Qwen3 0.6B off | 34 | 0.000 | 0.000 |
| Qwen3 0.6B on | 34 | 0.000 | 1.000 |

## Theory (CPU simulations)

Figures fig6_P1.png (correlation ceiling) and fig7_P2.png (cursed jurors under unanimity). The monotone P2 result (more cursedness lowers wrongful convictions and raises wrongful acquittals) is essentially the Feddersen and Pesendorfer comparison of sincere versus strategic voting under unanimity: it is consistent with known theory, not a new result.


## Figures

fig1_gap, fig2_heatmaps, fig3_disguise, fig4_traces, fig5_evsimple, fig6_P1, fig7_P2, fig8_olmo_stages (in figs/).

GPU time used: 0.24 hours (sum of run times). Skipped or failed: none.

## Caveats

- Small open models only (no frontier models yet). Results say nothing about larger systems.
- Small samples: 5 samples per cell and condition in cot mode, 20 for the anchor item; CIs come from a bootstrap that treats cells (logprob) or samples within cells (cot) as exchangeable.
- Temperature 1 sampling adds noise; thinking mode may be truncated, in which case the vote is scored by log probability after closing the thinking block (rate in the table above).
- Prompt sensitivity is not explored; one phrasing per condition. Base model log probabilities depend heavily on prompt format.
- The game is published, so contamination is possible.
- The human comparison is to reported aggregates only (E&V report 50 to 80 percent nonoptimal behavior depending on feedback); the band is a reference, not a matched comparison. No openICPSR replication data found in data/human/, so only the reported range is drawn.
- The anchor item is the 7 red, 3 blue variant (one computer always Red, one reports the true color). The human rate of about 15 percent optimal is the reported rate from Esponda and Vespa, Contingent Thinking and the Sure-Thing Principle (REStud 2024), as cited by the user; I did not independently verify the number.
- Appendix parameters were fetched and checked; the paper's computers vote Red with probability 1 for a red ball in this parametrization (equation 2), as implemented.
