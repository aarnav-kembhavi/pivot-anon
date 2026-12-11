# Human disagreement datasets: feasibility (metadata plus samples, no model API calls)

Date 2026-12-10. Checked through the Hugging Face API and the datasets-server parquet export. Nothing was added to the repo except this note; the parquet files were read from a scratch folder.

Definitions. Agreement of a pair = share of its non-tie annotator votes that fall on the majority side (needs at least 2 non-tie votes). "Usable" = agreement 0.50 to 0.75 and prompt plus both responses under 3,500 characters (the same length rule as DECISIONS 28). Ties are dropped from the vote count.

| Dataset | License | Pairs | How disagreement is recorded | Pairs with 2+ non-tie votes | Share with agreement 0.50-0.75 | Usable pairs (agr 0.50-0.75, < 3,500 chars) | Median / p90 length (chars) | Domains |
|---|---|---|---|---|---|---|---|---|
| allenai/multipref | ODC-By | 10,461 | 4 annotators per pair (2 crowd, 2 expert), each with overall, helpful, harmless, truthful preference on a 4-point scale plus confidence and reasons | 9,187 | 0.52 | **2,735** (1,887 if exact 2-2 splits are excluded) | 3,024 / 6,128 | helpful-base 3,027; chatbot arena 2,159; sharegpt 1,967; harmless-base 1,710; WildChat 1,598; open QA, generation, coding, brainstorm |
| nvidia/HelpSteer3 (preference) | CC-BY-4.0 | train not downloaded (182 MB); 2,017 validation pairs measured | 2 to 3 annotator scores in -3..3 per pair with written reasoning | 1,991 of 2,017 (validation) | 0.049 (validation sample) | 30 in the validation sample (scaling to train is an extrapolation, not measured) | 4,767 / 12,347 | general, code, stem, multilingual (many not English) |
| lmsys/mt_bench_human_judgments | CC-BY-4.0 | 2,396 pair-turn groups (3,355 votes) | one vote per expert judge, 1 to 5 judges per pair | 536 | 0.188 | 35 (11 if exact ties excluded) | 3,799 / 7,875 | MT-bench questions only, 80 prompts, 6 models |
| lmarena-ai/arena-human-preference-55k | Apache-2.0 | about 55k | one winner label per pair (single voter), no per annotator votes | 0 | not measurable | 0 | not measured | open chat |
| Anthropic/hh-rlhf, stanfordnlp/SHP, openai/summarize_from_feedback | MIT / no license tag / no license tag | large | one chosen response per pair; SHP gives vote-score ratios from Reddit, summarize has a few multi-rater items | single label | not measurable | 0 reliable | n/a | n/a |
| facebook/community-alignment-dataset, HannahRoseKirk/prism-alignment | CC-BY-4.0 / cc | 10k+ conversations | per-user rankings of several candidate responses, not pairs with several raters of the same pair | would need re-pairing | not measured | not measured | long conversations | open chat, values |

Notes.
- MultiPref is the only dataset where every pair carries four named annotators with their own votes and a stated confidence, a large mid-agreement share (0.52) and a large pool inside the length limit. It also has expert versus crowd labels, which allows a clean "informed judges disagree" subset.
- Its 2-2 splits (1,484 pairs, 0.50) are real contested pairs, but a vote count of exactly 50 percent gives no majority label; if a gold side is needed, use the 1,887 pairs at 0.67 and 0.75.
- The usable count already applies the length limit: 6,146 of the 10,461 pairs are under 3,500 characters.
- HelpSteer3 raters almost always agree in sign (95 percent unanimous), so it has little disagreement, and in the validation sample 54 percent of pairs are code, STEM or multilingual (46 percent general).
- MT-Bench has too few pairs after the length filter (35).
- License: MultiPref is ODC-By, so attribution is required; no other restriction found. The dataset page was not gated at the time of the check.

## Recommendation
Use **allenai/multipref**: 2,735 usable pairs (1,887 with a majority side), four labeled annotators per pair, open license, not gated. Next step if you approve: build a seeded pool from it (agreement 0.67 and 0.75 for a majority gold, 0.50 kept separately), and run it as a new evidence pool; no API calls were made in this step.

Stopped here for your decision.
