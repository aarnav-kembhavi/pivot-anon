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
