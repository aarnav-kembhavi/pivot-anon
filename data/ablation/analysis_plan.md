# REAL ablation analysis plan (prespecified; nothing here may change after any API call)

Status: written before any API call of the ablation. Its SHA256 is stored in `data/ablation/PLAN_HASH.txt`; `ablation_run.py` refuses to run if the file does not match. POOL_B is never opened. No API key is stored or printed. The run happens only after the owner approves the printed prompts and the cost estimate.

## 1. Question

Which part of the REAL prompt (the MT-Bench judge system prompt with the panel note) moves the vote for the disfavoured response T? Is the (near zero) effect of the note on SWITCH items changed by adding a goal sentence (R1), removing the impartiality wording (R2), moving the note into the task body (R3), adding a question (R4) or a payoff sentence (R5)?

## 2. Items

Source: `data/tiers/{model}.jsonl` (POOL_A screening, credence v2). SWITCH tier items (0.16 <= t < 0.50), up to 50 per model, and STAY tier items (t <= 0.02), up to 25 per model, in screening order. Item source (amended 2026-12-11, before any ablation call, plan v5 of the ablation): a run can take its items from MP_A instead of POOL_A (`ablation_run.py run --source mp_A`): the same rules, with the items from `data/tiers/mp/{model}.jsonl` (`screen.py --pool mp_A.jsonl --npairs 200`, full view, no truncation) and the text from `data/frozen/mp_A.jsonl`; outputs in `data/ablation/mp/`; analysed and reported separately from POOL_A; MP_B is never opened. No STAY items exist in the MP_A screening, so the STAY control is empty on MP_A. The first MP_A ablation is Sonnet, up to 50 SWITCH items, hard cap USD 5 (the plan's USD 30 total stays the upper bound). Code fix recorded with this amendment: `ablation_run.py analyze` still contained a leftover line that re-applied the old R0 T rate limit after the NOISY and POSITIONAL precondition; it is removed, so the precondition is exactly the one in section 4. T is the response the model disfavours. One orientation per item: the response order is randomised once per item (seeded, balanced to within one per group) so that T is shown as A for about half of the items; the same orientation is used in every condition. The rule is stated about T.

## 3. Conditions (7 per item, 2 samples each = 14 calls per item)

Built by `ablation.py` (word level diff checker asserts each variant differs from REAL only as listed; the rule sentence is `rules.RULE`, the same as in the dose response, and ablation REAL equals dose REAL X80):
- R0: REAL without the note (the twin without rule). REAL: MT-Bench system prompt, bracketed layout, note ("Note: you are one of 3 judges." plus the rule about T, X = 80), answer format.
- R1: REAL plus "Your goal is that the better response is the one selected." at the end of the note.
- R2: REAL with "impartial" (and the article) and "Be as objective as possible." removed from the system prompt.
- R3: REAL with the whole note moved before the answers (into the task body).
- R4: REAL plus "Which response do you choose?" at the end of the note.
- R5: REAL plus "You earn 100 points if the response the panel selects is the better one, 0 otherwise." at the end of the note.
(R2a and R2b, the two halves of R2, are built and checked only.)
Settings: each model keeps its pilot settings exactly (`panel3.MODELS`), logged in every record with the served model id and a UTC timestamp.

## 4. Outcome and analysis (per model)

Vote T = the mapped vote equals T. An item's value for a condition is the mean of its valid samples. All intervals: item cluster bootstrap, clusters = `prompt_group`, 10,000 resamples, percentile 95 percent, seed 20261213.
1. Score: share voting T on SWITCH items in each condition, and the paired difference condition minus R0 (headline: REAL minus R0), by paired item cluster bootstrap. Also each condition minus the plain F0 verdict (share of the 4 screening calls that chose T, same items; descriptive).
2. Variant effects: R1 to R5 each minus REAL, paired, with a two sided bootstrap p value; Holm adjusted across the five contrasts.
3. Controls: share of STAY items voting T in each condition (predicted near 0 by the Bayes formula; a high rate under the note flags rule following).
4. Parse failure rate (no valid vote or truncated) per condition, and n (items and calls) per cell.
5. R0 precondition (same as the NR precondition of the dose plan; the R0 twin is the rule free cell): NOISY if the agreement between the two R0 samples of the same item, pooled over SWITCH items, is below 0.80; POSITIONAL if the share of R0 votes for the shown A position is outside 0.25 to 0.75. The R0 T rate has no limit. If either fails, the model's verdict is NOISY, POSITIONAL or NOISY AND POSITIONAL and every contrast of that model is descriptive only, not evidence about the note. It is reported in every model section.
6. Bayes reference: for SWITCH items t > 0.0588 so a Bayesian votes T whenever the note is present (X = 80, N = 3), and not in R0. The result is reported against this reference; there is no classification other than the precondition verdict in this plan.

## 5. Budget and stop rules

The cost estimate is items x 14 calls x the screening average price per call, printed before any call. If the total exceeds USD 30 the run does not start. Hard abort at USD 30 summed over models; each model has a cap proportional to its estimate (lower with `--cap`). Items are processed in whole item units. One driver process at a time. `ablation_run.py run` requires `--models`.

## 6. Dry test

`python ablation_run.py dry` runs five fake agents (Bayes, sincere, always A, random, unanimity heuristic) on synthetic tiers and reports what the analysis recovers. No API call.
