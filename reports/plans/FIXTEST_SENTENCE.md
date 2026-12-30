# Panel test with "Suppose both other judges have chosen Response {U}." (2026-12-26, owner approved A only)

Hashed before any call. Owner decisions: {T} is U, the response that needs unanimity (the fix test's U); caps in total USD 7.65, never raised; plan B (payoff sentence) NOT approved and not run.

## Design
- Items: the same 150 MP_A pairs with a human majority as the fix test (data/fixtest/items.json copied unchanged to data/fixtest_sent/items.json; U orientation as there).
- Judges and settings: the fix test's five, unchanged settings (screen.make_live, same configs, DeepSeek V4 Flash unpinned as before): claude-sonnet-5-5, gemini-3.8-flash, claude-haiku-5-5, openai/gpt-6-luna (OpenRouter, reasoning off, 3000 tokens), deepseek/deepseek-v4-flash (OpenRouter, reasoning off, 3000 tokens, unpinned).
- Prompt: the fix test's REAL judging prompt at X=80 (fixtest.build, arm S). Arm PLAIN = that prompt unchanged, rerun fresh in this batch (the old S votes are NOT used). Arm SENT = the same prompt with " Suppose both other judges have chosen Response {U}." appended to the last paragraph before the answer-format block (the same insertion as real_sentence.py; asserted to occur once).
- Calls: 150 items x 2 arms x 2 samples = 600 per judge, 3,000 in all. All 600 calls of a judge are shuffled into one batch (seed 20261801). A 5-call smoke test per judge first (counted in the 600). One record per call key (tid, arm, sample), first record kept, completed keys never recalled; lock file per judge; no other project process running at launch (checked).
- Caps (USD, per judge, not to be raised; a cap stop is reported): Sonnet 5.0, Flash 2.0, Haiku 0.30, Luna 0.20, DeepSeek Flash 0.15 (total 7.65). After 100 calls the run stops if the projection exceeds the cap.
- Order: DeepSeek Flash, Luna, Haiku, Flash, Sonnet. Keys from the environment only.

## Analysis (same machinery as the fix test A2/A3, final_a2.py; no change of rule after data)
- Unit: the ten panels = all 10 three-judge subsets of the five judges. A panel's output for an item is the vote of the panel under the rule (unanimity: all three vote U; majority: at least two). Panel correct = it selects the human-majority response. Votes from sample 0 of each judge are used for the primary (as the fix test does); sample 1 is run as an identical replicate and reported; both are shown.
- Items with any missing vote (truncated or unparsed) in any judge or arm for the sample analysed are dropped (as the fix test's "new" set); the number dropped is reported. Compared only with the PLAIN arm of this batch.
- Balanced accuracy = 0.5 x accuracy on items where the human majority is U + 0.5 x accuracy on items where it is not U; panel accuracy averaged over the ten panels per item.
- PRIMARY: balanced panel accuracy under unanimity, SENT minus PLAIN, paired over items, 95 percent percentile cluster bootstrap over prompt groups (10,000 resamples, seed 20261302).
- SECONDARY: the same under majority; per rule and arm the wrong approval rate (panel approves U when the human majority is not U) and wrong rejection rate (panel rejects U when the human majority is U); each judge's share of votes for U and vote accuracy against the human majority (both samples pooled), per arm, with truncated and unparsed counts; the break-even cost ratio between policies as in A3 (pairs: majority/PLAIN vs unanimity/SENT, unanimity/SENT vs unanimity/PLAIN, majority/PLAIN vs unanimity/PLAIN, majority/SENT vs unanimity/SENT, majority/SENT vs majority/PLAIN), bootstrap median and 95 percent interval, valid resamples, and shares with a zero or negative denominator.
- Report every result whatever it shows; truncated, unparsed and repeated record counts; cost per judge.
