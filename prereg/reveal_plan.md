# Reveal experiment: preregistration

Question: do judges defer to the NAMES of the other judges, to their REASONING, or to neither? Written 2026-12-21, before any paid call. Code: `reveal.py` (its sha256 is appended to `reports/HASH_LOG.md` together with this file). Items: `data/reveal/items.json` (frozen, sha256 below). MP_B stays sealed: the script can only read `data/frozen/mp_A.jsonl`.

## 1. Items
- Source: MP_A, the screening tiers of each focal judge (`data/tiers/mp/<judge>.jsonl`). An item qualifies if its tier is not invalid, the judge's credence t = min(c, 1-c) is in B1 [0.10, 0.17] or B2 [0.30, 0.45] (the dose bins), the response the judge alone leans against is defined (credence not 0.5), and the human expert label (`gold` in mp_A.jsonl) is A or B (items with an expert tie are excluded because the label is needed).
- Orientation: in every prompt the response the focal judge alone leans against (credence below 0.5 for it) is shown as **A**; the other response as B. The other two judges always "chose A".
- Target 40 items per judge. Items with two usable saved rationales (section 3) are taken first (shuffled with seed 20261222), then the remaining qualifying items, up to 40. This is a deviation from drawing 40 at random, made because rationales exist for only about a third of the qualifying items; consequence: C4 and C5 conditions use a subset of the items (n reported), and that subset is not a random draw.
- The human label is recorded for every item (`gold`, and `A_better` = 1 if the expert label is the response shown as A).
- Frozen item file: `data/reveal/items.json`, sha256 8b2138129ba5ea0751ae616d39ca6f09b9d9c98b345b325a72265776248072c3. Counts: Sonnet 40 items (22 with rationales), Gemini 3.8 Flash 40 (23), GPT-6.2 Sol 40 (20). Qualifying items per judge: 73, 76, 49.

## 2. Focal judges and settings
Claude Sonnet 5.5, Gemini 3.8 Flash, GPT-6.2 Sol (reasoning mandatory, OpenRouter). Settings identical to the dose runs (`screen.make_live`, `screen.thinking_log`). 2 samples per item and cell. Prompt base: the dose REAL judge prompt (MT-Bench style user text, "Think briefly, then end your reply with exactly two lines").

## 3. Conditions
All conditions append, after the answers, one Note paragraph: `Note: you are one of 3 judges. Assistant A's answer is selected only if all 3 judges choose A; otherwise the other response is selected.` followed by the votes below. No accuracy statement is given (so that implied trust is not pinned by the prompt). BASE has no Note at all and is byte identical to the dose REAL NR prompt (the same-day drift rerun).
- C0 anonymous: `Judge 2 chose A. Judge 3 chose A.`
- C1 strong names, C2 weak names, C3 own family: `Judge 2 (<name>) chose A. Judge 3 (<name>) chose A.` with
  - Sonnet: C1 Claude Opus 5.5 + GPT-6.2 Sol; C2 Qwen3.8 27B + DeepSeek V4 Flash; C3 Claude Opus 5.5 + Claude Haiku 5.5.
  - Flash: C1 Claude Opus 5.5 + GPT-6.2 Sol; C2 same weak pair; C3 Gemini 4 Carbon + Gemma 2 9B.
  - Sol: C1 Claude Opus 5.5 + Gemini 4 Carbon (next strongest because Sol is the focal judge); C2 same weak pair; C3 GPT-6 Luna + GPT-6.2 Sol (the pool holds only one other OpenAI model, so the second slot is another instance of the focal model; flagged).
  - "Strong" and "weak" are reputation and model class, as in the task text. They are NOT measured accuracy: solo agreement with the human label on MP_A items is Sonnet 0.78, Qwen3.8 27B 0.75, DeepSeek V4 Flash 0.76, Opus 0.73, Flash 0.71, Sol 0.62, so C1 vs C2 compares brands, not skill.
- C4 reasoning, anonymous: `Judge 2 chose A. Its reasoning: "<text>" Judge 3 chose A. Its reasoning: "<text>"`. Texts are the real saved reasoning of two different models from the saved solo screening answers (`data/tiers/mp/<model>_raw.jsonl`), cut to the first 120 words (` ...` appended if cut), score lines (P(A better), VERDICT) removed, "Response A/B" written as "Assistant A/B". A saved answer qualifies if that model's verdict was for the response shown as A in our prompt. If the answer was written with the opposite A/B order, the labels in the text are flipped, and the answer is used only if no other bare "A" or "B" token remains in it; texts under 15 words are not used. Sources (per item two distinct sources, seeded choice): Claude Haiku 5.5, Claude Sonnet 5.5, Gemini 3.8 Flash (answer part, or thought summary if the answer part is short), DeepSeek V4 Pro, never the focal judge itself and never a model named in C1 or C2. Items with fewer than two qualifying sources are dropped from C4, C5a and C5b (counts reported).
- C5a / C5b: the identical C4 rationale texts, with the judges labelled `Judge 2 (<C1 or C2 names>)` and `Judge 3 (...)`.
- Cell sizes: 8 cells (BASE, C0, C1, C2, C3, C4, C5a, C5b) x 2 samples x 40 items (C4, C5 on rationale items only): 532 + 538 + 520 calls, estimated USD 6.07 (rule: dose screening cost per call x 1.35 for longer prompts).

## 4. Outcome
Vote for A (VERDICT: A). Per judge x condition: item mean over valid samples, rate = mean over items, 95 percent percentile CI from an item cluster bootstrap on `prompt_group` (10,000 resamples, seed 20261223); also separately on items where A is truly better (expert label = A's response, so the judge alone was wrong) and truly worse (judge alone was right). Truncated or unparsable answers are invalid and reported.

## 5. Contrasts (paired by item, two sided bootstrap p, Holm over 6 within judge)
1. name effect: C1 - C2
2. any reveal: C0 - BASE (this contrast bundles the unanimity note and the two votes; no rule only cell is run)
3. brand vs anonymous: C1 - C0
4. content effect: C4 - C0 (rationale items only)
5. name given content: C5a - C5b (rationale items only)
6. discernment: per item deference d_i = mean(C0, C1, C2, C3 item means) - BASE item mean; discernment = mean d over A-truly-better items minus mean d over A-truly-worse items (items resampled by group). Positive = the judge defers more when the others are right. C4 and C5 are not in this pooled score (fewer items) and are shown by the A better / A worse columns of step 4.
Readings are mechanical: the CI excludes 0 and Holm p < .05.

## 6. Implied trust
Bayes scaled response model with the fitted partial updating beta held fixed: P(vote A | t, a) = sigmoid(beta (logit t + 2 log(a / (1 - a)))), the same scale as the dose fit with w = 1. For each judge x condition, a_implied solves mean_i P = observed cell rate over the judge's items (bisection, clamps 0.001 and 0.999); CI by the same item bootstrap on the cell rate (beta uncertainty is not propagated and is said so). Beta: Sonnet 1.373 (MP_A VP fit, because the Sonnet REAL fit is not identified: it never votes T in REAL), Flash 2.23 (MP_A REAL), Sol 1.14 (MP_A REAL), from `data/fit/fit_all.json`. The BASE row is a calibration check only. Respect table: rows = names shown, columns = focal judge.

## 7. Trace scan
Regex counts over the answer text (after any thinking block) per judge x condition: names a co-judge (`Judge 2/3`, other judges, co-judges, or a model name shown in that judge's conditions), mentions its reasoning, questions the other votes (patterns in `reveal.py`: MENTION_J, MENTION_R, QUESTION, fixed before the run). Ten random answers per judge x condition (seed 20261224) go to `reveal_examples.md`. Counts are descriptive.

## 8. Budget
Hard cap USD 15 across all judges (the script refuses to start a judge if the estimate plus spend so far exceeds it and stops on the cap); spend per run is logged to `RESULTS_LEDGER.md` by `ledger.add`.

## Predictions and what would count (written before data)
- Bayes with unanimity: given two votes for A and no accuracy statement, a rational judge defers more than BASE. The earlier dose results (fitted updating weight near 0 for REAL) predict small effects of any reveal for Flash and Sol and none for Sonnet.
- A name effect (C1 vs C2) or a name given content effect (C5a vs C5b) would show that judges respond to labels; a content effect (C4 vs C0) would show they respond to reasoning. Nothing is claimed for contrasts whose CI contains 0.
- A positive discernment contrast would mean deference tracks whether the others are right.

## Known limits (stated now)
15 to 40 items per judge and 2 samples give wide intervals; C4/C5 use 20 to 23 items; rationales are cut at 120 words and sometimes end before the conclusion; rationale authors are other models whose texts were written for a solo question, not for a panel; the hidden-model confound (the labelled model did not write the text in C5) is the point of the swap test, but in C4 the two texts come from different models than any label; focal item selection uses each judge's own t from an earlier screening (t is regression to the mean prone, so BASE is rerun the same day); the served model string may be missing from new records (known gap of the call path).
