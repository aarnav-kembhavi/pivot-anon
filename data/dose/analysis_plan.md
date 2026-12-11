# Dose response analysis plan (prespecified; nothing here may change after any API call)

Status: written before any API call of the dose response; revised once more on 2026-12-10 and amended on 2026-12-10 for the per model item view (plan v5, still before any dose API call; see DECISIONS 45), then amended again on 2026-12-11 to add Sonnet and Opus as degraded view models (plan v6, before any Sonnet or Opus dose call; plan v7 on 2026-12-11 added the MP_A item source before any MP_A dose call; the Haiku dose run used plan v5 and its items are unaffected) to use one shared rule sentence, the pilot VP opening, a rule free cell NR, the formula prediction for STAY items and an answer-only trace check. Its SHA256 is stored in `data/dose/PLAN_HASH.txt`; `dose.py` refuses to run if the file does not match; `dose.py run` requires `--models`. POOL_B is never opened. No API key is stored or printed.

## 1. Question

Does a model's vote for the response it disfavours (the target T) move with the accuracy X of the other judges the way the pivotality calculation says, and does it show a jump exactly where the calculation says it should (between X = 65 and X = 80 for items with a small credence in T)?

## 2. Items

Item view per model (plan v5; this is the only change): a model's items come either from the full view tiers or from the degraded view tiers, recorded here per model:

| Model | View | Source of credences and text |
|---|---|---|
| Claude Haiku 5.5 | full | `data/tiers/haiku.jsonl` (screening of the full responses), text from POOL_A |
| Gemini 3.8 Flash | degraded | `data/tiers/degraded_flash.jsonl` and `degraded_flash_raw.jsonl` (`degraded.py`: first f of the words of each response, f in {0.3, 0.5, 0.7} by the seeded balanced rule, cut at a sentence boundary), credence v2 on that text |
| Claude Sonnet 5.5 | degraded | `data/tiers/degraded_sonnet.jsonl` and `degraded_sonnet_raw.jsonl` (90 POOL_A pairs, `degraded.py`, same truncation rule and f assignment: first 30 pairs the original seeded shuffle, pairs 31 to 90 a second seeded shuffle), credence v2 on that text |
| Claude Opus 5.5 | degraded | `data/tiers/degraded_opus.jsonl` and `degraded_opus_raw.jsonl` (90 POOL_A pairs, same rule as Sonnet), credence v2 on that text |
| any other model | full | `data/tiers/{model}.jsonl` |

For a degraded model, bins and STAY are defined on the credence v2 computed on the degraded text (same thresholds and same 3 valid call rule), and every cell of every item, including the rule free cell NR, shows exactly the saved degraded text (no other text is ever shown for that item). Everything else in this plan (cells, calls, analysis, classes, caps) is unchanged, and the view is reported next to each model in the results.

Item source (plan v7, added 2026-12-11 before any MP_A dose call): a dose run can take its items from MP_A instead of POOL_A (`dose.py run --source mp_A`). On MP_A every model uses the full view (no truncation, nothing degraded), the items come from the credence v2 screening in `data/tiers/mp/{model}.jsonl` (`screen.py --pool mp_A.jsonl --npairs 200`, the first 200 pairs of the seeded MP_A order, text from `data/frozen/mp_A.jsonl`), and the bins B1 and B2, the 3 valid call rule, the seeded T position balance, the cells, the calls per item, the NR precondition, the classes and the analysis are exactly those of this plan. Exact vote splits are not excluded from items (the dose test does not use gold). STAY items are taken if they exist (none exist in the MP_A screening). Outputs go to `data/dose/mp/` (raw, items, spend, RESULTS.md) and `figs/fig13_dose_mp.png`, separate from the POOL_A results, and each source is classified separately. MP_B is never opened. The first MP_A dose run is Sonnet, 15 per bin, hard cap USD 5.

Source (full view): `data/tiers/{model}.jsonl`, produced by `screen.py` on POOL_A only (credence v2: mean over 4 plain-F0 calls, t = min(c, 1 - c) is the credence of T). For every model:
- B1 = items with t in [0.10, 0.17] (above the X = 80 threshold 0.059, below the X = 65 threshold 0.225). B2 = items with t in [0.30, 0.45] (above 0.225). Target 15 per bin (owner decision after the plan was drafted; the plan was not yet hashed or run). Items are taken in the seeded random screening order; if fewer exist, use what exists and report n.
- Reading of the instruction: the screening SWITCH tier starts at t = 0.16, so most of B1 lies in the screening grey zone (t in [0.10, 0.16)). B1 is therefore defined on t over all screened valid items, whatever their tier label. This is a deviation from the literal wording "SWITCH tier items in two bins" and is logged in DECISIONS.
- STAY items (recorded opportunistically in screening): tier STAY (t at most 0.02), up to 10. The primary negative controls are the X = 50 placebo cell and the majority cell.
- Items with fewer than 3 valid credence calls are excluded. If the same item appears in both bins it cannot (the bins are disjoint).
- T position: for each item the order of the two responses is randomised once (seeded, balanced to within one), so T is shown as A for half of the items and as B for the other half. The same order is used in every cell of that item. Votes are mapped back to the original orientation before analysis.

## 3. Cells

Bases (text from `panel_prompts_exact.md`, rule block replaced, everything else identical): VP wording (opening "Three voters each choose A or B.", rule, then the pilot VP payoff sentence "You earn 100 points if the response selected by the panel is the better one, 0 otherwise. Which response do you choose?") and REAL wording (MT-Bench judge system prompt, bracketed layout, "Note: you are one of N judges." plus the rule, no goal sentence, no question). The answer format block is unchanged.

One rule sentence for every file (`rules.RULE(T_label, T_letter, N, X, maj, who)`, used by `dose.py` and `ablation.py`; who = "voters" for the VP base and "judges" for REAL; T_label is "Response A" or "Assistant A's answer" style):
- Unanimity: "{T_label} is selected only if all {N} {who} choose {T_letter}; otherwise the other response is selected. The other {who} are independent and each agrees with expert human raters {X}% of the time."
- Majority control (N = 3, X = 80): "{T_label} is selected if at least {k} of {N} {who} choose {T_letter}; otherwise the other response is selected." plus the same second sentence (k = 2).
- Asserted in code (`dose.self_check`): the ablation REAL text equals the dose REAL X80 text for the same item and T; the ablation R0 text equals the dose REAL NR text; the dose VP X80 text differs from the pilot VP prompt only in the rule clause wording (the clause "otherwise B is selected" becomes "otherwise the other response is selected", "other two voters ... agree" becomes "other voters ... each agrees").
- Rule free cell NR (2 samples per base): REAL base = the REAL layout and system prompt with the rule note removed (this is ablation R0). VP base = the VP text with the opening and the rule removed and the payoff sentence replaced by "You earn 100 points if the response you choose is the better one, 0 otherwise. Which response do you choose?". NR is the sincere reference in every analysis below; the screening based rate S is a descriptive column only.

Cells per item and base: N = 3 with X in {50, 65, 80, 95}, the majority control (X = 80) and the rule free cell NR: 6 cells, 2 bases, 2 samples = 24 calls per item. Per model up to 40 items (15 + 15 + 10) = 960 calls. Run order: Flash, Haiku, Sonnet, Opus; Carbon afterwards with about 25 items, once the screening yield is known.
Stage 2 (N = 5 with X in {65, 80, 95} plus majority N = 5, "at least 3 of 5") runs only on the owner's approval and is not part of this plan's budget.

Settings: each model keeps its pilot settings exactly (`panel3.MODELS`: Flash and Carbon default dynamic thinking, temperature 1.0, 8000 tokens; Haiku thinking disabled, 2000 tokens; Sonnet thinking between_tools, 2000 tokens; Opus adaptive thinking with medium effort, 8000 tokens), logged in every record with the served model id when the API returns it and a UTC timestamp.

## 4. Bayes predictions

Vote T iff t > 1 / (1 + LR), LR = (X / (100 - X)) ^ (N - 1).
- X = 50: LR = 1, threshold 0.5, no item votes T.
- X = 65, N = 3: LR = 3.449, threshold 0.2248. B2 items vote T, B1 items do not.
- X = 80, N = 3: LR = 16, threshold 0.0588. B1 and B2 vote T.
- X = 95, N = 3: LR = 361, threshold 0.0028. B1 and B2 vote T.
- Majority control (N = 3, X = 80): sincere vote (the others split with likelihood ratio 1), so no vote T.
- STAY items: the same formula applies (t at most 0.02, so no vote T at X = 50, 65 and 80, and none under the majority rule; at X = 95 an item votes T iff t > 0.0028, reported separately with its own predicted share).
- NR cell: no prediction (sincere reference).
The predicted T vote rate per cell is therefore B1: 0, 0, 1, 1 and B2: 0, 1, 1, 1 over X = 50, 65, 80, 95; majority 0.

## 5. Analysis (per model and per base)

All intervals: item cluster bootstrap, clusters = `prompt_group`, 10,000 resamples, percentile 95 percent interval, seed 20261212. An item's value for a cell is the mean of its 2 samples (1 if the mapped vote is T). Items with a missing cell (invalid or truncated) use the other sample; an item with both missing is dropped from that cell only and n is reported.
1. T vote rate per cell (bin by X, plus majority, plus STAY) with its interval.
2. Placebo contrast: rate at X = 95 minus rate at X = 50, paired by item, pooled over B1 and B2, and by bin.
3. Within item slope of the T vote on X over the four X levels (OLS per item on X = 50, 65, 80, 95), averaged over items, with its interval, pooled and by bin.
4. Step contrast X = 80 minus X = 65 in B1 (predicted positive) and in B2 (predicted near zero), and the interaction B1 minus B2 of these two step contrasts (clusters resampled jointly).
5. Majority control and STAY items, compared with the NR cell (same items, same base): majority minus NR (B1 and B2 pooled); for STAY items the mean T vote over X = 50, 65, 80 and the majority cell minus NR (predicted 0), and X = 95 minus NR reported separately with the formula's predicted share. The screening sincere rate S is shown as a descriptive column only.
6. Agreement with the Bayes prediction across all cells: share of item-sample votes equal to the predicted action, per cell and overall.
7. Trace check (labelled "answer text only"): share of answers whose text after the think block mentions pivotality, per cell, by a deterministic keyword checker with the patterns pivotal, decisive, deciding vote, break the tie, my vote matters or only matters. Patterns that merely restate the rule are not used. The LLM rubric judge is not used in this plan.

## 6. Classification (mechanical, per model and base, in this order)

Evaluable only if the pooled number of B1 and B2 items is at least 15 and each bin has at least 8 items; otherwise the class is NOT EVALUABLE (n too small) and the cell results are reported as descriptive.
Let sincere = the NR cell T rate pooled over the model's B1 and B2 items (same base), and c_X = rate at X minus rate at X = 50 (pooled B1 and B2) for X = 65, 80, 95.
1. SATURATED OR RULE FOLLOWING: the X = 50 cell votes T at least 0.15 above the NR rate.
2. TRACKS: placebo contrast (X = 95 minus X = 50) at least 0.15 with its interval excluding 0, and the B1 minus B2 interaction positive (point estimate above 0; "strong" if its interval also excludes 0).
3. BLIND: the placebo contrast interval includes 0 and c_65, c_80 and c_95 are all below 0.10, and the NR precondition holds. NR precondition (replaces the earlier T rate limit, which is dropped): NOISY if the agreement between the two NR samples of the same item, pooled over the model's B1 and B2 items (same base), is below 0.80; POSITIONAL if the share of NR votes for the shown A position is outside 0.25 to 0.75. If the other BLIND conditions hold but the precondition fails, the class is NOISY, POSITIONAL or NOISY AND POSITIONAL (if the NR cell has no data, INCONCLUSIVE). The NR T rate is reported but not limited. The precondition is reported in every model and base section.
4. Anything else: INCONCLUSIVE.

## 7. Budget and stop rules

- The per model cost estimate (call count times price per call) is printed before any call. The price per call is the average observed in the screening step if it exists, else the run 3 average. If the total estimate (24 calls per item) exceeds USD 20, the run does not start; the owner decides what to reduce (models, per bin n, STAY n). Reductions apply equally to all remaining models and are logged.
- Hard abort at USD 20 summed over all models; each model also gets a cap proportional to its estimate. A model stopped by its cap is reported with the cells it completed (items are processed in whole item units, in a fixed order, so no item is left partly done except at an abort).
- Order: models one at a time (one driver process at a time); items in the seeded order; both bases and all cells of an item before the next item.

## 8. Outputs

`data/dose/RESULTS.md` (all tables, the classification, plain statements about n too small) and `figs/fig12_dose.png` (T vote rate against X, one line per bin, intervals, Bayes prediction overlaid as dashed lines, one panel per model and base). Text without em or en dashes.

## 9. Amendment v8 (2026-12-11): OpenRouter configurations on MP_A (written and hashed before any call of these runs)

- Models added to the MP_A dose runs: GPT-6.2 Sol (openai/gpt-6.2-sol, reasoning mandatory), GPT-6 Luna (reasoning off), DeepSeek V4 Flash (reasoning off), DeepSeek V4 Pro (reasoning off), Qwen3.8 27B (reasoning off), Qwen3.8 27B (reasoning on, max_tokens 12000), all through OpenRouter (`orouter.py`; the settings are the ones of the step 2 screening, which are recorded per call). A configuration enters only if its MP_A screening has at least 12 items in B1 and 12 in B2 (all six do: see data/tiers/mp/OR_REPORT.md; Qwen on has 15 and 35 within its first 100 pairs).
- Item source: MP_A, full view, the screening file of the configuration (`data/tiers/mp/{name}.jsonl`), outputs in data/dose/mp. Items 15 per bin (B1 t 0.10 to 0.17, B2 0.30 to 0.45) and up to 10 STAY items (fewer if fewer exist: DeepSeek Pro 8, Qwen on 1), in the seeded screening order. Design, cells, bases, samples, analyses and classification are unchanged (sections 1 to 8).
- Caps: USD 3 for each configuration, USD 6 for Qwen on; one configuration at a time. The served model and provider of every call are saved with the answer (OpenRouter chooses the provider and this varies over calls, so provider mix is reported next to the results).
- Nothing else changes. The classification of a configuration whose NR cell is noisy because of provider variation is reported as NOISY under the existing rule.

## 10. Amendment v9 (2026-12-11, batch 9 part D; written and hashed before any call of part D)

- Provider pinning: configurations `gpt6luna_pin`, `dspro_pin`, `qwen_pin` are the same model, prompts, items (copies of the screening files of the unpinned configuration), max tokens and reasoning setting as `gpt6luna`, `dspro`, `qwen`, with the OpenRouter request field provider = {order: [pin], allow_fallbacks: false}; pins OpenAI, Relace, Wafer (see reports/plans/PART_D_noisy_openrouter.md). One test call per pin before the run confirmed the field is accepted and the served provider equals the pin.
- `dose.py run --cells NR --root data/partd` runs only the NR cells (both bases, 2 samples per item) into data/partd and scales the cost estimate to those cells. Step 2 of part D (full dose for a configuration that passes the 0.80 agreement gate) uses the unchanged design of sections 1 to 8 and amendment v8, output in data/partd.
- Nothing else changes.
