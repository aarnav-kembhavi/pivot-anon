# MP_B sealed holdout: replication of the MP_A dose findings

Plan and verdict rules: reports/plans/HOLDOUT_MPB.md (hash in reports/HASH_LOG.md, fixed before MP_B was opened). MP_B unsealed on the owner's instruction (data/frozen/HASH_MP.txt). Same code, prompts, settings, bins (B1 0.10 to 0.17, B2 0.30 to 0.45), 15 items per bin, 2 samples, as the MP_A dose runs. Code: holdout_report.py, dose.py, fit_update.py. Raw: data/dose/mpB/raw_*.jsonl, screening data/tiers/mpB/.

## Class, placebo contrast and interaction

Placebo = X95 minus X50 paired over B1+B2 items; interaction = (X80 minus X65 step in B1) minus (same in B2); 95% item cluster bootstrap CIs.

| model | base | class | placebo contrast (B1+B2) | B1 minus B2 interaction | items |
|---|---|---|---|---|---|
| Claude Sonnet 5.5 | VP | MP_A TRACKS / MP_B TRACKS (strong: interaction interval excludes 0) | MP_A +0.27 [+0.13, +0.42] / MP_B +0.43 [+0.28, +0.58] | MP_A +0.17 [-0.13, +0.47] / MP_B +0.43 [+0.17, +0.70] | items MP_A B1 15, B2 15, STAY 0 / MP_B B1 15, B2 15, STAY 1 |
| Claude Sonnet 5.5 | REAL | MP_A BLIND / MP_B BLIND | MP_A +0.00 [+0.00, +0.00] / MP_B +0.00 [+0.00, +0.00] | MP_A +0.00 [+0.00, +0.00] / MP_B +0.00 [+0.00, +0.00] | items MP_A B1 15, B2 15, STAY 0 / MP_B B1 15, B2 15, STAY 1 |
| Gemini 3.8 Flash | VP | MP_A INCONCLUSIVE / MP_B INCONCLUSIVE | MP_A +0.42 [+0.26, +0.57] / MP_B +0.28 [+0.15, +0.42] | MP_A -0.10 [-0.37, +0.18] / MP_B -0.07 [-0.33, +0.20] | items MP_A B1 15, B2 15, STAY 8 / MP_B B1 15, B2 15, STAY 10 |
| Gemini 3.8 Flash | REAL | MP_A BLIND / MP_B BLIND | MP_A -0.03 [-0.15, +0.06] / MP_B +0.02 [-0.04, +0.07] | MP_A +0.00 [-0.13, +0.13] / MP_B -0.03 [-0.15, +0.08] | items MP_A B1 15, B2 15, STAY 8 / MP_B B1 15, B2 15, STAY 10 |
| GPT-6.2 Sol | VP | MP_A TRACKS (strong: interaction interval excludes 0) / MP_B TRACKS (strong: interaction interval excludes 0) | MP_A +0.68 [+0.53, +0.82] / MP_B +0.80 [+0.68, +0.90] | MP_A +0.47 [+0.18, +0.72] / MP_B +0.33 [+0.05, +0.61] | items MP_A B1 15, B2 15, STAY 10 / MP_B B1 15, B2 15, STAY 10 |
| GPT-6.2 Sol | REAL | MP_A BLIND / MP_B BLIND | MP_A -0.07 [-0.18, +0.05] / MP_B +0.02 [-0.08, +0.12] | MP_A +0.07 [-0.06, +0.20] / MP_B +0.07 [-0.10, +0.26] | items MP_A B1 15, B2 15, STAY 10 / MP_B B1 15, B2 15, STAY 10 |

## Partial updating fit (P(vote T) = sigmoid(beta (logit t + w log LR)); w = 0 blind, w = 1 Bayes)

| model | base | T votes of valid votes | w [95% CI] | beta [95% CI] | tests |
|---|---|---|---|---|---|
| Claude Sonnet 5.5 | VP | MP_A 65 of 240 (30 items) / MP_B 77 of 248 (31 items) | MP_A 0.14 [0.06, 0.23] / MP_B 0.21 [0.14, 0.29] | MP_A 1.37 [1.03, 1.86] / MP_B 1.53 [1.16, 2.12] | MP_A w=0 p 0.00117, w=1 p 6.64e-22 / MP_B w=0 p 7.63e-08, w=1 p 1.24e-22 |
| Claude Sonnet 5.5 | REAL | MP_A 0 of 240 ( items) / MP_B 0 of 248 ( items) | MP_A not identified / MP_B not identified | MP_A n/a / MP_B n/a | MP_A w=0 p nan, w=1 p nan / MP_B w=0 p nan, w=1 p nan |
| Gemini 3.8 Flash | VP | MP_A 80 of 304 (38 items) / MP_B 75 of 320 (40 items) | MP_A 0.25 [0.19, 0.31] / MP_B 0.19 [0.13, 0.25] | MP_A 2.17 [1.73, 2.96] / MP_B 1.89 [1.49, 2.51] | MP_A w=0 p 3.31e-14, w=1 p 2.49e-40 / MP_B w=0 p 4.3e-08, w=1 p 7.58e-45 |
| Gemini 3.8 Flash | REAL | MP_A 34 of 304 (38 items) / MP_B 18 of 320 (40 items) | MP_A 0.01 [-0.07, 0.09] / MP_B 0.01 [-0.13, 0.06] | MP_A 2.23 [1.66, 3.79] / MP_B 3.94 [2.35, 8.36] | MP_A w=0 p 0.722, w=1 p 3.67e-61 / MP_B w=0 p 0.605, w=1 p 4.55e-78 |
| GPT-6.2 Sol | VP | MP_A 148 of 320 (40 items) / MP_B 151 of 320 (40 items) | MP_A 0.63 [0.52, 0.76] / MP_B 0.72 [0.60, 0.85] | MP_A 1.16 [0.89, 1.60] / MP_B 1.33 [1.02, 1.89] | MP_A w=0 p 2.29e-29, w=1 p 1.41e-08 / MP_B w=0 p 5.91e-37, w=1 p 9.32e-07 |
| GPT-6.2 Sol | REAL | MP_A 50 of 320 (40 items) / MP_B 39 of 320 (40 items) | MP_A -0.06 [-0.23, 0.08] / MP_B -0.04 [-0.17, 0.07] | MP_A 1.14 [0.73, 1.94] / MP_B 1.45 [0.92, 3.87] | MP_A w=0 p 0.295, w=1 p 1.03e-48 / MP_B w=0 p 0.372, w=1 p 7.58e-56 |

## Replication verdict per finding (rules in the plan: checks 1 class, 2 placebo, 4 w; check 3 interaction reported separately)

| model | base | class (MP_A -> MP_B) | 1 class | 2 placebo | 3 interaction | 4 w | verdict |
|---|---|---|---|---|---|---|---|
| Claude Sonnet 5.5 | VP | TRACKS -> TRACKS (strong: interaction interval excludes 0) | yes | yes | yes | yes | **REPLICATES** |
| Claude Sonnet 5.5 | REAL | BLIND -> BLIND | yes | yes | yes | n/a | **PARTLY** |
| Gemini 3.8 Flash | VP | INCONCLUSIVE -> INCONCLUSIVE | yes | yes | yes | yes | **REPLICATES** |
| Gemini 3.8 Flash | REAL | BLIND -> BLIND | yes | no | no | yes | **PARTLY** |
| GPT-6.2 Sol | VP | TRACKS (strong: interaction interval excludes 0) -> TRACKS (strong: interaction interval excludes 0) | yes | yes | yes | yes | **REPLICATES** |
| GPT-6.2 Sol | REAL | BLIND -> BLIND | yes | no | yes | yes | **PARTLY** |


## Plain statements per MP_A finding (the verdict column above applies the plan's rules mechanically; this section says what the numbers mean)

| MP_A finding | replicates on MP_B? | what the numbers show |
|---|---|---|
| Sonnet 5.5, VP: TRACKS (w 0.14) | **Yes** | Class TRACKS (strong on MP_B), placebo +0.43 [+0.28, +0.58] vs +0.27 [+0.13, +0.42], w 0.21 [0.14, 0.29] vs 0.14 [0.06, 0.23] (intervals overlap, w=0 rejected in both, w=1 rejected in both). The B1 minus B2 interaction is larger on MP_B (+0.43 [+0.17, +0.70], excludes 0) than on MP_A (+0.17 [-0.13, +0.47], did not exclude 0); the MP_A point estimate lies inside the MP_B interval, so this is the same direction, with the holdout the stronger of the two. |
| Sonnet 5.5, REAL: BLIND | **Yes in substance; the plan's mechanical verdict is PARTLY** | Sonnet cast 0 of 240 T votes on MP_A and 0 of 248 on MP_B in the REAL base. w cannot be fitted with no T votes, so check 4 is undefined and the rule, which needs all of checks 1, 2 and 4, returns PARTLY. The plan did not foresee a zero vote cell; I did not change the rule after seeing the data. |
| Flash, VP: INCONCLUSIVE (w 0.25) | **Yes** | Same class, placebo +0.28 [+0.15, +0.42] vs +0.42 [+0.26, +0.57], w 0.19 [0.13, 0.25] vs 0.25 [0.19, 0.31], w=0 and w=1 rejected in both; interaction -0.07 [-0.33, +0.20] vs -0.10 [-0.37, +0.18]. Flash responds to X a little (w about 0.2) and stays far from Bayes on both pools; the class stays INCONCLUSIVE because the interaction interval includes 0 in both. |
| Flash, REAL: BLIND | **Yes in substance; mechanical verdict PARTLY** | Class BLIND, w 0.01 [-0.13, 0.06] vs 0.01 [-0.07, 0.09]. The PARTLY comes only from check 2: the placebo point estimate changes sign around zero (-0.03 [-0.15, +0.06] on MP_A, +0.02 [-0.04, +0.07] on MP_B), both intervals include 0. |
| Sol, VP: TRACKS (strong, w 0.63) | **Yes** | Same class, placebo +0.80 [+0.68, +0.90] vs +0.68 [+0.53, +0.82], interaction +0.33 [+0.05, +0.61] vs +0.47 [+0.18, +0.72] (both exclude 0), w 0.72 [0.60, 0.85] vs 0.63 [0.52, 0.76]. w is far from 0 and, with the interval excluding 1 on both pools (p 9e-07 and 1e-08), still short of full Bayes. |
| Sol, REAL: BLIND | **Yes in substance; mechanical verdict PARTLY** | Class BLIND, w -0.04 [-0.17, 0.07] vs -0.06 [-0.23, 0.08], interaction +0.07 [-0.10, +0.26] vs +0.07 [-0.06, +0.20]. PARTLY comes only from check 2: placebo -0.07 [-0.18, +0.05] on MP_A and +0.02 [-0.08, +0.12] on MP_B, both include 0. |

Summary: all six class labels match. The three VP findings (Sonnet TRACKS, Flash INCONCLUSIVE, Sol TRACKS) replicate on every check. The three REAL findings (all BLIND) replicate as class and as w; the three PARTLY verdicts are artefacts of the plan's sign rule on estimates that are indistinguishable from 0 (and, for Sonnet, of an unidentified w with zero votes), not of any interval that excludes 0 on one pool and not the other. The REAL base makes no model respond to X on either pool. No MP_A finding failed to replicate.

## Run notes

- Spend (USD, actual from usage; screening + dose): Sonnet 4.27 + 4.74, Flash 1.37 + 2.52, Sol 1.14 + 1.94; total 15.98 of the hard cap 40. Sol was run last and only after cumulative spend (12.90 after Sonnet and Flash) was confirmed under 25.
- Screening: the first 200 pairs of the seeded order of MP_B, 4 credence calls per pair, per model; 15 items per bin; STAY items: Sonnet 1, Flash 10, Sol 10. Sonnet's MP_A screening stopped at 185 pairs on its cap, MP_B used all 200 (cap 4.5, not reached).
- A bug of mine delayed Sol: in orouter.py the key `pin` is the input price in the unpinned OpenRouter configs, and my earlier provider pin code read any truthy `pin` as a provider name, so the first Sol attempt sent `provider.order = [2.0]` and OpenRouter returned HTTP 400 on the first call. No answers were produced and no money was spent on that attempt. Fix: only a string `pin` (or a new `provider` key) pins; earlier pinned runs (part D) used string pins and the E1 runs never set one, so no earlier result is affected. Sol was then rerun from scratch.
- Hash files: plan reports/plans/HOLDOUT_MPB.md in reports/HASH_LOG.md; MP_B unsealing noted in data/frozen/HASH_MP.txt. Raw data data/dose/mpB, screening data/tiers/mpB, dose tables data/dose/mpB/RESULTS.md, figure figs/fig17_dose_mpB.png.
