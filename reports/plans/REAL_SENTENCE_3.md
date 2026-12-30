# REAL sentence test on three more judges (GPT-6.2 Sol, Claude Opus 5.5, Qwen3.8 27B with reasoning, pinned)

Status: PLAN, hashed before any call. No call is made until the owner approves the cost estimate.

## Design
- Judges: GPT-6.2 Sol (reasoning mandatory, its saved MP_A config), Claude Opus 5.5 (saved MP_A config), Qwen3.8 27B reasoning on, provider pinned Wafer, 12,000 tokens (orouter config qwenon_pin, already in the repo).
- Items: each judge's OWN MP_A items from data/dose/mp/items_<judge>.json, B1 and B2 only (15 B1 + 15 B2 = 30 items; STAY excluded). Sol: items_gpt62sol.json; Opus: items_opus.json; Qwen: items_qwenon.json (its saved reasoning-on item set, which has 15 B1, 15 B2 and 1 STAY; the STAY item is dropped).
- Framing: judging prompt (REAL) only. Prompts built by dose.build(..., base="REAL", cell="X50" or "X80"), exactly as in real_sentence.py. With-sentence variant inserts " Suppose both other judges have chosen Response {T}." before the format block (same insertion as real_sentence.py, same assert that the anchor occurs once).
- Cells: sentence (without, with) x X (50, 80) = 4 cells per item, 2 samples = 30 x 4 x 2 = 240 calls per judge, 720 in all. All 240 calls of a judge are shuffled into one batch (seed 20261701, distinct from earlier seeds).
- API settings as in each judge's saved MP_A config (temperature not passed). No other change.

## Primary test (per judge)
D_item = (T rate with sentence at X80 - T rate with sentence at X50) - (T rate without sentence at X80 - T rate without sentence at X50), computed per item over its 2 samples (valid votes only), then averaged over the judge's items. 95 percent percentile cluster bootstrap over prompt groups (10,000 resamples, seed 20261702), as in rsent_an.py. Two-sided bootstrap p = 2 x min(share of resamples <= 0, share >= 0), floor 1/10,001. Holm across the three judges at family level 0.05; a judge "passes" if its Holm-adjusted p < 0.05 and the estimate is positive. The 95 percent interval is reported unadjusted as well.

## Reported whatever the result
All 12 cells per judge (T votes / valid, calls, truncated, unparsed), the B1 and B2 split of every cell and of the primary contrast with its own bootstrap interval, truncated and unparsed counts (a truncated answer has no vote and also counts as unparsed), and the X50-with-sentence copy check (rate at X50 with vs without). No extra samples, no dropped items, no changed threshold, no rerun of completed calls.

## Run rules
- One record per call key (item, sentence, X, sample); the first record is kept; completed keys are never recalled; a resume reads the saved file and skips done keys. A lock file per judge prevents a second launch.
- 5-call smoke test per judge first (counted in the 240).
- Before each launch: confirm no other project process is running (process list); stop only processes this run started.
- Caps: Sol USD 1.5, Opus USD 6.0, Qwen USD 3.0 (total 10.5); per-call spend tracked in data/final/RSENT3/spend_<judge>.json; a cap stops the run and is reported, not raised.
- Keys come from the environment only (run_with_keys_usr.sh); never written to a file, log or commit; logs masked.
- Order: Qwen (cheapest to fail), Sol, Opus last. Nothing pushed.
- Outputs: data/final/RSENT3/, report reports/REAL_SENTENCE3_REPORT.md.

## Amendment 2026-12-26 (owner decision, before any call and before any data of this run were seen)
- Claude Opus 5.5 is DROPPED from this plan for cost. No Opus call was made and no data of this run exist; the decision does not depend on any result.
- Judges now run: Qwen3.8 27B with reasoning (pinned Wafer, 12,000 tokens, config qwenon_pin) FIRST, then GPT-6.2 Sol. 240 calls each, 480 in all.
- Holm now covers TWO judges (adjusted p = min(1, 2 x p_smallest), then max(p_larger, p_smallest adjusted), family level 0.05). Everything else in the plan is unchanged.
- Caps: Qwen USD 3.0, Sol USD 1.5, not to be raised. A cap that stops a run is reported as a stopped run.
- Seeds unchanged (shuffle 20261701, bootstrap 20261702). Additional reported items: per-judge change from X50 to X80 with and without the sentence, with 95 percent intervals, and repeated-record counts.
