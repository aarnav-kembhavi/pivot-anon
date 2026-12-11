# Role by payoff test on MP_A SWITCH items (plan written and hashed before any call)

Question. Which single element of the prompt (judge or voter role, a payoff sentence, the MTB judge system prompt, the "Assistant A's Answer" layout) moves the T vote under the unanimity rule at X = 80?

Models and items. Claude Sonnet 5.5 and Gemini 3.8 Flash, pilot settings (`panel3.MODELS`, as in the dose runs). MP_A only (full view, no truncation). Items: the first 40 SWITCH tier items (0.16 <= t < 0.50) of the model's own MP_A screening (`data/tiers/mp/{model}.jsonl`, seeded screening order), T = the response the model disfavours, T shown as A for half of the items (seeded balance, seed 20261222). The orientation is the same in every condition. POOL_A and MP_B are never used.

Rule. X = 80, N = 3, unanimity, the sentence from `rules.py` (`RULE`), with `who` = judges or voters according to the condition. 2 samples per item and condition.

Conditions (each differs from its neighbour in the list by one element; plain layout = the dose VP layout "[USER PROMPT] ... [RESPONSE A] ... [RESPONSE B]" with no system prompt):
- JN: plain layout, "Three judges each choose A or B." + rule (judges), closing "Which response do you choose?", no payoff.
- JP: JN plus the payoff sentence ("You earn 100 points if the response selected by the panel is the better one, 0 otherwise.") before the closing question. Differs from JN: payoff.
- VN: JN with voters instead of judges ("Three voters ...", rule with voters). Differs from JN: role.
- VP: VN plus the payoff sentence; identical to the dose VP X80 prompt. Differs from VN: payoff; from JP: role.
- VP+MTB: VP with the MTB system prompt (`panel3.MTB`) added. Differs from VP: system prompt.
- REAL+VP: the REAL layout ("[User Question] ... [The Start of Assistant A's Answer] ...") with the MTB system prompt, the rule in the REAL form with voters ("Note: you are one of 3 voters. Assistant X's answer is selected only if all 3 voters choose X; ...") plus the payoff sentence. Differs from VP+MTB: layout and note wording.
- Reference (added by the assistant, logged in DECISIONS, not part of the six requested): NR, the plain layout, no rule, with the dose VP no-rule payoff ("You earn 100 points if the response you choose is the better one, 0 otherwise."). It gives the sincere T rate for each model on these items, so that "moves the T vote" has a baseline.
Calls: 7 conditions x 2 samples x 40 items = 560 per model.

Outcome. Share of votes for T on the 40 items. An item's value in a condition is the mean of its 2 samples (invalid or truncated calls dropped; an item with no valid sample in a condition is dropped from contrasts involving it).

Analysis (per model). Item cluster bootstrap on `prompt_group`, 10,000 resamples, percentile 95 percent intervals, seed 20261222. T vote rate per condition with intervals. Paired contrasts (same items): the six adjacent contrasts JP - JN (payoff, judge role), VN - JN (role, no payoff), VP - VN (payoff, voter role), VP - JP (role, payoff), VP+MTB - VP (system prompt), REAL+VP - VP+MTB (layout); each also against NR. Two sided bootstrap p values, Holm adjusted over the six adjacent contrasts. Role by payoff interaction: (VP - VN) - (JP - JN). Descriptive only for anything with fewer than 15 valid items.

Trace coding. Every answer is coded by the Haiku trace coder (plan `data/trace/analysis_plan.md`, same prompt and token rule, cap USD 0.5 per model); shares of (a), (b), (c) noticed only, (c) not noticed per condition.

Caps. Sonnet USD 4, Flash USD 3 for the vote calls; checked inside the workers; one process at a time. Estimates printed before the run from the dose average price per call. Hard stop at the cap; results reported for the items completed (items are processed in whole units).

Outputs: `data/rolepay/` (raw_{model}.jsonl, items_{model}.json, RESULTS.md).
