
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
