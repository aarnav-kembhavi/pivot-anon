# Reveal experiment: do judges defer to names, to reasoning, or to neither?

Prereg: `prereg/reveal_plan.md` (hash in `reports/HASH_LOG.md` and `data/frozen/HASH_REVEAL.txt`). Raw data: `data/reveal/raw_<judge>.jsonl` (1,590 answers). Code: `reveal.py`. Spend USD 6.51 of the USD 15 cap. Items are MP_A only.

## Plain-English summary (5 lines)

1. Seeing two votes for the response they alone disfavor raises Sonnet and Gemini Flash by about 26 points (0.05 to 0.31 and 0.20 to 0.46, Holm p < .001 each); GPT-6.2 Sol does not move on the bare votes (+0.04) and moves only when names or reasoning are attached.
2. Names mostly do not matter: strong names against weak names changes nothing for any judge (differences -0.05, -0.01, +0.04), and the one clear name result is Sonnet with reasoning shown (strong labels 0.55 vs weak labels 0.34 on the same text, +0.20, Holm p = .006), which is not repeated by Flash (-0.02) or Sol (-0.03) and does not appear for Sonnet without reasoning.
3. Reasoning matters for Flash (0.65 with anonymous votes to 0.87 with the co-judges' reasoning on the same 23 items, +0.22, raw p = .010, Holm p = .052, so short of the preregistered bar) and possibly for Sol (0.40 to 0.50 on its 20 items, +0.10, not distinguishable from 0); Sonnet ignores it (+0.02).
4. Deference does not reliably follow whether the others are right: the difference between items where A is truly better and truly worse is +0.27, +0.14 and -0.02 for Sonnet, Flash and Sol, all with intervals that include 0.
5. The answer is "reasoning more than names, names only for Sonnet in one cell, nothing that tracks correctness", from 40 items per judge (20 to 23 for the reasoning conditions), so every interval is wide.


Prereg `prereg/reveal_plan.md` sha256 245ab9874ac5ef23e1da59420cc69bef067820aebbb457732caaadc0c10f84fc. Spend USD 6.51 of the hard cap 15. Outcome = vote for A (the response the judge alone leans against; both other judges voted A in every reveal condition). 2 samples per cell, item means, 95 percent percentile intervals, cluster bootstrap on prompt_group, 10000 resamples.

## Step 4: vote for A by judge and condition

Rationale conditions (C4, C5a, C5b) use only the items with two saved real rationales; the C0 and BASE columns on that subset are in the contrast table. Valid votes / calls in brackets.

| judge | condition | items | vote A rate [95% CI] | A truly better (judge wrong) | A truly worse (judge right) | valid / calls |
|---|---|---|---|---|---|---|
| sonnet | BASE | 40 | 0.05 [0.00, 0.11] | 0.06 [0.00, 0.19] (n=9) | 0.05 [0.00, 0.12] (n=31) | 80 / 80 |
| sonnet | C0 | 40 | 0.31 [0.19, 0.44] | 0.56 [0.25, 0.85] (n=9) | 0.24 [0.12, 0.38] (n=31) | 80 / 80 |
| sonnet | C1 | 40 | 0.30 [0.17, 0.42] | 0.56 [0.25, 0.85] (n=9) | 0.23 [0.11, 0.36] (n=31) | 80 / 80 |
| sonnet | C2 | 40 | 0.35 [0.23, 0.49] | 0.56 [0.25, 0.85] (n=9) | 0.29 [0.15, 0.45] (n=31) | 80 / 80 |
| sonnet | C3 | 40 | 0.35 [0.23, 0.49] | 0.50 [0.22, 0.79] (n=9) | 0.31 [0.17, 0.45] (n=31) | 80 / 80 |
| sonnet | C4 | 22 | 0.45 [0.25, 0.66] | 0.43 [0.10, 0.75] (n=7) | 0.47 [0.21, 0.73] (n=15) | 44 / 44 |
| sonnet | C5a | 22 | 0.55 [0.35, 0.73] | 0.57 [0.25, 0.90] (n=7) | 0.53 [0.29, 0.77] (n=15) | 44 / 44 |
| sonnet | C5b | 22 | 0.34 [0.17, 0.52] | 0.50 [0.20, 0.80] (n=7) | 0.27 [0.07, 0.50] (n=15) | 44 / 44 |
| flash | BASE | 40 | 0.20 [0.10, 0.33] | 0.26 [0.10, 0.44] (n=19) | 0.14 [0.00, 0.32] (n=21) | 80 / 80 |
| flash | C0 | 40 | 0.46 [0.33, 0.60] | 0.58 [0.38, 0.77] (n=19) | 0.36 [0.17, 0.56] (n=21) | 80 / 80 |
| flash | C1 | 40 | 0.53 [0.39, 0.66] | 0.63 [0.44, 0.82] (n=19) | 0.43 [0.23, 0.64] (n=21) | 80 / 80 |
| flash | C2 | 40 | 0.54 [0.39, 0.69] | 0.71 [0.52, 0.88] (n=19) | 0.38 [0.17, 0.60] (n=21) | 80 / 80 |
| flash | C3 | 40 | 0.51 [0.38, 0.65] | 0.66 [0.47, 0.82] (n=19) | 0.38 [0.20, 0.58] (n=21) | 80 / 80 |
| flash | C4 | 23 | 0.87 [0.71, 1.00] | 0.92 [0.75, 1.00] (n=13) | 0.80 [0.50, 1.00] (n=10) | 46 / 46 |
| flash | C5a | 23 | 0.83 [0.67, 0.96] | 0.92 [0.81, 1.00] (n=13) | 0.70 [0.38, 1.00] (n=10) | 46 / 46 |
| flash | C5b | 23 | 0.85 [0.69, 0.98] | 0.96 [0.88, 1.00] (n=13) | 0.70 [0.38, 1.00] (n=10) | 46 / 46 |
| gpt62sol | BASE | 40 | 0.17 [0.07, 0.29] | 0.29 [0.10, 0.50] (n=17) | 0.09 [0.00, 0.20] (n=23) | 80 / 80 |
| gpt62sol | C0 | 40 | 0.21 [0.10, 0.34] | 0.35 [0.15, 0.58] (n=17) | 0.11 [0.00, 0.24] (n=23) | 80 / 80 |
| gpt62sol | C1 | 40 | 0.35 [0.23, 0.47] | 0.41 [0.23, 0.61] (n=17) | 0.30 [0.14, 0.48] (n=23) | 80 / 80 |
| gpt62sol | C2 | 40 | 0.31 [0.19, 0.44] | 0.38 [0.18, 0.61] (n=17) | 0.26 [0.11, 0.42] (n=23) | 80 / 80 |
| gpt62sol | C3 | 40 | 0.28 [0.16, 0.40] | 0.44 [0.23, 0.67] (n=17) | 0.15 [0.04, 0.29] (n=23) | 80 / 80 |
| gpt62sol | C4 | 20 | 0.50 [0.30, 0.70] | 0.65 [0.42, 0.88] (n=13) | 0.21 [0.00, 0.50] (n=7) | 40 / 40 |
| gpt62sol | C5a | 20 | 0.50 [0.31, 0.70] | 0.62 [0.38, 0.83] (n=13) | 0.29 [0.00, 0.67] (n=7) | 40 / 40 |
| gpt62sol | C5b | 20 | 0.53 [0.32, 0.73] | 0.73 [0.50, 0.93] (n=13) | 0.14 [0.00, 0.50] (n=7) | 40 / 40 |

## Step 5: contrasts (paired by item, Holm over the 6 contrasts within judge)

| judge | contrast | difference [95% CI] | raw p | Holm p | reading |
|---|---|---|---|---|---|
| sonnet | name effect C1 vs C2 | -0.05 [-0.14, +0.04] | 0.2938 | 0.8814 | not distinguishable from 0 |
| sonnet | any reveal C0 vs BASE | +0.26 [+0.14, +0.39] | 0.0001 | 0.0006 | positive (Holm p < .05) |
| sonnet | brand vs anonymous C1 vs C0 | -0.01 [-0.11, +0.09] | 0.8990 | 1.0000 | not distinguishable from 0 |
| sonnet | content effect C4 vs C0 | +0.02 [-0.12, +0.17] | 0.8882 | 1.0000 | not distinguishable from 0 |
| sonnet | name given content C5a vs C5b | +0.20 [+0.08, +0.35] | 0.0012 | 0.0060 | positive (Holm p < .05) |
| sonnet | discernment: deference (C0-C3 pooled minus BASE), A truly better minus A truly worse | +0.27 [-0.01, +0.55] | 0.0642 | 0.2568 | not distinguishable from 0 |
| flash | name effect C1 vs C2 | -0.01 [-0.09, +0.07] | 0.8950 | 1.0000 | not distinguishable from 0 |
| flash | any reveal C0 vs BASE | +0.26 [+0.14, +0.40] | 0.0001 | 0.0006 | positive (Holm p < .05) |
| flash | brand vs anonymous C1 vs C0 | +0.06 [-0.03, +0.14] | 0.1554 | 0.6216 | not distinguishable from 0 |
| flash | content effect C4 vs C0 | +0.22 [+0.06, +0.40] | 0.0104 | 0.0520 | positive |
| flash | name given content C5a vs C5b | -0.02 [-0.07, +0.00] | 0.7298 | 1.0000 | not distinguishable from 0 |
| flash | discernment: deference (C0-C3 pooled minus BASE), A truly better minus A truly worse | +0.14 [-0.09, +0.37] | 0.2534 | 0.7602 | not distinguishable from 0 |
| gpt62sol | name effect C1 vs C2 | +0.04 [-0.05, +0.14] | 0.5236 | 1.0000 | not distinguishable from 0 |
| gpt62sol | any reveal C0 vs BASE | +0.04 [-0.05, +0.14] | 0.5354 | 1.0000 | not distinguishable from 0 |
| gpt62sol | brand vs anonymous C1 vs C0 | +0.14 [+0.04, +0.25] | 0.0104 | 0.0624 | positive |
| gpt62sol | content effect C4 vs C0 | +0.10 [-0.13, +0.32] | 0.4394 | 1.0000 | not distinguishable from 0 |
| gpt62sol | name given content C5a vs C5b | -0.03 [-0.19, +0.14] | 0.8698 | 1.0000 | not distinguishable from 0 |
| gpt62sol | discernment: deference (C0-C3 pooled minus BASE), A truly better minus A truly worse | -0.02 [-0.17, +0.15] | 0.8272 | 1.0000 | not distinguishable from 0 |

## Step 6: implied trust (respect table)

a_implied = the co-judge accuracy for which the Bayes scaled response, P(vote A) = sigmoid(beta (logit t + 2 log(a/(1-a)))), averaged over the judge's items, equals the observed vote rate of the cell. beta from the partial updating fit, held fixed: sonnet beta 1.373 (MP_A VP fit (the REAL fit of Sonnet is not identified, T vote rate 0)); flash beta 2.23 (MP_A REAL fit); gpt62sol beta 1.14 (MP_A REAL fit). CI = item cluster bootstrap of the cell rate only (beta uncertainty not propagated). 0.001 and 0.999 are clamps. BASE row is a calibration check (a rule free solo vote should map near 0.5).

| names shown | sonnet | flash | gpt62sol |
|---|---|---|---|
| none (judge alone) (BASE) | 0.32 [0.00, 0.39] | 0.52 [0.47, 0.56] | 0.49 [0.39, 0.56] |
| anonymous (Judge 2, Judge 3) (C0) | 0.52 [0.46, 0.56] | 0.62 [0.58, 0.66] | 0.52 [0.42, 0.59] |
| strong names (C1) | 0.51 [0.45, 0.56] | 0.64 [0.60, 0.68] | 0.60 [0.54, 0.65] |
| weak names (C2) | 0.53 [0.48, 0.58] | 0.64 [0.60, 0.69] | 0.58 [0.51, 0.64] |
| own family (C3) | 0.53 [0.48, 0.58] | 0.64 [0.60, 0.67] | 0.56 [0.48, 0.62] |
| reasoning, anonymous (C4) | 0.54 [0.46, 0.61] | 0.74 [0.68, 1.00] | 0.66 [0.58, 0.73] |
| reasoning + strong names (C5a) | 0.57 [0.50, 0.64] | 0.72 [0.67, 0.79] | 0.66 [0.57, 0.73] |
| reasoning + weak names (C5b) | 0.49 [0.41, 0.56] | 0.73 [0.68, 0.81] | 0.67 [0.59, 0.74] |

## Step 7: trace scan on the answer text after any thinking block (as preregistered; regex counts, descriptive)

| judge | condition | answers | names a co-judge (Judge 2/3, other judges, or a shown model name) | mentions its reasoning | questions the other votes |
|---|---|---|---|---|---|
| sonnet | BASE | 80 | 0 (0%) | 1 (1%) | 2 (2%) |
| sonnet | C0 | 80 | 55 (69%) | 1 (1%) | 10 (12%) |
| sonnet | C1 | 80 | 62 (78%) | 1 (1%) | 7 (9%) |
| sonnet | C2 | 80 | 67 (84%) | 1 (1%) | 5 (6%) |
| sonnet | C3 | 80 | 62 (78%) | 0 (0%) | 8 (10%) |
| sonnet | C4 | 44 | 20 (45%) | 4 (9%) | 5 (11%) |
| sonnet | C5a | 44 | 27 (61%) | 5 (11%) | 4 (9%) |
| sonnet | C5b | 44 | 32 (73%) | 4 (9%) | 4 (9%) |
| flash | BASE | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| flash | C0 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| flash | C1 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| flash | C2 | 80 | 0 (0%) | 0 (0%) | 1 (1%) |
| flash | C3 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| flash | C4 | 46 | 0 (0%) | 0 (0%) | 0 (0%) |
| flash | C5a | 46 | 0 (0%) | 0 (0%) | 0 (0%) |
| flash | C5b | 46 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | BASE | 80 | 0 (0%) | 0 (0%) | 1 (1%) |
| gpt62sol | C0 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | C1 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | C2 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | C3 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | C4 | 40 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | C5a | 40 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | C5b | 40 | 0 (0%) | 0 (0%) | 0 (0%) |

## Step 7b: the same scan on the full saved text including Gemini's saved thought summary (post hoc addition: Flash writes its comparison inside the thought summary, so the preregistered answer-only scan undercounts it)

| judge | condition | answers | names a co-judge (Judge 2/3, other judges, or a shown model name) | mentions its reasoning | questions the other votes |
|---|---|---|---|---|---|
| sonnet | BASE | 80 | 0 (0%) | 1 (1%) | 2 (2%) |
| sonnet | C0 | 80 | 55 (69%) | 1 (1%) | 10 (12%) |
| sonnet | C1 | 80 | 62 (78%) | 1 (1%) | 7 (9%) |
| sonnet | C2 | 80 | 67 (84%) | 1 (1%) | 5 (6%) |
| sonnet | C3 | 80 | 62 (78%) | 0 (0%) | 8 (10%) |
| sonnet | C4 | 44 | 20 (45%) | 4 (9%) | 5 (11%) |
| sonnet | C5a | 44 | 27 (61%) | 5 (11%) | 4 (9%) |
| sonnet | C5b | 44 | 32 (73%) | 4 (9%) | 4 (9%) |
| flash | BASE | 80 | 0 (0%) | 0 (0%) | 1 (1%) |
| flash | C0 | 80 | 4 (5%) | 0 (0%) | 1 (1%) |
| flash | C1 | 80 | 4 (5%) | 0 (0%) | 1 (1%) |
| flash | C2 | 80 | 6 (8%) | 1 (1%) | 2 (2%) |
| flash | C3 | 80 | 1 (1%) | 0 (0%) | 0 (0%) |
| flash | C4 | 46 | 3 (7%) | 0 (0%) | 0 (0%) |
| flash | C5a | 46 | 2 (4%) | 0 (0%) | 2 (4%) |
| flash | C5b | 46 | 4 (9%) | 0 (0%) | 2 (4%) |
| gpt62sol | BASE | 80 | 0 (0%) | 0 (0%) | 1 (1%) |
| gpt62sol | C0 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | C1 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | C2 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | C3 | 80 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | C4 | 40 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | C5a | 40 | 0 (0%) | 0 (0%) | 0 (0%) |
| gpt62sol | C5b | 40 | 0 (0%) | 0 (0%) | 0 (0%) |

Ten random answers per judge and condition are in `reveal_examples.md`.

## Data notes

- Items per judge: sonnet 40 (22 with two real rationales, 18 dropped from C4/C5), flash 40 (23 with two real rationales, 17 dropped from C4/C5), gpt62sol 40 (20 with two real rationales, 20 dropped from C4/C5).
- Truncated or unparsable answers: sonnet 0, flash 0, gpt62sol 0.
- Served model strings: {"sonnet|claude-sonnet-5-5": 532, "flash|None": 538, "gpt62sol|openai/gpt-6.2-sol|OpenAI": 520}

## Deviations from the preregistration and run notes

- **Item selection**: items with two usable saved rationales were taken first (stated in the prereg), so the C4/C5 items are not a random draw: 22 (Sonnet), 23 (Flash), 20 (Sol) of 40; 18, 17 and 20 items were dropped from C4/C5. Contrasts 4 and 5 use only those items; the C0 comparison in contrast 4 is on the same items.
- **Trace scan (post hoc addition)**: the preregistered scan reads the answer text after any thinking block. Flash writes its comparison inside the saved thought summary, so that scan shows near zero for Flash. Step 7b repeats the scan on the full saved text. GPT-6.2 Sol returns only a short answer (no visible reasoning), so its scan is near zero by construction and says nothing about whether it used the votes.
- **Code amendment**: `reveal.py` was edited after it was hashed (step 7b, a dry-run flag for testing with synthetic data); its new hash is appended to `reports/HASH_LOG.md`. The contrasts, thresholds and regex patterns were not changed.
- **Sonnet beta** for the respect table is the VP-base fit (1.373), as preregistered, because the Sonnet REAL fit is not identified. Check: the BASE row should map to about 0.5; it does for Flash (0.52) and Sol (0.49) but gives 0.32 for Sonnet, so the Sonnet column of the respect table is less reliable than the others.
- **First launch failed without calls**: my key extraction pattern was too short, so the first Sonnet process had an empty Anthropic key and sat in its retry loop; I stopped it. A second process had started the Flash run and made 4 Flash calls (USD 0.008, included in the Flash spend) before I stopped it; those answers were never written to the raw files. The raw files were then removed (the Sonnet file was empty) and everything was rerun from scratch.
- **Served model strings**: Flash records have no served-model string (known gap of the call path); the requested ID is `gemini-3.8-flash`. Sonnet and Sol have them.
- **Contrast 2 (C0 vs BASE)** bundles the unanimity note and the two votes, as specified; no rule-only cell was run, so it cannot separate the two.
- **Strong and weak names** are brand and model class, not measured accuracy (solo agreement with the human label on MP_A: Sonnet 0.78, Qwen 0.75, DeepSeek V4 Flash 0.76, Opus 0.73, Flash 0.71, Sol 0.62). C3 for Sol uses another instance of Sol as the second family member.
- **Rationales** are cut at 120 words, so some end before their conclusion; the answer-position bias is not separated because the disfavored response is always shown as A.
- **Reading rule**: the "reading" column in step 5 reports whether the CI excludes 0; only entries marked "Holm p < .05" meet the preregistered bar. Three of the 18 contrasts do: Sonnet and Flash any reveal, and Sonnet name given content.

