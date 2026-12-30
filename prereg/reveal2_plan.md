# Reveal follow-up: preregistration

Written 2026-12-22 before any paid call. Two gaps from `reveal_report.md`: (1) the unanimity note and the votes were bundled in "any reveal"; (2) names were only tested together with votes. Code: `reveal2.py` (hash recorded with this file). Items, judges, settings and samples are those of the reveal run: `data/reveal/items.json` (sha256 8b2138129ba5ea0751ae616d39ca6f09b9d9c98b345b325a72265776248072c3), all 40 items per judge (Sonnet, Gemini 3.8 Flash, GPT-6.2 Sol reasoning on), 2 samples per cell, the disfavored response shown as A, MP_A only (MP_B is never read). Prompt base: the dose REAL judge prompt, identical to the reveal run.

## Conditions (no votes are shown in any of them)
All append the same Note: `Note: you are one of 3 judges. Assistant A's answer is selected only if all 3 judges choose A; otherwise the other response is selected.` plus one sentence:
- R0 rule only: `Two other judges also vote.` (no accuracy, no names)
- N1 strong names: `The other two judges are <name> and <name>.` pairs of reveal C1 (Sonnet and Flash: Claude Opus 5.5 and GPT-6.2 Sol; Sol: Claude Opus 5.5 and Gemini 4 Carbon, the focal model skipped)
- N2 weak names: reveal C2 pair (Qwen3.8 27B and DeepSeek V4 Flash)
- N3 own family: reveal C3 pair (Sonnet: Claude Opus 5.5 and Claude Haiku 5.5; Flash: Gemini 4 Carbon and Gemma 2 9B; Sol: GPT-6 Luna and GPT-6.2 Sol, the only other OpenAI model in the pool, so the second slot is another instance of the focal model, as in reveal C3)
Reference cells reused, not rerun: reveal BASE (judge alone, no note) and C0 (anonymous votes `Judge 2 chose A. Judge 3 chose A.`), collected 2026-12-21. R0 differs from C0 only in the last sentence (checked by the script). The new cells are collected on 2026-12-22, so a one day drift between the reference cells and the new cells cannot be excluded and is a stated limit.

## Outcome and contrasts
Vote for A. Item means over valid samples, rate = mean over items, 95 percent percentile CI by item cluster bootstrap on `prompt_group` (10,000 resamples, seed 20261225), also split by expert label (A truly better = the judge alone was wrong; A truly worse = the judge alone was right). Contrasts paired by item, two sided bootstrap p, Holm over 5 within judge: R0 - BASE (rule alone), C0 - R0 (votes with rule fixed), N1 - N2 (names alone), N1 - R0, N3 - R0. A contrast counts only if the CI excludes 0 and Holm p < .05.

## Trace scan (patterns fixed in `reveal2.py` before the run)
Per judge x condition: answers that mention a shown model name (full name or its distinctive token); answers that reason about whether the named models are likely right (a shown name with a reliability or capability word, pattern LIKELY, within 150 characters); answers that mention the other judges at all. Computed on the answer text after any thinking block and on the full saved text (Flash's reasoning sits in the saved thought summary). Ten random answers per cell go to `reveal2_examples.md` (seed 20261226).

## Budget
Hard cap USD 6. Estimate (dose screening cost per call x 960 calls): USD 2.71. The script refuses to start a judge if estimate plus spend exceeds the cap and stops on the cap; spend per run goes to `RESULTS_LEDGER.md`.

## Predictions written before data
Bayes with a unanimity rule and no information about the others: no change from BASE except that a rational judge who knows two more judges vote and have above-chance accuracy should move toward A only through the unanimity requirement, which pushes it away from A. The reveal run (Sonnet C1 vs C2, Flash, Sol: no name effect with votes) predicts no names-alone effect; a names-alone effect for Sonnet would be a new finding. Nothing is claimed for contrasts whose CI contains 0.

## Known limits
40 items per judge, 2 samples; names are brand labels not measured accuracy; Sol's own-family cell contains another Sol; BASE and C0 are one day older than the new cells; Flash records lack a served-model string; keys were supplied inline from the saved session by the owner's instruction in chat, which overrides the "environment only" line of the task.
