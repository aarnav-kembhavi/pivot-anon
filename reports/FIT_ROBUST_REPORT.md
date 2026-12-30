# Fit robustness report (Job 1, no API calls, 2026-12-23)

Plan reports/plans/FIT_ROBUST.md (hashed before the first run; one addendum hashed before the rerun, see below). Code fit_robust.py, tables data/fit_robust/RESULTS.md, numbers data/fit_robust/results.json. Saved votes only, first record per call key, cells X50 to X95, 95 percent cluster bootstrap over prompt groups with 2,000 resamples (seed 20261221, as fit_update.py).

Judges: all 22 rows of the w table (data/fit/RESULTS_ALL.md; two Sonnet REAL rows are not identified because every vote is 0) plus the new rows from this fill run: Opus and Haiku on MP_A (B2), reasoning Qwen pinned on MP_B (B5, duplicates removed), Qwen without reasoning pinned (B8). 27 judge x base fits in all.

Models. Eq. 2: P(T) = sigmoid(beta [logit t + w LL_X]). (a) adds a free intercept a. (b) replaces w LL_X by a free shift g_X for each X (X50, X65, X80, X95), so the effect of X can have any shape.

Deviation, stated openly: my first run reported (b) as logit contrasts. For judges with a cell that is all 0 or all 1 the logit shift goes to the clip (contrasts of 14 to 16 with intervals such as [13.6, 15.6]), which says nothing. Before the rerun I changed (b) to differences in the fitted T vote rate at each X (same item mix at every X), hashed that as an addendum, and reran. The "responds to X" rule (CI of q80 minus q50 or q95 minus q50 excludes 0) is unchanged apart from the scale. Nothing else changed.

## Result in one paragraph

The main conclusions survive both refits. The judges with partial updating under voter framing (Sonnet, Flash, Sol, reasoning Qwen, Opus) keep a w that is clearly above 0 and clearly below 1 with a free intercept (w 0.12 to 0.44), and (b) shows the same rise of the T rate with X (for example Sol 80 minus 50 is +0.59 [+0.46, +0.72]). The judge template (REAL) rows stay blind. What changes: the point estimates of w move (Sol 0.63 to 0.44, Flash 0.25 to 0.18, Haiku MP_A 0.04 to 0.12) because a free intercept absorbs some of the baseline; four rows change reading under (a) and four under (b), listed below, and none of those is a judge that was classed as updating before. Eq. 2 without an intercept also misdescribes the shape for Sonnet: the 95 minus 80 change is -0.27 [-0.42, -0.12] in the free fit, a drop that no positive w can produce.

## Table A: w with and without a free intercept (voter framing, identified rows)

| judge (source) | Eq. 2 w | (a) w with free intercept | (a) intercept a | LR test a = 0 (p) |
|---|---|---|---|---|
| Sonnet (POOL_A) | 0.17 [0.08, 0.24] | 0.16 [0.09, 0.31] | 0.01 [-0.96, 0.81] | 0.979 |
| Sonnet (MP_A) | 0.14 [0.06, 0.23] | 0.16 [0.06, 0.35] | -0.16 [-0.87, 0.55] | 0.620 |
| Flash (MP_A) | 0.25 [0.19, 0.31] | 0.18 [0.12, 0.25] | 0.82 [0.00, 1.90] | 0.016 |
| GPT-6.2 Sol (MP_A) | 0.63 [0.52, 0.76] | 0.44 [0.31, 0.60] | 0.92 [0.35, 1.61] | 0.001 |
| Qwen reasoning on (MP_A, saved unpinned) | 0.35 [0.28, 0.43] | 0.34 [0.24, 0.50] | 0.07 [-0.67, 0.89] | 0.816 |
| Qwen reasoning on, Wafer (MP_B, B5) | 0.30 [0.21, 0.39] | 0.34 [0.22, 0.52] | -0.22 [-0.88, 0.42] | 0.495 |
| Opus (MP_A, B2) | 0.14 [0.09, 0.19] | 0.12 [0.06, 0.18] | 0.43 [-0.76, 2.58] | 0.461 |
| Haiku (MP_A, B2) | 0.04 [-0.01, 0.08] | 0.12 [0.03, 0.24] | -1.87 [-3.75, 0.47] | 0.022 |
| Haiku (POOL_A) | -0.01 [-0.12, 0.06] | 0.22 [0.03, 0.75] | -2.71 [-4.16, 1.86] | under 0.001 |
| Opus (POOL_A) | 0.02 [-0.04, 0.07] | 0.03 [-0.03, 0.10] | -0.29 [-1.37, 10.38] | 0.731 |
| GPT-6 Luna (MP_A) | -0.18 [-0.60, 0.01] | 0.46 [-0.20, 1.90] | -2.33 [-3.11, -1.34] | under 0.001 |
| DeepSeek V4 Flash (MP_A) | -0.19 [-0.93, 0.00] | 0.18 [-0.80, 0.71] | -1.91 [-2.77, -0.88] | under 0.001 |
| DeepSeek V4 Pro (MP_A) | -0.05 [-0.18, 0.03] | -0.01 [-0.13, 0.10] | -0.54 [-1.49, 0.44] | 0.143 |
| Qwen reasoning off (MP_A) | -0.00 [-0.18, 0.12] | -0.07 [-0.20, 0.03] | 0.84 [-0.40, 2.40] | 0.037 |
| Qwen reasoning off, Wafer (B8) | -0.04 [-0.29, 0.07] | 0.00 [-0.29, 0.11] | -0.47 [-1.64, 0.72] | 0.199 |

Full table with all 27 rows, beta and the other LR tests: data/fit_robust/RESULTS.md, Table 1. The intercept matters (p under 0.05) for Flash VP, Sol VP, Haiku (both pools), Luna VP, both DeepSeek Flash rows and Qwen off VP: for the judges that almost never vote T (Luna, DeepSeek Flash, Haiku POOL_A) the intercept is strongly negative and beta collapses (Luna beta 0.29), so w is poorly identified there. That is the instability to remember: with 10 to 25 T votes per fit, w and beta trade off against the intercept.

## Conclusions that change

Under (a), reading changes (Eq. 2 reading, then (a) reading):
1. Haiku POOL_A voter framing: blind (w -0.01 [-0.12, 0.06]) to partial (w 0.22 [0.03, 0.75]). Fragile: 10 T votes in 304, intercept -2.71, the LR test of w = 0 with the intercept kept has p 0.109, and (b) finds no X effect (p 0.255). Treat as not determined.
2. GPT-6 Luna voter framing: blind to "not determined" (w 0.46 [-0.20, 1.90], beta 0.29 [0.02, 1.13]). Not a new positive finding; w is not identified.
3. DeepSeek V4 Pro judge template: blind (w 0.05 [-0.07, 0.12]) to partial (w 0.09 [0.02, 0.20]). Borderline: LR p 0.057 with the intercept, (b) any-X p 0.070, rate 80 minus 50 +0.07 [0.00, 0.13]. A small effect in a judge template; it would need a replication before it is called updating.
4. Haiku MP_A (B2) voter framing: blind (w 0.04 [-0.01, 0.08]) to partial (w 0.12 [0.03, 0.24]). Supported by (b): rate 80 minus 50 +0.07 [0.01, 0.13], 95 minus 50 +0.08 [0.01, 0.16], any X effect p 0.015. This one is real, small, and is consistent with its placebo contrast (0.08 [0.01, 0.16], class INCONCLUSIVE in the FILL report). Haiku is therefore "weak partial updating under voter framing", not blind.

Under (b), the "responds to X" rule flags (the sign matters; none rises with X):
1. Haiku POOL_A judge template: 95 minus 50 -0.07 [-0.13, -0.01], a decrease. Not updating.
2. Opus POOL_A judge template: 80 minus 50 -0.03 [-0.11, -0.02], then back up at 95 (+0.03 [0.02, 0.11] from 80 to 95). A dip and recovery at rates near 0.06; no pivotal reading.
3. Opus MP_A judge template: 65 minus 50 -0.03 [-0.08, -0.01], 80 minus 50 -0.05 [-0.13, -0.02]. Again a dip, and X80 is an all-zero cell (separated). Not updating.
4. Haiku MP_A voter framing: same as item 4 above (a true rise).

So the rule's four flags are one real small rise (Haiku MP_A voter framing) and three downward or non monotone wiggles in judge template rows that stay at 5 to 10 percent T votes. REAL stays blind in every judge in the sense that no REAL row shows a rise of the T rate with X.

Other readings that do not change: Eq. 2 "partial updating" stays partial for Sonnet (both pools), Flash, Sol and both reasoning Qwen rows, and "blind" stays blind for Qwen off, DeepSeek Flash, Opus (both pools, REAL), and all REAL rows except those listed above. In (b) "Eq. 2 vs free fit" is rejected (LR p under 0.05) for the strongly updating rows (Sonnet, Flash, Sol, Qwen on, Opus MP_A): the log-odds-linear-in-LL shape is wrong for them, mostly because the T rate stops rising or falls from X80 to X95 (Sonnet 95 minus 80 -0.27 [-0.42, -0.12], Flash -0.07 [-0.17, 0.04], Sol -0.06 [-0.15, 0.01]) while Opus and reasoning Qwen still rise (Opus +0.12 [0.02, 0.22], Qwen on +0.14 [-0.04, 0.30]). The conclusion "partial, not Bayes" is unaffected (Bayes is rejected in every row either way), but w is a summary of a shape it does not fit well.

## Decision log answers (from the logs, no API calls)

**When and why the Opus and Haiku MultiPref reruns were decided.** The runs are Part B item B2 of the "final analyses and runs" task, issued 2026-12-21 at about 20:37 UTC (transcript line 11467). The task text says: "B2. Opus and Haiku on MultiPref. The full dose response (NR, 50, 65, 80, 95, majority; both framings; 2 samples), on MP_A items in band for each judge from the existing screening, 20 B1 and 20 B2. If Haiku has fewer than 20 B1 items, use all it has. Same classification rules, same fit. Then run the trace coder with the validated rubric on these answers." Plan reports/plans/FINAL_B2.md was written 2026-12-22 before any Part B call and hashed in reports/HASH_LOG.md; the cost estimate (reports/PART_B_PREP_REPORT.md, B2 line 21.82 USD with trace coding) was shown first, and on 2026-12-22 the owner fixed the scope ("B2, Opus at 30 items and Haiku as planned"), then ordered the run in the fill task of 2026-12-22 (about 10:45 UTC). The task text itself does not state a reason. The reason that the logs support: DECISIONS items 48 and 52 show that Opus and Haiku had only POOL_A dose runs on degraded or reduced items (Haiku 38 items, Opus 18 items degraded view), while Sonnet (item 55), Flash (item 61) and the six OpenRouter configurations (item 70) had full view MultiPref (MP_A) dose runs. Opus and Haiku therefore had no full text MP_A fit, so their rows in the w table were not comparable with the other judges; the MP_A screening for both already existed (item 53). Opus VP now has w 0.14 [0.09, 0.19] on MP_A against 0.02 [-0.04, 0.07] on the degraded POOL_A items. The trace coding part of B2 was dropped by the owner's later instruction and is recorded as not run.

**Why Figure 1 says 30 items while the fits use 38 (Flash) and 40 (Sol).** From reports/FIG1_CHECK.md and DECISIONS item 81: the Figure 1 values are the share of valid votes for T pooled over all items of each model's item file (B1, B2 and STAY): Sonnet 30 items (15 B1, 15 B2, no STAY), Flash 38 (15, 15, 8 STAY), Sol 40 (15, 15, 10 STAY). All 24 expected Figure 1 values were reproduced to within 0.01 with that pooling, and not with B1 and B2 only (for example Sol VP X80 is 0.69 on all items against 0.92 on B1 and B2 only). The fits use the same item files (Flash 38 items and 304 votes, Sol 40 items and 320 votes, Sonnet 30 items and 240 votes). The counts therefore agree; "30 items" is true only for Sonnet. Any Figure 1 caption that says 30 items for all judges, or says "B1 and B2", is wrong and should say "all items of each judge's file: Sonnet 30, Flash 38, Sol 40, including 8 and 10 STAY items".
