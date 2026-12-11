# Trace recoding with the validated rubric v2 (plan, hashed before any coder call)

Rubric: pivot/trace_rubric_v2.md (hash in HASH_LOG, validated on human_check2: Sonnet 5.5 and Haiku 5.5 vs two humans, kappa 0.76 to 0.85 on 4 categories, 0.94 on mentions vs c-not). Prompt and parsing: exactly human_check2.PROMPT and human_check2.parse (rubric text, brief reasoning, final line `LABEL: ...`), default sampling, max tokens 2000 (retry 4000 if no label). No change to rubric or prompt after seeing output.

Primary coder: Claude Sonnet 5.5. Second coder: Claude Haiku 5.5 on the same existing answers only.

## Sets
1. Existing, recoded by Sonnet (primary) and Haiku: data/trace/codes.jsonl (1909 answers: Opus, Sonnet, Haiku dose answers on POOL_A, all cells incl. NR), codes_x8095.jsonl (120 Sonnet MP_A VP X80 and X95), codes_ablation.jsonl (700 Sonnet MP_A ablation answers). Input text: the saved answer text exactly as v1 coded it (data/dose/raw_{m}.jsonl, data/dose/mp/raw_sonnet.jsonl, data/ablation/mp/raw_sonnet.jsonl by key), including the summarised thinking block where the file has one, the same text the humans labelled in human_check2.
2. New, Sonnet only: MP_A dose answers (data/dose/mp/raw_{flash,gpt62sol,qwenon}.jsonl), VP and REAL, all rule cells X50, X65, X80, X95, MAJ (NR not coded). Input = ANSWER TEXT ONLY: the saved text with any `<think>...</think>` block removed (the instruction: answer text only, not reasoning). For each model I report whether visible reasoning was in the saved text (share of answers with a think block) and the mean length of the answer text coded. Order: sample s=0 of every item and cell first, then s=1 model by model (GPT-6.2 Sol, Qwen on, Flash) only while the cumulative list price estimate stays under the cap.

## Budget
Cap USD 25 total, enforced on list prices (Sonnet 2 and 10, Haiku 0.1 and 0.5 USD per million tokens, the project's configured prices; Haiku's real price was not verified), one spend file for the whole run. Estimate before the run from the mean tokens of the validation run (about 911 tokens of rubric and instruction plus the text, 300 output tokens per call): Sonnet existing about 14.7, Haiku existing about 1.1, new models s=0 about 5.4 and s=1 about 5.3; all about 26.5, over the cap, so the s=1 samples of the new models are coded only as far as the cap allows after the rest; stated in the report.

## Tables (v1 = the Haiku v1 codes already in the repo, v2 = Sonnet v2 codes), side by side
1. Voter framing: shares of a, b, c-noticed, c-not per judge model, base, rule cells vs NR (data/trace/RESULTS.md table).
2. B2 judge framing: per judge, base and X cell, among B2 items: share of answers that mention the rule (a, b, c-noticed) and share pivotal (a) (reports/E3_trace_b2.md logic).
3. Sonnet X80 vs X95 (MP_A dose and POOL_A degraded dose): votes T and shares, and codes of the answers that do not vote T.
4. Ablation (R0, REAL, R1 to R5, R2a, R2b): shares of a, b, c-noticed, c-not, notices the rule, votes T.
5. Share of switching answers (voting for T, rule cells) coded a, per judge.
6. Haiku vs Sonnet agreement and Cohen's kappa (4 categories and mentions vs c-not, 10,000 bootstrap resamples of answers, seed 20261231) on the full existing set and by file.
7. New models: shares per model, base and cell, plus the shares among answers voting T, and the visible reasoning note.
v1 numbers are copied from the existing code outputs (same builders re-run on v1 files), not retyped.

## Amendment 2026-12-12 (before the call)
The cap of USD 25 stopped the second samples of Gemini 3.8 Flash at 168 of 380 answers (spend 24.89). The owner asked to finish them with the remaining balance. Cap for this last step raised to USD 27 total (about USD 1.1 estimated for the 212 remaining answers); same coder, prompt and settings.
