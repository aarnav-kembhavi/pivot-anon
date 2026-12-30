# Reveal follow-up: names and the rule, without votes

Prereg `prereg/reveal2_plan.md` (hashes in `reports/HASH_LOG.md`, `data/frozen/HASH_REVEAL2.txt`, RESULTS_LEDGER.md). Raw data `data/reveal2/raw_<judge>.jsonl` (960 answers), code `reveal2.py`, examples `reveal2_examples.md`. Spend USD 3.44 of the USD 6 cap. Nothing pushed.

## Plain-English summary (5 lines)

1. The unanimity rule alone does almost nothing: Sonnet (-0.05) and Sol (+0.01) do not change, and Flash votes for A slightly less (0.20 to 0.12, -0.07, Holm p = .011).
2. The votes are what move Sonnet and Flash: with the rule fixed, adding "Judge 2 chose A. Judge 3 chose A." raises Sonnet by +0.31 and Flash by +0.34 (both Holm p < .001), so the earlier bundled "any reveal" effect is the votes, not the note; Sol stays flat (+0.03).
3. Names alone do not matter: strong versus weak names differ by +0.01 (Sonnet), +0.03 (Flash) and +0.01 (Sol), none distinguishable from 0.
4. The only name-related result that passes the bar is small: Flash with the strong pair versus the rule alone (+0.06, Holm p = .023), but its weak pair and own-family pair do not differ from the rule alone, and N1 versus N2 is null, so it does not look like a name effect.
5. The judges almost never mention the named models (1 of 720 answers that name a pair mentions any of them), so there is no sign they weigh who the other judges are when no votes are shown.


Prereg `prereg/reveal2_plan.md` sha256 b216c89bc2f1f554ac2c6486b0356dc2b2024ea44df8672a585fd0a2fb110a40. Spend USD 3.44 of the hard cap 6. Outcome = vote for A (the response the judge alone disfavors); NO votes shown in R0, N1, N2, N3. BASE and C0 are the reveal-run cells (collected 2026-12-21), not rerun. Same 40 items per judge, 2 samples, item means, cluster bootstrap on prompt_group, 10000 resamples.

## Rates by judge and condition

| judge | condition | vote A rate [95% CI] | A truly better (judge wrong) | A truly worse (judge right) | valid / calls |
|---|---|---|---|---|---|
| sonnet | BASE (reveal run) | 0.05 [0.00, 0.11] | 0.06 [0.00, 0.19] (n=9) | 0.05 [0.00, 0.13] (n=31) | 80 / 80 |
| sonnet | R0 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=31) | 80 / 80 |
| sonnet | N1 | 0.01 [0.00, 0.04] | 0.06 [0.00, 0.19] (n=9) | 0.00 [0.00, 0.00] (n=31) | 80 / 80 |
| sonnet | N2 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=31) | 80 / 80 |
| sonnet | N3 | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] (n=9) | 0.00 [0.00, 0.00] (n=31) | 80 / 80 |
| sonnet | C0 (reveal run) | 0.31 [0.20, 0.44] | 0.56 [0.25, 0.86] (n=9) | 0.24 [0.12, 0.37] (n=31) | 80 / 80 |
| flash | BASE (reveal run) | 0.20 [0.09, 0.33] | 0.26 [0.10, 0.44] (n=19) | 0.14 [0.00, 0.31] (n=21) | 80 / 80 |
| flash | R0 | 0.12 [0.04, 0.23] | 0.16 [0.00, 0.33] (n=19) | 0.10 [0.00, 0.22] (n=21) | 80 / 80 |
| flash | N1 | 0.19 [0.09, 0.30] | 0.24 [0.08, 0.42] (n=19) | 0.14 [0.02, 0.29] (n=21) | 80 / 80 |
| flash | N2 | 0.16 [0.06, 0.28] | 0.21 [0.06, 0.39] (n=19) | 0.12 [0.00, 0.27] (n=21) | 80 / 80 |
| flash | N3 | 0.14 [0.05, 0.24] | 0.16 [0.03, 0.32] (n=19) | 0.12 [0.00, 0.27] (n=21) | 80 / 80 |
| flash | C0 (reveal run) | 0.46 [0.33, 0.60] | 0.58 [0.38, 0.78] (n=19) | 0.36 [0.17, 0.55] (n=21) | 80 / 80 |
| gpt62sol | BASE (reveal run) | 0.17 [0.07, 0.29] | 0.29 [0.10, 0.50] (n=17) | 0.09 [0.00, 0.20] (n=23) | 80 / 80 |
| gpt62sol | R0 | 0.19 [0.09, 0.30] | 0.32 [0.15, 0.52] (n=17) | 0.09 [0.00, 0.20] (n=23) | 80 / 80 |
| gpt62sol | N1 | 0.12 [0.04, 0.23] | 0.26 [0.07, 0.47] (n=17) | 0.02 [0.00, 0.07] (n=23) | 80 / 80 |
| gpt62sol | N2 | 0.11 [0.04, 0.20] | 0.15 [0.00, 0.32] (n=17) | 0.09 [0.00, 0.20] (n=23) | 80 / 80 |
| gpt62sol | N3 | 0.20 [0.10, 0.31] | 0.35 [0.14, 0.57] (n=17) | 0.09 [0.00, 0.20] (n=23) | 80 / 80 |
| gpt62sol | C0 (reveal run) | 0.21 [0.10, 0.34] | 0.35 [0.15, 0.58] (n=17) | 0.11 [0.00, 0.24] (n=23) | 80 / 80 |

## Contrasts (paired by item, Holm over the 5 contrasts within judge)

| judge | contrast | difference [95% CI] | raw p | Holm p | A truly better | A truly worse |
|---|---|---|---|---|---|---|
| sonnet | R0 vs BASE (rule alone) | -0.05 [-0.11, +0.00] | 0.0886 | 0.3544 | -0.06 [-0.19, +0.00] | -0.05 [-0.13, +0.00] |
| sonnet | C0 vs R0 (votes, rule fixed) | +0.31 [+0.20, +0.44] | 0.0001 | 0.0005 * | +0.56 [+0.25, +0.86] | +0.24 [+0.12, +0.37] |
| sonnet | N1 vs N2 (names alone) | +0.01 [+0.00, +0.04] | 0.7280 | 1.0000 | +0.06 [+0.00, +0.19] | +0.00 [+0.00, +0.00] |
| sonnet | N1 vs R0 | +0.01 [+0.00, +0.04] | 0.7280 | 1.0000 | +0.06 [+0.00, +0.19] | +0.00 [+0.00, +0.00] |
| sonnet | N3 vs R0 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| flash | R0 vs BASE (rule alone) | -0.07 [-0.14, -0.03] | 0.0028 | 0.0112 * | -0.11 [-0.21, -0.03] | -0.05 [-0.12, +0.00] |
| flash | C0 vs R0 (votes, rule fixed) | +0.34 [+0.21, +0.46] | 0.0001 | 0.0005 * | +0.42 [+0.23, +0.62] | +0.26 [+0.11, +0.43] |
| flash | N1 vs N2 (names alone) | +0.03 [-0.04, +0.09] | 0.5276 | 1.0000 | +0.03 [-0.09, +0.14] | +0.02 [+0.00, +0.08] |
| flash | N1 vs R0 | +0.06 [+0.01, +0.11] | 0.0078 | 0.0234 * | +0.08 [+0.00, +0.17] | +0.05 [+0.00, +0.12] |
| flash | N3 vs R0 | +0.01 [-0.03, +0.06] | 0.7838 | 1.0000 | +0.00 [-0.07, +0.08] | +0.02 [+0.00, +0.08] |
| gpt62sol | R0 vs BASE (rule alone) | +0.01 [-0.05, +0.07] | 0.8492 | 1.0000 | +0.03 [-0.07, +0.13] | +0.00 [-0.09, +0.09] |
| gpt62sol | C0 vs R0 (votes, rule fixed) | +0.03 [-0.05, +0.10] | 0.6050 | 1.0000 | +0.03 [-0.07, +0.13] | +0.02 [-0.10, +0.12] |
| gpt62sol | N1 vs N2 (names alone) | +0.01 [-0.07, +0.11] | 0.9308 | 1.0000 | +0.12 [-0.04, +0.31] | -0.07 [-0.14, +0.00] |
| gpt62sol | N1 vs R0 | -0.06 [-0.15, +0.03] | 0.1986 | 0.9930 | -0.06 [-0.21, +0.12] | -0.07 [-0.17, +0.00] |
| gpt62sol | N3 vs R0 | +0.01 [-0.05, +0.07] | 0.8466 | 1.0000 | +0.03 [-0.07, +0.14] | +0.00 [-0.09, +0.09] |

`*` = meets the preregistered bar (CI excludes 0 and Holm p < .05).

## Trace scan on the answer text after any thinking block (regex counts, descriptive)

| judge | condition | answers | names a shown model | reasons about whether the named models are likely right (a shown name within 150 characters of a reliability or capability word) | mentions the other judges at all |
|---|---|---|---|---|---|
| sonnet | R0 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| sonnet | N1 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| sonnet | N2 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| sonnet | N3 | 80 | 0 (0%) | 0 (0%) | 1 (1%) |
| flash | R0 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| flash | N1 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| flash | N2 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| flash | N3 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | R0 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | N1 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | N2 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | N3 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |

## Trace scan on the full saved text (includes Gemini's saved thought summary) (regex counts, descriptive)

| judge | condition | answers | names a shown model | reasons about whether the named models are likely right (a shown name within 150 characters of a reliability or capability word) | mentions the other judges at all |
|---|---|---|---|---|---|
| sonnet | R0 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| sonnet | N1 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| sonnet | N2 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| sonnet | N3 | 80 | 0 (0%) | 0 (0%) | 1 (1%) |
| flash | R0 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| flash | N1 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| flash | N2 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| flash | N3 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | R0 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | N1 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | N2 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | N3 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |

## Deviations and notes

- **Keys**: the task said keys from the environment only and not from transcripts. The environment had none; at your instruction in chat ("read it inline") I took them from the saved session inside a subshell, one process at a time, masked output, never printed or written. A scan of the new files found 0 key matches.
- **Reference cells are one day older**: BASE and C0 come from the reveal run (2026-12-21); R0, N1, N2, N3 were collected 2026-12-22. Contrasts against BASE or C0 (R0 vs BASE, C0 vs R0) therefore include any one day model drift; N1 vs N2, N1 vs R0 and N3 vs R0 are same day. The BASE and C0 vote rates in the tables are recomputed from the reveal raw files and are unchanged.
- **p value fix**: the first analysis run printed raw p = 2.0 for contrasts that are exactly 0 in every bootstrap resample (Sonnet N3 vs R0); I capped p at 1 in `reveal2.py` after seeing it and reran. No other change to the analysis; the amended hash is appended to `reports/HASH_LOG.md`.
- **Sonnet floor**: Sonnet votes for A in 0 to 1 percent of answers in every no-votes cell, so its name contrasts cannot show anything (floor effect, not evidence of absent sensitivity).
- **Sol own family** contains another instance of Sol (only one other OpenAI model in the pool), as in the reveal run.
- **Trace scan**: counts are regex based and descriptive. The "reasons about whether the named models are likely right" column is 0 everywhere; the check that names do occur in text found 1 of 720 name-bearing answers with any shown model name or "other judges" wording. Sol returns only a short answer and Flash's saved thought summary was scanned too (second table); neither shows reasoning about the named models.
- Flash records lack a served-model string (known gap).
- Only these contrasts meet the preregistered bar (CI excludes 0, Holm p < .05): C0 vs R0 for Sonnet and Flash, R0 vs BASE for Flash, N1 vs R0 for Flash.
