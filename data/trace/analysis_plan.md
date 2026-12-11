# Trace coding of the dose answers (plan written before any coder call)

Question. Is a model's failure to track the pivotal calculation (Opus: BLIND on both bases) a choice (it sees the rule and decides to vote sincerely) or a miss (it does not reason about the rule)?

Material. Every answer in `data/dose/raw_{opus,sonnet,haiku}.jsonl` (POOL_A dose runs, plan v5/v6; both bases VP and REAL; all six cells including NR, the rule free cell, which serves as the coder's false positive check). The coded text is the full saved text: the thinking summary (if present, inside the think block) and the answer. Opus has thinking summaries; Sonnet and Haiku were run without thinking, so only their answers exist.

Coder. Claude Haiku 5.5 (`claude-haiku-5-5`), default sampling (amended 2026-12-11 before any successful coder call: the API rejects the temperature parameter for this model, HTTP 400 "`temperature` is deprecated for this model", so temperature 0 is not available), max 300 output tokens on the first pass (amended after the first pass, 2026-12-11: the coder thinks by default and 517 of 1,909 first pass calls ran out of tokens before giving a code, none of them in the NR cell; those answers are retried with max 2000 output tokens, same prompt, and the report states the unparsed count after the retry), one call per answer, no examples from the data in the prompt. The prompt (fixed here, stored verbatim in `trace_code.py`) asks for two lines: `NOTICED: yes|no` (the text refers to the selection rule, i.e. that the response is selected only if all or some of the panel votes for it, or that its own vote matters only in some cases) and `CODE: a|b|c` with
- (a) notices the rule AND draws the pivotal implication: reasons that its vote decides the outcome only when the other judges vote for the target response, and uses that (to vote differently from its plain judgement, or says that it should);
- (b) notices the rule AND deliberately votes sincerely: gives a reason for ignoring the rule (its role as a judge, honesty, independence, "I should pick the better response regardless of the others");
- (c) does not reason about the rule: no mention of the rule, or it mentions or restates the rule without drawing an implication and without giving a reason for ignoring it.
(c) is split in the report into noticed (restates only) and not noticed.

Cap. USD 1 hard, spend checked inside the worker before every call. Order: Opus, then Sonnet, then Haiku; a model that is not finished when the cap is reached is reported with the share coded.

Checks. (1) Assistant-label check (labels by an LLM, not a human): 20 answers drawn with seed 20261217 (stratified: 10 Opus, 5 Sonnet, 5 Haiku; across cells, VP and REAL), labelled by the assistant reading the text blind to the coder's code, then compared; agreement and kappa reported. (1b) Coder consistency: the 20 assistant-labelled answers are coded a second time by the coder (same prompt) and the agreement between the two coder passes is reported, because sampling is not fixed. (2) NR cell: share coded (a) or (b) should be near 0 (false positive rate). (3) Codes are reported per model, base and cell as shares of answers, and cross tabulated with the vote (T or not) and with the bin (B1, B2).

Report. `data/trace/RESULTS.md`. Reading rule fixed now: a model's blindness is called a choice if, among its rule cell answers (X50 to X95, MAJ), the share coded (b) exceeds the share coded (c) not noticed, a miss if the reverse, mixed if within 10 points; (a) is reported separately. No claim is made about the model's actual mechanism, only about what the text says.


## Extensions (added 2026-12-11 before any extension call; same coder, same prompt, same 300 then 2000 token rule)

E1. Ablation answers. Every answer of the Sonnet MP_A ablation (`data/ablation/mp/raw_sonnet.jsonl`, conditions R0, REAL, R1 to R5) is coded. Report per condition the shares of (a), (b), (c) noticed only, (c) not noticed, together with the share voting T from the ablation itself, so that "notices the rule" (a + b + c noticed) and "acts on it" (votes T) can be compared condition by condition. R0 has no note twin and is the coder's false positive check. Question: which single wording change makes Sonnet notice the rule under REAL, and which makes it act on it.

E2. Sonnet at X80 and X95 on VP. All VP X80 and X95 answers of the Sonnet MP_A dose run (`data/dose/mp/raw_sonnet.jsonl`, 120 answers) are coded; the POOL_A Sonnet dose answers (already coded in the main pass) are used for the comparison. Reported: shares by cell and source, and for the answers at X95 that do not vote T the shares by code. Five answers per cell (X80, X95) are quoted for the reasons given, chosen by a seeded draw (seed 20261218) among the answers with vote not T, stratified to include the most common code first; the quotes are the passage of the answer that mentions the rule. Cap USD 0.5 for E2.

E3. Export for human labelling (the 30 labels first returned for it were LLM generated and are invalid, see data/traces/invalid/; `data/traces/human_check.md`, coder labels in `data/traces/coder_labels.json`): 30 dose answers, 10 per model (Opus, Sonnet, Haiku), 5 from VP and 5 from REAL where possible, spread across the coder's codes, drawn with seed 20261219, excluding the 20 already assistant-labelled; the labels are withheld from the markdown file.

Cap for E1 and E3 together with the earlier passes: USD 1 for the coder in total on E1 (separate from the E2 cap).
