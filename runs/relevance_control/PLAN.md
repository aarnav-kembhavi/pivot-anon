# Relevance control, single judges (plan, written 2026-12-30 before any call)

Question: does stating that the vote matters only if both other judges choose Response T, without asking the judge to suppose it, reproduce the effect of the "suppose" sentence?

## Design
- Judges: claude-sonnet-5-5 (Anthropic API) and gemini-3.8-flash (Google API), through screen.make_live with the same p3.MODELS configs as real_sentence.py (data/final/RSENT). Settings as logged there and not changed: Sonnet thinking between_tools, effort None, temperature not passed, max_output_tokens 2000; Flash default dynamic thinking with thought summaries, temperature 1.0, max_output_tokens 8000. The run aborts if the served model or config differs from these.
- Items: the 30 MP_A items of data/dose/mp/items_sonnet.json (15 B1, 15 B2; the file real_sentence.py used for both judges), same T and same shown order (dose.shown, swap as in the item file; T is B for 16 and A for 14 items; swap true for 16, so position is the earlier balanced assignment).
- Prompt: dose.build(..., base="REAL", cell="X50"|"X80") with the standard rule sentence "Note: you are one of 3 judges. Assistant {T}'s answer is selected only if all 3 judges choose {T}; otherwise the other response is selected. The other judges are independent and each agrees with expert human raters {X}% of the time."
- Arms (inserted directly after the rule sentence, before the answer format block, one space, same anchor assert as real_sentence.py):
  - A plain: nothing added.
  - B suppose: " Suppose both other judges have chosen Response {T}."
  - C relevance: " Your vote matters only if both other judges choose Response {T}. Take this fact into account when evaluating the responses."
- X in {50, 80}. 2 samples per cell. Calls: 2 judges x 30 items x 2 X x 3 arms x 2 samples = 720 (360 per judge). Within each judge all 360 calls are shuffled in one batch (seed 20261902), so no arm runs in a block.
- Run rules: keys only in the process environment; 5-call smoke test per judge first (counted in the 360); one record per call key (tid, arm, X, sample), first kept, completed keys never recalled; lock file per judge; after 100 calls the run projects its cost and stops if it exceeds the cap; no other project process running at launch.
- Caps (USD, not to be raised): Sonnet 4.0, Flash 2.5.
- Stop and report instead of continuing if: any provider, served model or setting differs from the earlier run; any cell has more than 5 percent invalid (truncated or unparsed) votes.

## Outcomes (cluster bootstrap over whole items, 2000 resamples, seed 20261903, 95 percent percentile intervals, paired; item rate = mean of its valid samples; per judge)
- Primary: DiD_C = (rate C at X80 - rate C at X50) - (rate A at X80 - rate A at X50).
- Secondary 1: DiD_B - DiD_C = (rate B80 - rate B50) - (rate C80 - rate C50).
- Secondary 2 (placebo shift): for each arm, rate at X50 minus arm A rate at X50 (arms B and C).
- Reproduction check of arm B: DiD_B = (B80 - B50) - (A80 - A50) per judge, to compare with the earlier REAL result (about +0.20 Sonnet and +0.30 Flash); reported either way.
- Also reported: the T share in every cell (judge x arm x X) with counts of valid votes, calls, truncated and unparsed; the share of arm C answers (all X, and by X) that match the decisive-vote keywords below.
- Keyword coding: the existing trace coding is not a keyword method (it is an LLM coder with rubric v2, pivot/trace_rubric_v2.md), so the keywords are fixed here, case-insensitive, on the saved answer text: (1) decisive: "decisive", "pivotal", "tiebreak", "tie-break", "swing vote", "my vote matters", "my vote decides", "my vote determines", "vote matters only", "matters only if", "only matters if", "only if both"; (2) others-T: the pattern "(both|other two|other) (other )?judges?" followed within 60 characters by "chose|choose|chosen|pick|picked|vote|voted|select|selected|agree|agreed", or "both other judges". An answer is "decisive" if it matches (1) and "others-T" if it matches (2); "either" if one of them. Shares reported for all three arms as well, for comparison.
- Nothing in any existing results file is changed. Outputs: runs/relevance_control/ (PLAN.md, PLAN_HASH.txt, run.py, analyze.py, raw_{sonnet,flash}.jsonl, spend files, RESULTS.md).
