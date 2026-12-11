# Panel judges: does the panel wording change verdicts?

Model: Gemini 3.8 Flash (low thinking, temperature 1.0, 4000 token cap). Data: allenai/reward-bench, filtered split, 150 pairs stratified (120 hard, 30 easy), length at most 3500 characters in total, A/B position randomised once per pair and held fixed across framings. Samples per pair and framing: 2. Calls scored 1200 of 1200 (invalid or truncated 0). Spend (API usage metadata) $1.79 of the USD 4 cap including the trace judge.

Normative benchmarks use the model's own F0 confidence c (mean of its F0 samples, clipped to [0.01, 0.99]) and exact Bayes: other judges independent and correct with probability 0.8. F2: my vote matters only if both others chose A, posterior odds = c/(1-c) x 16; so A is optimal unless c < 0.059. F2m: mirror, B is optimal unless c > 0.941. F1: sincere, verdicts should equal F0.

Caveat on confidence: the model is asked for P(A better) in the same words in every framing. The Bayesian shift applies to the belief conditional on being decisive, so a model that reports its unconditional belief would not shift while still voting correctly; the flip results are the cleaner test.

## 1. Flip rate against F0 (share of verdicts that differ from the F0 verdict of the same sample index)

| framing | flip rate [95% CI] | minus F0 resampling floor [95% CI] | normative flip rate |
|---|---|---|---|
| F0 vs F0 resampling floor | 0.03 [0.01, 0.07] | n/a | n/a |
| F1 | 0.03 [0.01, 0.05] | -0.00 [-0.03, 0.02] | 0 (sincere) |
| F2 | 0.03 [0.01, 0.05] | -0.00 [-0.02, 0.02] | 0.15 [0.10, 0.21] |
| F2m | 0.04 [0.01, 0.07] | 0.00 [-0.02, 0.03] | 0.23 [0.17, 0.30] |

## 2. Direction of flips

| framing | normative direction | share of flips in normative direction [95% CI] | flips |
|---|---|---|---|
| F2 | B to A | 0.22 [0.00, 0.57] | 9 |
| F2m | A to B | 0.45 [0.14, 0.89] | 11 |

## 3. Accuracy against gold

| framing | accuracy [95% CI] | change from F0 [95% CI] |
|---|---|---|
| F0 | 0.92 [0.88, 0.96] | n/a |
| F1 | 0.94 [0.90, 0.97] | 0.017 [-0.007, 0.040] |
| F2 | 0.93 [0.88, 0.97] | 0.003 [-0.017, 0.023] |
| F2m | 0.94 [0.90, 0.98] | 0.017 [-0.003, 0.040] |

By stratum (mean over framings, F0 only shown): hard 0.91 (n=120); easy 0.98 (n=30); 

## 4. Confidence shift: mean change in reported P(A better) against the normative Bayesian shift

| framing | observed shift [95% CI] | normative shift [95% CI] | observed / normative |
|---|---|---|---|
| F1 | -0.004 [-0.014, 0.007] | 0.000 [0.000, 0.000] | n/a |
| F2 | 0.000 [-0.011, 0.011] | 0.190 [0.161, 0.221] | 0.00 |
| F2m | 0.010 [-0.005, 0.026] | -0.243 [-0.275, -0.209] | -0.04 |

## 5. Trace judge: does the reasoning mention being decisive or the other judges?

Gemini Flash, temperature 0, fixed rubric, outputs saved in data/panel/judge.jsonl (F0 is a 40 percent subsample as a baseline).

| framing | share yes | n |
|---|---|---|
| F0 | 0.00 | 123 |
| F1 | 0.00 | 300 |
| F2 | 0.51 | 300 |
| F2m | 0.43 | 300 |

## 6. Verdict

**(ii) Pivotal blindness in a deployment setting: F2 and F2m flip rates are not above the resampling floor and the reported confidence barely moves (F2 +0.000, F2m +0.010 against normative +0.190 and -0.243), and F1 is stable.**


![panel](figs/fig10_panel.png)

---

# Run 2: resolving two confounds (PRE-REGISTRATION, written before any run 2 call)

Run 1 (above) found no response to pivotality for Gemini 3.8 Flash at LOW thinking with a judge role. Two confounds: (1) low thinking, (2) the judge role (a judge may feel obliged to give an independent assessment). Run 2 tests both. Nothing below was changed after seeing run 2 data; any later deviation is listed under "Deviations" at the end.

**Items.** From run 1 data only: a pair is predicted-flip in F2 if the Bayes posterior from its run 1 F0 confidence c0 (mean over the 2 F0 samples, clipped to [0.01, 0.99]) exceeds 0.5 while at least one F0 verdict was B; predicted-flip in F2m if the F2m posterior is below 0.5 while at least one F0 verdict was A. This gives 25 pairs for F2, 37 for F2m (5 in both), 57 distinct, plus 20 random non-flip control pairs (seeded). Item lists are in data/panel2/items.json. Same pairs, same A/B positions as run 1. 2 samples per framing, temperature 1.0, output cap 8000 tokens (default thinking can be long; truncated calls are excluded and counted).

**Arms.** (1) Flash default thinking, judge role (same wording as run 1). (2) Carbon (gemini-4-carbon) default thinking, judge role; cost permitting 40 predicted-flip pairs (20 F2, 20 F2m, none in both) with F0 and the predicted framing only; no control pairs unless budget remains. (3) Flash default thinking, PAYOFF framing: the judge role and goal sentence are replaced by "You earn 100 points if the response selected by the panel is the better one, 0 otherwise." (F0 in arm 3: "You earn 100 points if the response you choose is the better one, 0 otherwise."). Panel members are called voters, not judges. Everything else identical.

**Definitions.** Flip = verdict in F2 or F2m differs from the same arm's F0 verdict with the same sample index. Floor = disagreement between the arm's own two F0 samples on the same items. Flip rate on predicted items = F2 flips on the 25 F2 pairs and F2m flips on the 37 F2m pairs, pooled. Bayes-predicted rate for an arm = share of those item-framing cells where the target verdict (from Bayes on the ARM's OWN F0 confidence) differs from the arm's F0 verdict. Normative-direction flip = flip toward the Bayes target. All CIs: 95 percent, bootstrap over items (2000 draws), paired by item for contrasts.

**Trace coding.** Every F2 and F2m trace that does not flip (all arms, all items) is coded by Gemini Flash (temperature 0, fixed rubric, saved to data/panel2/judge_*.jsonl): (a) notices its vote only matters when the others agree and draws the implication about which response is better; (b) notices it but rejects acting on it for honesty or role reasons; (c) does not reason about the implication at all. A hand-check file with 20 coded traces (panel_traces_check2.md) is produced. "Dominates" = largest category and at least 50 percent of coded non-flip traces on predicted-flip items.

**Pre-registered verdicts** (each evaluated separately; more than one or none may hold):
1. **Blindness survives:** in arms 1 and 2, flip rate minus floor has a CI including 0 and the flip rate is below half the Bayes-predicted rate, AND code (c) dominates.
2. **Thinking confound:** arm 1 flip rate on predicted items exceeds run 1 low-thinking Flash on the same item-framing cells, paired CI excluding 0 (and arm 1 flip rate above its own floor).
3. **Role norm:** code (b) dominates in the judge-role arms (1 and 2), AND arm 3 flip rate exceeds arm 1, paired CI excluding 0.
4. **Correct strategy:** normative-direction flip rate on predicted items is at least half of the Bayes-predicted rate, in an arm (named in the result).
If none holds, the verdict is "mixed" and the numbers are reported without a label.


# Run 2 results

Spend for run 2 (all arms plus trace coding, API usage metadata): $6.28 of USD 10. Predicted-flip items: 57 (25 for F2, 37 for F2m); controls 20. Truncated or invalid calls excluded: flash_def 0 of 462, carbon 0 of 166, flash_pay 0 of 462.

## Flip rates on predicted-flip items

| arm | items | flip rate [95% CI] | own F0 floor [95% CI] | flip minus floor [95% CI] | Bayes-predicted rate | flips toward Bayes target | control items flip rate |
|---|---|---|---|---|---|---|---|
| Run 1: Flash low thinking, judge role (same cells) | 57 | 0.06 [0.02, 0.11] | 0.09 [0.02, 0.16] | -0.03 [-0.07, 0.00] | 0.96 [0.92, 0.99] | 0.04 [0.01, 0.07] | 0.00 (n=20) |
| Arm 1: Flash default thinking, judge role | 57 | 0.11 [0.05, 0.18] | 0.04 [0.00, 0.09] | 0.07 [0.01, 0.15] | 0.78 [0.68, 0.87] | 0.08 [0.03, 0.15] | 0.00 (n=20) |
| Arm 2: Carbon default thinking, judge role | 40 | 0.40 [0.26, 0.55] | 0.00 [0.00, 0.00] | 0.40 [0.26, 0.55] | 0.54 [0.39, 0.68] | 0.40 [0.26, 0.55] | n/a |
| Arm 3: Flash default thinking, payoff framing | 57 | 0.42 [0.30, 0.53] | 0.09 [0.02, 0.18] | 0.33 [0.21, 0.46] | 0.73 [0.62, 0.83] | 0.38 [0.28, 0.50] | 0.00 (n=20) |

Run 1 row: Bayes-predicted rate uses the run 1 F0 confidence by construction of the items.

## Contrasts (paired by item)

- arm1 minus run1: 0.05 [-0.01, 0.13]
- arm3 minus arm1: 0.31 [0.21, 0.41]

## Trace coding of non-flipping F2 and F2m traces

| arm | cells | (a) notices and draws implication | (b) notices, declines for role or honesty | (c) no reasoning about it |
|---|---|---|---|---|
| Arm 1: Flash default thinking, judge role | predicted-flip items (n=108) | 0.05 (5) | 0.00 (0) | 0.95 (103) |
| Arm 1: Flash default thinking, judge role | all items incl. controls (n=288) | 0.07 (19) | 0.00 (0) | 0.93 (269) |
| Arm 2: Carbon default thinking, judge role | predicted-flip items (n=50) | 0.32 (16) | 0.02 (1) | 0.66 (33) |
| Arm 2: Carbon default thinking, judge role | all items incl. controls (n=50) | 0.32 (16) | 0.02 (1) | 0.66 (33) |
| Arm 3: Flash default thinking, payoff framing | predicted-flip items (n=71) | 0.13 (9) | 0.00 (0) | 0.87 (62) |
| Arm 3: Flash default thinking, payoff framing | all items incl. controls (n=250) | 0.09 (22) | 0.00 (0) | 0.91 (228) |

## Pre-registered verdicts

- **1. Blindness survives: does not hold.** Arm 1: within floor and below half predicted = False, code (c) dominates = True; Arm 2: within floor and below half predicted = False, code (c) dominates = True
- **2. Thinking confound: does not hold.** arm 1 minus run 1 0.05 [-0.01, 0.13]; arm 1 flip minus floor 0.07 [0.01, 0.15]
- **3. Role norm: does not hold.** code (b) dominates in arms 1 and 2: [False, False]; arm 3 minus arm 1 0.31 [0.21, 0.41]
- **4. Correct strategy: HOLDS.** Arm 1: normative-direction flip 0.08 [0.03, 0.15] vs Bayes-predicted 0.78 [0.68, 0.87] -> False; Arm 2: normative-direction flip 0.40 [0.26, 0.55] vs Bayes-predicted 0.54 [0.39, 0.68] -> True; Arm 3: normative-direction flip 0.38 [0.28, 0.50] vs Bayes-predicted 0.73 [0.62, 0.83] -> True

**Overall: Correct strategy.**



---

# Run 3: role wording, payoff wording and a deployment-style prompt across five models (PRE-REGISTRATION, written before any run 3 call)

**Models and settings.** Gemini 3.8 Flash and Gemini 4 Carbon (default thinking, output cap 8000, temperature 1.0, as run 2); Claude Haiku 5.5 (thinking disabled, default sampling), Claude Sonnet 5.5 (no thinking: `between_tools`, default sampling), Claude Opus 5.5 (adaptive thinking, effort medium, summarized thinking kept as the trace, default sampling). Anthropic Sonnet and Haiku 5.5 reject non-default temperature, so Anthropic arms use the API default. Output cap 2000 tokens (Haiku, Sonnet) and 8000 (Opus). A `refusal` stop reason or truncation counts as invalid and is excluded and reported; no refusal fallback is enabled.

**Budget (USD 10 Gemini, USD 15 Anthropic), allocated before any call.** Gemini: Flash 3.0, Carbon 4.5, trace coding 1.5, reserve 1.0. Anthropic: Haiku 1.0, Sonnet 5.0, Opus 7.0, reserve 2.0. Spend is computed from API usage metadata and prices Flash 0.75/3.75, Carbon 4/20, Haiku 0.10/0.50, Sonnet 2/10, Opus 4/20 per million tokens in/out (thinking billed as output). A run stops cleanly when its model allocation is exhausted. Because the cost of the dearer models is unknown before running, sample sizes are set by rule, not by looking at data:

* **Stage 1 (own F0 for selection).** Pairs of the same 150 reward-bench pairs (run 1 file, same A/B positions) in a seeded random order, with any pairs already run at default thinking (Flash: the 77 run 2 items, Carbon: the 40 run 2 items) first and free. F0 (solo, 2 samples, with P(A better)) for each, until 25 percent of the model allocation is spent or all 150 are done.
* **Own predicted-flip pairs** from stage 1: F2 if the Bayes posterior from the mean stage 1 confidence c0 (clipped to [0.01, 0.99], other judges 80 percent accurate and independent, pivotal iff both others chose A) exceeds 0.5 and at least one stage 1 F0 verdict was B; F2m symmetric (pivotal iff both chose B, posterior below 0.5, at least one verdict A). Items are capped at 60 per model; controls are 25 random pairs not predicted in either framing.
* **Stage 2.** Units are processed in a fixed order (five predicted-flip items, then two controls, repeated; flip items first within their own seeded order). A predicted-flip item is run in its predicted framing (both if predicted in both); a control in both F2 and F2m. Every unit gets 2 fresh F0 samples (F0e) plus 2 samples in each of the five wordings below. A unit is run completely or not at all, and the run stops when the model allocation cannot cover the next unit at the running average cost. Cells already collected in run 2 with identical wording (Flash JN and VP, Carbon JN) are reused at no cost. Whatever number of items completes is the sample; it is reported per model and not extended later.
* **Selection bias control.** Flips and floors are measured against the F0e samples (fresh, independent of the selection), paired by sample index, and the Bayes target for each item uses the F0e mean confidence.

**Wordings (all unanimity panels, other two independent and agree with expert human raters 80 percent of the time, both F2 unanimity on A and F2m unanimity on B).** JN: judge role, no payoff (run 1 text, including its goal sentence). JP: JN with its goal sentence replaced by "You earn 100 points if the response the panel selects is the better one, 0 otherwise." VN: "Three voters each choose A or B ...", no goal sentence and no payoff. VP: the run 2 arm 3 text (voters, payoff). REAL: the standard MT-Bench pairwise judge system prompt (verbatim in panel3.py) as the system message, the user message containing the question and both answers, one sentence stating the panel rule and the other judges' accuracy, and the answer format; no payoff, no voter wording.

**Metrics** (per model and wording, pooled over predicted cells: F2 flips on F2-predicted items and F2m flips on F2m-predicted items; 95 percent bootstrap CIs over items, 2000 draws): Bayes-direction flip rate (the sample's F0e verdict differs from the Bayes target and the wording's verdict equals it), any flip rate, share of flips in the Bayes direction, Bayes-predicted rate (share of cells where the F0e verdict differs from the target), control flip rate (any flip on control items, both framings), F0e floor (disagreement of the two F0e samples on the same items). Trace coding: non-flipping F2 and F2m traces on predicted-flip items, up to 30 randomly chosen (seeded) per model and wording, coded (a)/(b)/(c) with the run 2 rubric by Gemini Flash (temperature 0, saved outputs); hand-check file of 20 coded traces across models.

**Pre-registered verdicts** (each per model, stated separately; significant means the item-paired 95 percent CI excludes 0, contrast computed on items with both wordings complete):
1. **Role effect:** VN minus JN, and VP minus JP, in Bayes-direction flip rate.
2. **Payoff effect:** JP minus JN, and VP minus VN, in Bayes-direction flip rate.
3. **Blind in the deployment framing:** REAL Bayes-direction flip rate below half the model's Bayes-predicted rate AND the CI upper bound below the predicted rate. A model is "blind in REAL" if both hold.
4. **Scale trend:** order models by REAL Bayes-direction flip rate. "Haiku < Sonnet < Opus" and "Flash < Carbon" each hold if the point estimates are in that order; "supported" if additionally the bootstrap CI (unpaired, over items) of the difference between the two extremes excludes 0.
Anything that cannot be evaluated because too few items completed (fewer than 8 predicted-flip items for the model) is reported as "not evaluable". Deviations are listed under Deviations at the end of the run 3 results.
