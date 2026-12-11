# Audit summary: top problems by severity

Full evidence with file, line and counts: `data/audit/AUDIT.md`. No API call was made, no key printed.

## High

1. **"Close call" in the code is not the close call in the meeting.** Code (`panel3.py:178,180`): F2 means any B verdict among 2 samples and mean credence above 5.9%; F2m means any A verdict and credence below 94.1%. Only 9/23 (Flash), 5/10, 24/50, 19/43, 10/29 F2 items have an alone P(A) of 20 to 49; about half are 5 to 19. Under F2m, nearly all items (30/31, 25/25, 64/70, 49/50, 35/35) have alone P(A) above 0.5, so those "close calls" are confident A votes predicted to flip to B. The reported 52, 9, 60, 40, 26 are completed items (recount matches exactly); the close call totals are 52, 35, 113, 92, 64.
2. **REAL is not a rule-only change.** Its baseline is the plain F0 prompt, but REAL adds the MT-Bench system prompt, a different layout, and has no goal sentence and no question (`panel3.py:59-64`). A REAL "no switch" does not separate blindness from an unstated objective, and REAL flips also absorb format effects. Controls (0.00) only partly cover this.
3. **Models differ in thinking, not only in scale.** Flash and Carbon think by default (8000 cap), Haiku and Sonnet do not (2000 cap), Opus thinks adaptively at medium effort. The scale trend verdict mixes scale with thinking and caps. No seed is passed to any API, and records store no model version or timestamp.
4. **Sample sizes behind the verdicts are small.** Completed items: Carbon 9, Opus 26, Sonnet 40, Flash 52, Haiku 60. Carbon's "blind in REAL" rests on 9 items. Carbon has only 2 control items with data (control A-rate 0.42 vs 0.50 is noise).
5. **The test pool is almost the whole remaining benchmark.** 1,066 eligible pairs after exclusions; 1,000 is 94% of them. mt-bench pairs are nearly exhausted (18 total), the pool is 54% math-prm and hep-python (dev 7% math-prm plus 7% hep-python), so close call rates and effect sizes measured on dev may not transfer. 112 pool items share prompts with another item (944 distinct prompts): cluster on `prompt_group`.

## Medium

6. **The credence is coarse and near degenerate.** Verbalised integer, 2 samples that disagree on 0 to 5% of pairs; Flash 87% multiples of 5 with 22 distinct values, 30% at most 5 and 39% at least 95. The Bayes target depends on it through odds times 16, so small credence errors change which items count.
7. **"Ideal" is 0.86 to 0.93 because of regression to the mean**, not behaviour: 8 to 15% of fresh F0e verdicts are already at the Bayes target (Carbon 0 of 18). Selection and scoring use disjoint samples (0 key overlap), which is correct. 4 Flash, 6 Sonnet and 4 Opus scored rows even flip to target B under F2.
8. **No puzzle data for the Claude models** (Haiku, Sonnet, Opus: 0 rows), none for OLMo 2 or local CoT runs. Both Gemini models are at ceiling in every puzzle condition (1.00), so the puzzle table carries no information on blindness for them. Carbon jury n=6 majority has 0 rows, n=3 has 20 of 40.
9. **Duplicate prompts in the dev set:** 6 prompts appear twice (12 items), treated as independent by the item bootstrap. Length cue is strong inside subsets (gold longer in 100% of alpacaeval, 0% of math-prm).

## Low

10. Zero parse failures and zero truncations in all records, so no answers were dropped; refusals and max_tokens are not distinguishable in stored data (none occurred).
11. Position bias: A-rate on controls is identical under F2 and F2m (0.60/0.60, 0.56/0.55, 0.50/0.50, 0.50/0.50) but only 25 control items per model, and controls are items not predicted to flip.
12. 24 of 24 pilot results table point estimates reproduce from the raw files; CI endpoints within 0.01. 0 key-like strings in the repo. Gemini puzzle raw files contain re-run duplicates (Flash 16, Carbon 324 keys) with identical stored scores, so keep-last dedupe changes nothing.

## Frozen test pool and power (results)

- `data/frozen/test_pool.jsonl`, 1,000 pairs, SHA256 `b446ba79...e00c` in `data/frozen/HASH.txt`; dev 150 marked in `dev_manifest.json`.
- Smallest detectable increase in switch rate (80% power, item cluster bootstrap, paired): n=30 / 50 / 80 close calls: Flash 0.20 / 0.17 / 0.14, Carbon 0.23 / 0.17 / 0.14, Haiku and Sonnet 0.14 / 0.11 / 0.08, Opus 0.20 / 0.14 / 0.11. Role effects (about 0.0 to 0.06) are undetectable at any n up to 80; the payoff effects seen so far (0.33 to 0.39) are detectable.
- Pairs needed for 50 close calls: Flash 145, Carbon 186, Haiku 67, Sonnet 82, Opus 80 (at the lower CI bound 182, 250, 74, 94, 95). Every model reaches 50 within 1,000 pairs at dev rates; money is the real limit (estimated USD 14 for Carbon, 7 for Opus, 3.5 for Sonnet, 1.9 for Flash, 0.15 for Haiku).
