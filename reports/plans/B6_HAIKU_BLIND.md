# Blind recoding of the 93 Sonnet switch answers by Haiku (2026-12-26), owner approved ("yeah do it")
- Answers: the 93 Sonnet voter-framing answers with vote T among the 408 in data/final/B6/recoded.jsonl (45 set "codes", 48 set "x8095"), using the saved blind_text (VERDICT and P(A better) lines and closing choice sentences already removed by b6_run.blind).
- Coder: Claude Haiku 5.5, rubric v2 prompt (human_check2.PROMPT), same call procedure as b6_run.py (max_tokens 2000, retry 4000 if unparsed). One call per answer, 93 calls, one record per (set, key), no reruns.
- Output data/final/B6/haiku_blind.jsonl; report: pivotal (a) share with counts overall and by set, next to Sonnet verdict-visible 50/93, Sonnet blind 36/93, Haiku v2 visible 71/93; agreement with Sonnet blind.
- Cap USD 0.50 (cost priced conservatively at 2/10 per million tokens). Keys from environment only. Nothing pushed. 5-call smoke first.

Amendment 2026-12-26 (after the 5-call smoke, before the other 88 calls): priced at the project Haiku rate (0.1 in, 0.5 out per million, panel3.MODELS['haiku']) instead of the conservative 2/10; the smoke spend of 0.053 was priced at 2/10. Cap stays USD 0.50 and is not raised.
