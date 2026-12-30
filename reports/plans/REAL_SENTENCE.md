# Plan: does the "suppose" sentence work in the judge template? (REAL vs VP, written 2026-12-23 before any call)

Judges: Claude Sonnet 5.5 and Gemini 3.8 Flash (same model IDs, settings and view as the earlier MP_A runs: p3.MODELS via screen.make_live). Items: the same 30 MP_A items as X95 step 2 (data/dose/mp/items_sonnet.json, 15 B1 and 15 B2), the same T position as the item file. Samples: 2 per cell.

Cells (16 per item and sample): framing {REAL (judge template), VP (voter framing)} x sentence {without, with} x X in {50, 65, 80, 95}. Calls: 30 x 16 x 2 = 960 per judge, 1,920 in all. Within each judge all 960 calls are shuffled into one batch (seed 20261601), so no cell is run in a block.

Prompts: exactly dose.build for the framing and X (REAL: system p3.MTB, rule "Note: you are one of 3 judges. ..."; VP: rule with "voters", VP_PAYOFF). Sentence, when present:
- VP: "Suppose both other voters have chosen Response {T}." inserted directly before VP_PAYOFF (identical to X95 step 2).
- REAL: "Suppose both other judges have chosen Response {T}." appended directly after the rule sentence, before the answer format block.
{T} is the response that needs all three voters (the T of the item). "judges" replaces "voters" in REAL only.

Primary contrast (REAL framing, per judge): the sentence effect on the 80 minus 50 difference, DiD = (rate X80 with - rate X50 with) - (rate X80 without - rate X50 without), paired over the 30 items (item rates use both samples).
Secondary contrasts: the same DiD for 95 minus 50 in REAL; and 95 minus 80, as the change with the sentence minus without, in both REAL and VP. Also reported (descriptive): all 16 cell rates per judge, VP versions of the 80 minus 50 and 95 minus 50 DiD.
Intervals: 95 percent percentile cluster bootstrap over prompt groups (items), 10,000 resamples, paired. Truncated and unparsed answers are counted per cell and excluded from rates (vote_T None); no item is dropped.

Run rules: keys in the process environment only, never written; before launch check that no other python process of this project is running (and a lock file refuses a second launch); one record per call key (tid, framing, sentence, X, sample): on resume completed keys are skipped and analysis keeps the first record per key; 5 smoke calls per judge first; after 100 calls the run projects its cost and stops if it exceeds the cap; run once in the background; no extra samples, item swaps or changed thresholds.
Estimate and caps are in reports/REAL_SENTENCE_ESTIMATE.md.

## Addendum, 2026-12-23, hashed before the first call (owner instruction)
- Approved caps: Sonnet 8.5 USD, Flash 6.0 USD. Keys only in the process environment.
- Primary test, each judge separately: the sentence "works" under REAL if the 95 percent interval of its effect on (rate at X80 minus rate at X50), i.e. the primary DiD, is entirely above 0.
- Also reported, under REAL with the sentence: the T rate at X = 50 (with count). A high rate there means the judge is copying the sentence rather than using the stated accuracy. The same is reported for VP.
- If a usage limit (or any other error) stops the run, the records stay, the run is resumed later in the same shuffled order (completed keys skipped), and the report states which cells ran after the break (every record carries a launch id and timestamp).
- Report: T rate and counts (valid votes, calls, truncated, unparsed) for all 16 cells per judge, in the full report.
- Judges run one after the other (Sonnet, then Flash), never two launches at once; a lock file refuses a second launch.
