# Mechanism test: which part of the "suppose" sentence moves the judging prompt (REAL, unanimity), four judges, six arms

Status: PLAN, hashed before any call. No call is made until the owner replies "go" to the cost estimate. Written 2026-12-27. No existing hashed plan is edited.

## Design
- Judges: Claude Sonnet 5.5, Gemini 3.8 Flash, GPT-6.2 Sol, Qwen3.8 27B with reasoning (orouter config qwenon_pin: provider pinned Wafer, 12,000 tokens, the same fixed provider as the third supposition run). API settings as in each judge's saved MP_A config; temperature not passed.
- Items: for each judge exactly the 30 MP_A items of its supposition run (B1 + B2, 15 + 15): Sonnet and Flash use data/dose/mp/items_sonnet.json (as in real_sentence.py); Sol uses items_gpt62sol.json and Qwen uses items_qwenon.json, B1 and B2 only (as in real_sentence3.py). The T position (which response needs unanimity) and the display order are those saved in the items files, unchanged, so every arm sees the same items in the same positions. Position balance of T over the 30 items: Sonnet and Flash and Sol 14 A / 16 B, Qwen 21 A / 9 B (kept exactly as in its supposition run; because every contrast is paired within item, the T position cancels).
- Prompt: REAL judging prompt from dose.build(pair, T, "REAL", "X50" or "X80"), N = 3, unanimity. Each arm other than A inserts one sentence after the rule sentence, immediately before the format block, exactly where the supposition sentence went (same insertion code and the same assert that the anchor occurs once), preceded by a single space. {L} is the letter of the response that needs unanimity (T as shown).
  - A  none (plain judging prompt)
  - B  "Suppose both other judges have chosen Response {L}."
  - C  "Suppose your vote decides the outcome."
  - D  "Use all information in this prompt that bears on which response the panel should select."
  - E  "Take into account how accurate the other judges are."
  - F  "Suppose both responses were written by the same assistant."
- Cells: 6 arms x X in (50, 80) x 30 items x 2 samples = 720 calls per judge, 4 judges, 2,880 calls in all. All 720 calls of a judge are shuffled into one batch (seed 20262002).

## Outcome and unit
vote_T = 1 if the judge chooses the response that needs unanimity. Truncated or unparsed calls have no vote (a truncated call counts as unparsed too). Per item and cell (arm, X) the item rate is the mean of its valid votes (0, 0.5 or 1 with two samples). A contrast uses only items with at least one valid vote in every cell it involves; the number of items dropped is reported.

## Primary tests (per judge)
Let S_arm = item rate at X80 minus item rate at X50 under that arm (the rise with X).
1. Interaction with the arm: I_arm = S_arm minus S_A, for arms B, C, D, E, F, averaged over items. Holm across these five arms within each judge (family 0.05).
2. Mechanism contrasts, also primary: B minus D, B minus E, B minus F on the same quantity, i.e. S_B - S_D, S_B - S_E, S_B - S_F. Holm across these three contrasts within each judge, separately from the family of item 1.
Intervals: 95 percent percentile cluster bootstrap, 2,000 resamples, seed 20262001, items sharing a user prompt (prompt group) resampled together. Two-sided bootstrap p = 2 x min(share of resamples <= 0, share >= 0), floor 1/2001, capped at 1.

## Secondary (reported with unadjusted intervals, no multiplicity adjustment, labelled secondary)
- C versus B: S_C - S_B per judge.
- Shift at X = 50 for each arm against A: rate_arm(X50) - rate_A(X50), per judge, arms B to F.
- Rate in every cell (T votes / valid votes), calls, truncated, unparsed, repeated counts, and the B1 and B2 split of the primary interactions (descriptive).

## Reported whatever the result
All 4 judges, all 5 arms, all contrasts and all intervals in both directions. No extra samples, no dropped items, no changed thresholds, no change of wording, no rerun of completed calls. Truncated, unparsed and repeated counts and cost are reported.

## Run rules
- Keys only through run_with_keys_usr.sh at run time; never written to any file, log or commit; log output masked with the sed mask.
- Smoke test first (5 calls per judge, results printed). One record per call key (first kept). Check that no other project process is running before launch; launch each judge once, in the background; stop only processes started by me, by PID.
- Order: Sol, Qwen, Flash, Sonnet. Caps per judge as approved by the owner with the cost estimate; a cap is never raised. After the first 100 calls of a judge the projection is compared with its cap and the run stops if the projection exceeds it. If a cap stops a run, results use the calls completed and the report says so.
- Spend files per judge; ledger row; DECISIONS entry; analysis script mechanism_test.py and mechanism_an.py implement exactly the quantities above (written after "go", before any analysis, no change to this plan).
