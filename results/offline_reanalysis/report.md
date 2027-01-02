# Exploratory (post hoc) offline re-analysis after the main analyses. No model calls. No hashed plan file edited.

Intervals: 95% cluster bootstrap, 2000 resamples, fixed seeds, clusters = prompt groups (items sharing a prompt are resampled together). Every result is reported whatever its direction.

## 1. Prompt-by-X interaction (primary measure): (voting rise X50 to X80) minus (judging rise X50 to X80)

Runs: exactly those behind Table 14 (B1+B2 items only, X50 and X80 cells; main = MP_A runs with pinned DeepSeek Pro, Qwen off VP from the pinned 12,000 token run and REAL from the pinned 3,000 token run; holdout = MP_B). VP = voting prompt, REAL = judging prompt. Per item: mean vote at X80 minus mean at X50, under each prompt; only items with valid votes under both prompts at both X cells enter (so the VP rise, the REAL rise and their difference use the same items). Item level interaction = VP rise minus REAL rise. Within a pool every draw resamples prompt groups once and applies the same draw to all ten judges (so shared items stay shared); the average over ten is the mean of the ten per-judge means.

### main (MP_A): rise in T rate from X50 to X80 (B1+B2)

| judge | items | voting rise (VP) | judging rise (REAL) | interaction (VP minus REAL) |
|---|---|---|---|---|
| Claude Sonnet 5.5 | 30 | +0.533 [+0.391, +0.667] | +0.000 [+0.000, +0.000] | **+0.533 [+0.391, +0.667]** |
| Claude Opus 5.5 | 30 | +0.183 [+0.077, +0.304] | -0.050 [-0.136, +0.000] | **+0.233 [+0.115, +0.370]** |
| Claude Haiku 5.5 | 38 | +0.066 [+0.012, +0.141] | +0.000 [-0.038, +0.037] | **+0.066 [+0.000, +0.163]** |
| Gemini 3.8 Flash | 30 | +0.500 [+0.333, +0.667] | -0.033 [-0.120, +0.038] | **+0.533 [+0.333, +0.744]** |
| GPT-6.2 Sol | 30 | +0.783 [+0.652, +0.903] | -0.017 [-0.111, +0.089] | **+0.800 [+0.654, +0.943]** |
| GPT-6 Luna | 30 | +0.050 [-0.058, +0.177] | -0.017 [-0.109, +0.067] | **+0.067 [-0.069, +0.214]** |
| DeepSeek V4 Pro (pinned) | 30 | -0.050 [-0.153, +0.045] | -0.117 [-0.222, -0.022] | **+0.067 [-0.069, +0.225]** |
| DeepSeek V4 Flash | 30 | +0.017 [-0.077, +0.121] | -0.033 [-0.103, +0.031] | **+0.050 [-0.080, +0.174]** |
| Qwen off | 10 | -0.100 [-0.333, +0.000] | +0.000 [+0.000, +0.000] | **-0.100 [-0.333, +0.000]** |
| Qwen on | 29 | +0.500 [+0.352, +0.661] | +0.017 [-0.039, +0.080] | **+0.483 [+0.324, +0.643]** |
| **average of the ten** | | +0.248 [+0.208, +0.289] | -0.025 [-0.046, -0.005] | **+0.273 [+0.228, +0.322]** |

Linear probability model, main (MP_A), all ten judges pooled: vote_T ~ prompt(VP=1) + X80 + prompt x X80 + item fixed effects (one per judge x item), SE clustered by item (G = 109 distinct items, 2290 votes; G/(G-1) small-cluster factor; normal 95% interval).

| term | coefficient [95% CI] | SE |
|---|---|---|
| prompt (VP vs REAL, within item; absorbed level) | -0.075 [-0.108, -0.041] | 0.017 |
| X80 vs X50 (REAL rise) | -0.026 [-0.048, -0.004] | 0.011 |
| **prompt x (X=80 vs 50)** | +0.291 [+0.234, +0.347] | 0.029 |

Per judge LPM interaction coefficient (same specification, SE clustered by item):

| judge | prompt x (X80 vs 50) [95% CI] |
|---|---|
| Claude Sonnet 5.5 | +0.533 [+0.393, +0.674] |
| Claude Opus 5.5 | +0.233 [+0.103, +0.364] |
| Claude Haiku 5.5 | +0.066 [-0.018, +0.150] |
| Gemini 3.8 Flash | +0.533 [+0.329, +0.738] |
| GPT-6.2 Sol | +0.800 [+0.654, +0.946] |
| GPT-6 Luna | +0.067 [-0.072, +0.206] |
| DeepSeek V4 Pro (pinned) | +0.066 [-0.081, +0.213] |
| DeepSeek V4 Flash | +0.050 [-0.077, +0.177] |
| Qwen off | -0.100 [-0.296, +0.096] |
| Qwen on | +0.472 [+0.303, +0.641] |

### holdout (MP_B): rise in T rate from X50 to X80 (B1+B2)

| judge | items | voting rise (VP) | judging rise (REAL) | interaction (VP minus REAL) |
|---|---|---|---|---|
| Claude Sonnet 5.5 | 30 | +0.500 [+0.348, +0.652] | +0.000 [+0.000, +0.000] | **+0.500 [+0.348, +0.652]** |
| Claude Opus 5.5 | 30 | +0.267 [+0.125, +0.417] | -0.050 [-0.135, +0.000] | **+0.317 [+0.173, +0.468]** |
| Claude Haiku 5.5 | 28 | +0.036 [-0.056, +0.146] | +0.000 [+0.000, +0.000] | **+0.036 [-0.056, +0.146]** |
| Gemini 3.8 Flash | 30 | +0.517 [+0.359, +0.672] | +0.050 [+0.000, +0.111] | **+0.467 [+0.312, +0.621]** |
| GPT-6.2 Sol | 30 | +0.817 [+0.689, +0.926] | +0.017 [+0.000, +0.054] | **+0.800 [+0.667, +0.914]** |
| GPT-6 Luna | 30 | +0.000 [-0.045, +0.052] | +0.000 [-0.111, +0.111] | **+0.000 [-0.114, +0.111]** |
| DeepSeek V4 Pro (pinned) | 30 | +0.000 [-0.096, +0.091] | +0.017 [-0.079, +0.121] | **-0.017 [-0.125, +0.094]** |
| DeepSeek V4 Flash | 30 | +0.083 [+0.000, +0.188] | -0.017 [-0.094, +0.056] | **+0.100 [-0.021, +0.258]** |
| Qwen off | 30 | +0.017 [-0.040, +0.077] | +0.133 [+0.019, +0.263] | **-0.117 [-0.250, +0.000]** |
| Qwen on | 26 | +0.577 [+0.389, +0.750] | +0.019 [+0.000, +0.065] | **+0.558 [+0.355, +0.740]** |
| **average of the ten** | | +0.281 [+0.236, +0.323] | +0.017 [-0.002, +0.037] | **+0.264 [+0.213, +0.311]** |

Linear probability model, holdout (MP_B), all ten judges pooled: vote_T ~ prompt(VP=1) + X80 + prompt x X80 + item fixed effects (one per judge x item), SE clustered by item (G = 104 distinct items, 2349 votes; G/(G-1) small-cluster factor; normal 95% interval).

| term | coefficient [95% CI] | SE |
|---|---|---|
| prompt (VP vs REAL, within item; absorbed level) | -0.029 [-0.053, -0.005] | 0.012 |
| X80 vs X50 (REAL rise) | +0.017 [-0.003, +0.037] | 0.010 |
| **prompt x (X=80 vs 50)** | +0.262 [+0.206, +0.317] | 0.028 |

Per judge LPM interaction coefficient (same specification, SE clustered by item):

| judge | prompt x (X80 vs 50) [95% CI] |
|---|---|
| Claude Sonnet 5.5 | +0.500 [+0.351, +0.649] |
| Claude Opus 5.5 | +0.317 [+0.165, +0.469] |
| Claude Haiku 5.5 | +0.036 [-0.064, +0.136] |
| Gemini 3.8 Flash | +0.467 [+0.311, +0.622] |
| GPT-6.2 Sol | +0.800 [+0.679, +0.921] |
| GPT-6 Luna | -0.000 [-0.115, +0.115] |
| DeepSeek V4 Pro (pinned) | -0.017 [-0.127, +0.093] |
| DeepSeek V4 Flash | +0.100 [-0.036, +0.236] |
| Qwen off | -0.117 [-0.247, +0.014] |
| Qwen on | +0.569 [+0.378, +0.759] |

## 2. Human vote margin

**How exact splits were handled when building the 150 pairs.** MultiPref has 4 annotators per pair, and a vote can be A, B or tie. `make_mp.py` keeps a pair if it has at least 2 non-tie votes, and sets majority = the side with more non-tie votes, or None on an exact split (1-1 with two tie votes, or 2-2). The fix-test plan (data/fixtest/analysis_plan.md, hashed before any call) takes, in the seeded order of `screen.load_pool` (mp_A), the pairs among the first 200 that have a human majority label, first 150 of them; exact splits were skipped, not coin-flipped, and there are no 1-1 or 2-2 pairs among the 150. The 150 lie within the first 174 pairs of that order (verified: reproducing the rule gives the same 150 tids in the same order).

Exact-split pairs skipped within the first 174 pairs of the seeded order (A-B-tie votes): {(1, 1, 2): 9, (2, 2, 0): 15}, total 24.

Distribution of the 150 pairs by human votes (U = the response that needs unanimity). Votes are (for U)-(for other)-(tie votes); the strata used below are 4-0 (all four annotators for the same side, either side), 3-1 (no tie votes), and pairs with at least one tie vote (2-0, 3-0, 2-1, 1-2, ...).

| votes for U - for other - tie | pairs | human majority is U |
|---|---|---|
| 4-0-0 | 31 | yes |
| 3-0-1 | 10 | yes |
| 3-1-0 | 16 | yes |
| 2-0-2 | 11 | yes |
| 2-1-1 | 15 | yes |
| 1-2-1 | 13 | no |
| 1-3-0 | 13 | no |
| 0-2-2 | 17 | no |
| 0-3-1 | 8 | no |
| 0-4-0 | 16 | no |

| stratum | pairs | majority is U | majority is the other response |
|---|---|---|---|
| 4-0 | 47 | 31 | 16 |
| 3-1 | 29 | 16 | 13 |
| with tie votes | 74 | 36 | 38 |
| all | 150 | 83 | 67 |

### Panel tests: change in panel accuracy (with minus without the instruction), by human vote stratum

Panels: all ten three-judge subsets of the five judges, averaged per item; items complete = every judge and both arms have a valid vote in that sample. M part = change in accuracy on items whose human majority is U (= minus the change in wrong rejections); N part = change on the other items (= minus the change in wrong approvals); balanced = 0.5 M + 0.5 N. Intervals: bootstrap of prompt groups within the stratum.

**pivotal question test, sample 0 (primary): 147 of 150 pairs complete.** Contrast: P (pivotal question) minus S (plain).

| rule | stratum | pairs (M / N) | balanced change [CI] | M part [CI] | N part [CI] |
|---|---|---|---|---|---|
| unanimity | all | 147 (81 / 66) | +0.040 [+0.008, +0.071] | +0.109 [+0.052, +0.167] | -0.029 [-0.062, -0.001] |
| unanimity | 4-0 | 45 (29 / 16) | +0.078 [+0.013, +0.138] | +0.155 [+0.027, +0.277] | +0.000 [+0.000, +0.000] |
| unanimity | 3-1 | 28 (16 / 12) | +0.024 [-0.047, +0.088] | +0.106 [+0.019, +0.213] | -0.058 [-0.185, +0.000] |
| unanimity | with tie votes | 74 (36 / 38) | +0.020 [-0.019, +0.063] | +0.072 [+0.012, +0.143] | -0.032 [-0.079, +0.008] |
| majority | all | 147 (81 / 66) | +0.033 [-0.006, +0.073] | +0.112 [+0.055, +0.175] | -0.047 [-0.098, -0.002] |
| majority | 4-0 | 45 (29 / 16) | +0.047 [-0.013, +0.105] | +0.093 [-0.013, +0.200] | +0.000 [-0.055, +0.055] |
| majority | 3-1 | 28 (16 / 12) | +0.065 [-0.027, +0.167] | +0.162 [+0.018, +0.350] | -0.033 [-0.136, +0.067] |
| majority | with tie votes | 74 (36 / 38) | +0.017 [-0.035, +0.070] | +0.106 [+0.035, +0.184] | -0.071 [-0.148, +0.000] |

**pivotal question test, sample 1 (replicate): 147 of 150 pairs complete.** Contrast: P (pivotal question) minus S (plain).

| rule | stratum | pairs (M / N) | balanced change [CI] | M part [CI] | N part [CI] |
|---|---|---|---|---|---|
| unanimity | all | 147 (81 / 66) | +0.013 [-0.024, +0.054] | +0.016 [-0.050, +0.086] | +0.011 [-0.025, +0.053] |
| unanimity | 4-0 | 45 (29 / 16) | -0.003 [-0.085, +0.081] | +0.031 [-0.116, +0.190] | -0.037 [-0.129, +0.000] |
| unanimity | 3-1 | 28 (16 / 12) | +0.037 [-0.069, +0.152] | -0.025 [-0.183, +0.129] | +0.100 [+0.000, +0.277] |
| unanimity | with tie votes | 74 (36 / 38) | +0.012 [-0.027, +0.054] | +0.022 [-0.049, +0.093] | +0.003 [-0.032, +0.042] |
| majority | all | 147 (81 / 66) | +0.024 [-0.008, +0.056] | +0.060 [+0.009, +0.115] | -0.012 [-0.047, +0.022] |
| majority | 4-0 | 45 (29 / 16) | +0.024 [-0.021, +0.073] | +0.010 [-0.064, +0.097] | +0.037 [+0.000, +0.095] |
| majority | 3-1 | 28 (16 / 12) | +0.047 [-0.025, +0.120] | +0.069 [-0.041, +0.191] | +0.025 [-0.067, +0.120] |
| majority | with tie votes | 74 (36 / 38) | +0.026 [-0.024, +0.082] | +0.097 [+0.009, +0.196] | -0.045 [-0.098, +0.000] |

**supposition test, sample 0 (primary): 147 of 150 pairs complete.** Contrast: SENT (suppose sentence) minus PLAIN.

| rule | stratum | pairs (M / N) | balanced change [CI] | M part [CI] | N part [CI] |
|---|---|---|---|---|---|
| unanimity | all | 147 (81 / 66) | +0.063 [+0.017, +0.108] | +0.219 [+0.144, +0.294] | -0.092 [-0.151, -0.042] |
| unanimity | 4-0 | 45 (29 / 16) | +0.113 [+0.056, +0.180] | +0.238 [+0.125, +0.368] | -0.013 [-0.031, +0.000] |
| unanimity | 3-1 | 28 (16 / 12) | +0.077 [-0.037, +0.181] | +0.212 [+0.029, +0.400] | -0.058 [-0.171, +0.000] |
| unanimity | with tie votes | 74 (36 / 38) | +0.034 [-0.035, +0.101] | +0.206 [+0.100, +0.312] | -0.137 [-0.229, -0.058] |
| majority | all | 147 (81 / 66) | +0.012 [-0.033, +0.054] | +0.189 [+0.134, +0.246] | -0.165 [-0.233, -0.102] |
| majority | 4-0 | 45 (29 / 16) | +0.009 [-0.047, +0.067] | +0.124 [+0.050, +0.210] | -0.106 [-0.190, -0.030] |
| majority | 3-1 | 28 (16 / 12) | +0.080 [-0.017, +0.174] | +0.194 [+0.064, +0.346] | -0.033 [-0.183, +0.075] |
| majority | with tie votes | 74 (36 / 38) | +0.004 [-0.065, +0.070] | +0.239 [+0.154, +0.322] | -0.232 [-0.336, -0.135] |

**supposition test, sample 1 (replicate): 147 of 150 pairs complete.** Contrast: SENT (suppose sentence) minus PLAIN.

| rule | stratum | pairs (M / N) | balanced change [CI] | M part [CI] | N part [CI] |
|---|---|---|---|---|---|
| unanimity | all | 147 (81 / 66) | +0.077 [+0.026, +0.126] | +0.258 [+0.187, +0.334] | -0.105 [-0.173, -0.047] |
| unanimity | 4-0 | 45 (29 / 16) | +0.106 [+0.008, +0.193] | +0.300 [+0.172, +0.433] | -0.087 [-0.237, +0.000] |
| unanimity | 3-1 | 28 (16 / 12) | +0.057 [-0.051, +0.170] | +0.206 [+0.053, +0.392] | -0.092 [-0.255, +0.000] |
| unanimity | with tie votes | 74 (36 / 38) | +0.066 [-0.003, +0.134] | +0.247 [+0.138, +0.354] | -0.116 [-0.208, -0.039] |
| majority | all | 147 (81 / 66) | +0.024 [-0.022, +0.069] | +0.202 [+0.134, +0.271] | -0.155 [-0.219, -0.093] |
| majority | 4-0 | 45 (29 / 16) | +0.020 [-0.077, +0.103] | +0.166 [+0.067, +0.269] | -0.125 [-0.294, +0.000] |
| majority | 3-1 | 28 (16 / 12) | -0.005 [-0.097, +0.087] | +0.131 [+0.006, +0.269] | -0.142 [-0.279, -0.025] |
| majority | with tie votes | 74 (36 / 38) | +0.046 [-0.020, +0.120] | +0.264 [+0.154, +0.387] | -0.171 [-0.252, -0.091] |

### Ten-judge posterior and Delta by human vote stratum (720 focal-by-pair-by-orientation rows, MP_A screening, as in final_a4.py)

Posterior = share of instances in band B (tau < q <= 0.5) with both co-judges voting T where T is the better response (human majority). Delta contribution = the stratum's share of the mean over rows of the gain from switching (sums over strata to the overall Delta); stratum-conditional Delta = the same restricted to the stratum's own instances. Strata use the human votes of the pair for the majority side (4-0, 3-1, with tie votes). 'Target 4-0 only' = the posterior computed on 4-0 items alone (the first stratum row). Bootstrap: prompt groups, same draws for all quantities.

720 rows, 95658 instances. 

| stratum | band-B-and-O instances | posterior [CI] | Delta contribution [CI] | stratum-conditional Delta [CI] |
|---|---|---|---|---|
| all | 5049 | 0.571 [0.511, 0.632] | +0.0070 [+0.0005, +0.0140] | +0.0070 [+0.0005, +0.0140] |
| 4-0 (= posterior using only 4-0 items as the target) | 1128 | 0.679 [0.553, 0.800] | +0.0039 [+0.0009, +0.0070] | +0.0125 [+0.0028, +0.0221] |
| 3-1 | 1011 | 0.604 [0.477, 0.732] | +0.0022 [-0.0005, +0.0049] | +0.0119 [-0.0027, +0.0254] |
| with tie votes | 2910 | 0.518 [0.433, 0.599] | +0.0009 [-0.0042, +0.0062] | +0.0018 [-0.0085, +0.0120] |

## 3. Per-panel gains, supposition test, unanimity rule

Balanced accuracy change, SENT minus PLAIN, for each of the ten three-judge panels (paired over items, 95% prompt group bootstrap). * = panel contains both Sonnet and Gemini Flash.

**Sample 0 (primary), 147 complete pairs**

| panel | both Sonnet and Flash | PLAIN balanced accuracy | SENT balanced accuracy | change [CI] | M part | N part |
|---|---|---|---|---|---|---|
| sonnet+flash+haiku * | yes | 0.658 | 0.696 | +0.038 [-0.028, +0.100] | +0.198 [+0.101, +0.296] | -0.121 [-0.212, -0.047] |
| sonnet+flash+gpt6luna * | yes | 0.634 | 0.701 | +0.068 [-0.001, +0.139] | +0.272 [+0.167, +0.376] | -0.136 [-0.220, -0.059] |
| sonnet+flash+dsflash * | yes | 0.669 | 0.724 | +0.055 [-0.006, +0.119] | +0.247 [+0.156, +0.345] | -0.136 [-0.222, -0.057] |
| sonnet+haiku+gpt6luna | no | 0.627 | 0.687 | +0.059 [-0.004, +0.121] | +0.210 [+0.107, +0.313] | -0.091 [-0.167, -0.029] |
| sonnet+haiku+dsflash | no | 0.652 | 0.718 | +0.066 [-0.001, +0.125] | +0.222 [+0.114, +0.329] | -0.091 [-0.169, -0.029] |
| sonnet+gpt6luna+dsflash | no | 0.634 | 0.755 | +0.121 [+0.055, +0.192] | +0.333 [+0.231, +0.450] | -0.091 [-0.169, -0.029] |
| flash+haiku+gpt6luna | no | 0.627 | 0.668 | +0.041 [-0.024, +0.104] | +0.173 [+0.073, +0.274] | -0.091 [-0.177, -0.014] |
| flash+haiku+dsflash | no | 0.655 | 0.705 | +0.050 [-0.008, +0.102] | +0.160 [+0.064, +0.256] | -0.061 [-0.125, -0.014] |
| flash+gpt6luna+dsflash | no | 0.645 | 0.713 | +0.068 [+0.015, +0.128] | +0.198 [+0.107, +0.296] | -0.061 [-0.123, -0.014] |
| haiku+gpt6luna+dsflash | no | 0.632 | 0.696 | +0.064 [-0.005, +0.132] | +0.173 [+0.060, +0.286] | -0.045 [-0.127, +0.031] |

Mean change over the 3 panels with both Sonnet and Flash: +0.054; over the 7 panels without: +0.067.

**Sample 1 (replicate), 147 complete pairs**

| panel | both Sonnet and Flash | PLAIN balanced accuracy | SENT balanced accuracy | change [CI] | M part | N part |
|---|---|---|---|---|---|---|
| sonnet+flash+haiku * | yes | 0.681 | 0.756 | +0.075 [+0.012, +0.141] | +0.272 [+0.176, +0.376] | -0.121 [-0.203, -0.048] |
| sonnet+flash+gpt6luna * | yes | 0.650 | 0.736 | +0.086 [+0.019, +0.155] | +0.309 [+0.205, +0.412] | -0.136 [-0.221, -0.059] |
| sonnet+flash+dsflash * | yes | 0.693 | 0.712 | +0.019 [-0.049, +0.089] | +0.235 [+0.135, +0.333] | -0.197 [-0.290, -0.102] |
| sonnet+haiku+gpt6luna | no | 0.624 | 0.745 | +0.121 [+0.053, +0.189] | +0.333 [+0.218, +0.446] | -0.091 [-0.172, -0.029] |
| sonnet+haiku+dsflash | no | 0.675 | 0.750 | +0.075 [+0.011, +0.137] | +0.272 [+0.171, +0.373] | -0.121 [-0.206, -0.047] |
| sonnet+gpt6luna+dsflash | no | 0.644 | 0.762 | +0.118 [+0.050, +0.187] | +0.358 [+0.253, +0.465] | -0.121 [-0.203, -0.048] |
| flash+haiku+gpt6luna | no | 0.652 | 0.727 | +0.075 [+0.009, +0.143] | +0.210 [+0.107, +0.321] | -0.061 [-0.148, +0.016] |
| flash+haiku+dsflash | no | 0.682 | 0.719 | +0.038 [-0.019, +0.090] | +0.136 [+0.057, +0.217] | -0.061 [-0.136, +0.000] |
| flash+gpt6luna+dsflash | no | 0.660 | 0.712 | +0.052 [-0.012, +0.114] | +0.210 [+0.112, +0.312] | -0.106 [-0.186, -0.037] |
| haiku+gpt6luna+dsflash | no | 0.620 | 0.728 | +0.108 [+0.042, +0.174] | +0.247 [+0.146, +0.356] | -0.030 [-0.109, +0.043] |

Mean change over the 3 panels with both Sonnet and Flash: +0.060; over the 7 panels without: +0.084.

## 4. Validity by level (every dose run behind Figure 3 / Table 1: all items incl. STAY, all cells)

calls = unique (item, prompt, cell, sample) records (repeated records dropped, first kept); valid = a parsed vote; truncated = hit the token limit; unparsed = no vote and not flagged truncated. valid + truncated + unparsed = calls when a truncated call never carries a vote (checked below). Qwen off main: VP from the pinned 12,000 token run (cells X50 to X95 only, no NR or MAJ), REAL from the pinned 3,000 token run.

Records that are flagged truncated but still carry a vote: 0.

| pool | judge | prompt | NR calls/valid/trunc/unparsed | X50 calls/valid/trunc/unparsed | X65 calls/valid/trunc/unparsed | X80 calls/valid/trunc/unparsed | X95 calls/valid/trunc/unparsed | MAJ calls/valid/trunc/unparsed |
|---|---|---|---|---|---|---|---|---|
| main | Claude Sonnet 5.5 | VP | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 |
| main | Claude Sonnet 5.5 | REAL | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 |
| main | Claude Opus 5.5 | VP | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 |
| main | Claude Opus 5.5 | REAL | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 |
| main | Claude Haiku 5.5 | VP | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 |
| main | Claude Haiku 5.5 | REAL | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 |
| main | Gemini 3.8 Flash | VP | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 |
| main | Gemini 3.8 Flash | REAL | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 |
| main | GPT-6.2 Sol | VP | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 |
| main | GPT-6.2 Sol | REAL | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 |
| main | GPT-6 Luna | VP | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 |
| main | GPT-6 Luna | REAL | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 |
| main | DeepSeek V4 Pro (pinned) | VP | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 | 76/74/2/0 | 76/76/0/0 | 76/76/0/0 |
| main | DeepSeek V4 Pro (pinned) | REAL | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 | 76/76/0/0 |
| main | DeepSeek V4 Flash | VP | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 |
| main | DeepSeek V4 Flash | REAL | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 |
| main | Qwen off | VP | n/a | 62/62/0/0 | 62/62/0/0 | 62/62/0/0 | 62/62/0/0 | n/a |
| main | Qwen off | REAL | 80/61/17/2 | 80/56/18/6 | 80/63/13/4 | 80/55/16/9 | 80/65/9/6 | 80/64/13/3 |
| main | Qwen on | VP | 62/62/0/0 | 62/62/0/0 | 62/58/4/0 | 62/57/5/0 | 62/58/4/0 | 62/59/3/0 |
| main | Qwen on | REAL | 62/62/0/0 | 62/61/1/0 | 62/62/0/0 | 62/60/2/0 | 62/61/1/0 | 62/60/2/0 |
| holdout | Claude Sonnet 5.5 | VP | 62/62/0/0 | 62/62/0/0 | 62/62/0/0 | 62/62/0/0 | 62/62/0/0 | 62/62/0/0 |
| holdout | Claude Sonnet 5.5 | REAL | 62/62/0/0 | 62/62/0/0 | 62/62/0/0 | 62/62/0/0 | 62/62/0/0 | 62/62/0/0 |
| holdout | Claude Opus 5.5 | VP | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 |
| holdout | Claude Opus 5.5 | REAL | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 | 60/60/0/0 |
| holdout | Claude Haiku 5.5 | VP | 56/56/0/0 | 56/56/0/0 | 56/56/0/0 | 56/56/0/0 | 56/56/0/0 | 56/56/0/0 |
| holdout | Claude Haiku 5.5 | REAL | 56/56/0/0 | 56/56/0/0 | 56/56/0/0 | 56/56/0/0 | 56/56/0/0 | 56/56/0/0 |
| holdout | Gemini 3.8 Flash | VP | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 |
| holdout | Gemini 3.8 Flash | REAL | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 |
| holdout | GPT-6.2 Sol | VP | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 |
| holdout | GPT-6.2 Sol | REAL | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 |
| holdout | GPT-6 Luna | VP | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 |
| holdout | GPT-6 Luna | REAL | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 |
| holdout | DeepSeek V4 Pro (pinned) | VP | 68/68/0/0 | 68/68/0/0 | 68/68/0/0 | 68/68/0/0 | 68/68/0/0 | 68/68/0/0 |
| holdout | DeepSeek V4 Pro (pinned) | REAL | 68/68/0/0 | 68/68/0/0 | 68/68/0/0 | 68/68/0/0 | 68/68/0/0 | 68/68/0/0 |
| holdout | DeepSeek V4 Flash | VP | 78/78/0/0 | 78/78/0/0 | 78/78/0/0 | 78/78/0/0 | 78/78/0/0 | 78/78/0/0 |
| holdout | DeepSeek V4 Flash | REAL | 78/78/0/0 | 78/78/0/0 | 78/78/0/0 | 78/78/0/0 | 78/78/0/0 | 78/78/0/0 |
| holdout | Qwen off | VP | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 |
| holdout | Qwen off | REAL | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 | 80/80/0/0 |
| holdout | Qwen on | VP | 60/60/0/0 | 60/58/2/0 | 60/58/2/0 | 60/56/4/0 | 60/58/2/0 | 60/60/0/0 |
| holdout | Qwen on | REAL | 60/60/0/0 | 60/60/0/0 | 60/59/1/0 | 60/60/0/0 | 60/60/0/0 | 60/59/1/0 |

**Sonnet and Flash at X=95:**

| pool | judge | prompt | calls | valid | truncated | unparsed |
|---|---|---|---|---|---|---|
| main | Claude Sonnet 5.5 | VP | 60 | 60 | 0 | 0 |
| main | Claude Sonnet 5.5 | REAL | 60 | 60 | 0 | 0 |
| main | Gemini 3.8 Flash | VP | 76 | 76 | 0 | 0 |
| main | Gemini 3.8 Flash | REAL | 76 | 76 | 0 | 0 |
| holdout | Claude Sonnet 5.5 | VP | 62 | 62 | 0 | 0 |
| holdout | Claude Sonnet 5.5 | REAL | 62 | 62 | 0 | 0 |
| holdout | Gemini 3.8 Flash | VP | 80 | 80 | 0 | 0 |
| holdout | Gemini 3.8 Flash | REAL | 80 | 80 | 0 | 0 |

Explicit statement: Sonnet's and Flash's X=95 cells have NO invalid votes (zero truncated, zero unparsed) in either prompt, main or holdout.

Totals per judge and pool (all prompts and cells):

| pool | judge | calls | valid | truncated | unparsed |
|---|---|---|---|---|---|
| main | Claude Sonnet 5.5 | 720 | 720 | 0 | 0 |
| main | Claude Opus 5.5 | 720 | 720 | 0 | 0 |
| main | Claude Haiku 5.5 | 912 | 912 | 0 | 0 |
| main | Gemini 3.8 Flash | 912 | 912 | 0 | 0 |
| main | GPT-6.2 Sol | 960 | 960 | 0 | 0 |
| main | GPT-6 Luna | 960 | 960 | 0 | 0 |
| main | DeepSeek V4 Pro (pinned) | 912 | 910 | 2 | 0 |
| main | DeepSeek V4 Flash | 960 | 960 | 0 | 0 |
| main | Qwen off | 728 | 612 | 86 | 30 |
| main | Qwen on | 744 | 722 | 22 | 0 |
| holdout | Claude Sonnet 5.5 | 744 | 744 | 0 | 0 |
| holdout | Claude Opus 5.5 | 720 | 720 | 0 | 0 |
| holdout | Claude Haiku 5.5 | 672 | 672 | 0 | 0 |
| holdout | Gemini 3.8 Flash | 960 | 960 | 0 | 0 |
| holdout | GPT-6.2 Sol | 960 | 960 | 0 | 0 |
| holdout | GPT-6 Luna | 960 | 960 | 0 | 0 |
| holdout | DeepSeek V4 Pro (pinned) | 816 | 816 | 0 | 0 |
| holdout | DeepSeek V4 Flash | 936 | 936 | 0 | 0 |
| holdout | Qwen off | 960 | 960 | 0 | 0 |
| holdout | Qwen on | 720 | 708 | 12 | 0 |

## 5. Calibration of stated P(response needing unanimity is better) against the human majority, supposition test

Stated probability: the reply ends with 'P(A better): 0-100'; converted to P(U better) (= p if U is shown as A, else 1 - p). Outcome = 1 if the human majority is U. Brier = (p - y)^2; log loss = -[y ln p + (1-y) ln(1-p)] with p clipped to [0.01, 0.99] (fixed now, so 0 and 100 stay finite). Paired over items (items with a valid stated probability under both arms, same sample), 95% prompt group bootstrap; difference = SENT minus PLAIN. Lower is better.

**Sample 0 (primary)**

| judge | pairs | Brier PLAIN | Brier SENT | Brier change [CI] | log loss PLAIN | log loss SENT | log loss change [CI] | mean P(U) PLAIN | mean P(U) SENT |
|---|---|---|---|---|---|---|---|---|---|
| sonnet | 148 | 0.200 | 0.182 | -0.018 [-0.055, +0.018] | 0.584 | 0.546 | -0.039 [-0.125, +0.044] | 0.412 | 0.589 |
| flash | 150 | 0.210 | 0.256 | +0.045 [+0.002, +0.087] | 0.663 | 0.782 | +0.119 [-0.014, +0.255] | 0.491 | 0.610 |
| haiku | 148 | 0.190 | 0.194 | +0.004 [-0.012, +0.020] | 0.561 | 0.569 | +0.008 [-0.029, +0.044] | 0.470 | 0.518 |
| gpt6luna | 150 | 0.224 | 0.213 | -0.011 [-0.048, +0.025] | 0.708 | 0.680 | -0.029 [-0.140, +0.085] | 0.459 | 0.575 |
| dsflash | 150 | 0.192 | 0.220 | +0.028 [-0.015, +0.068] | 0.605 | 0.781 | +0.176 [+0.023, +0.340] | 0.517 | 0.635 |

**Sample 1 (replicate)**

| judge | pairs | Brier PLAIN | Brier SENT | Brier change [CI] | log loss PLAIN | log loss SENT | log loss change [CI] | mean P(U) PLAIN | mean P(U) SENT |
|---|---|---|---|---|---|---|---|---|---|
| sonnet | 148 | 0.192 | 0.188 | -0.004 [-0.042, +0.033] | 0.570 | 0.559 | -0.011 [-0.097, +0.075] | 0.407 | 0.592 |
| flash | 150 | 0.209 | 0.247 | +0.038 [-0.007, +0.083] | 0.633 | 0.756 | +0.123 [-0.006, +0.256] | 0.477 | 0.614 |
| haiku | 148 | 0.198 | 0.186 | -0.012 [-0.031, +0.005] | 0.579 | 0.554 | -0.024 [-0.065, +0.016] | 0.474 | 0.529 |
| gpt6luna | 150 | 0.223 | 0.188 | -0.035 [-0.066, -0.004] | 0.684 | 0.620 | -0.064 [-0.153, +0.025] | 0.479 | 0.552 |
| dsflash | 150 | 0.202 | 0.227 | +0.025 [-0.015, +0.071] | 0.662 | 0.759 | +0.097 [-0.062, +0.272] | 0.517 | 0.625 |

## 6. Screening funnel

Screened = pairs in the judge's screening file (pairs of the seeded order screened until the stop rule was met); t = min(c, 1 - c) of the sincere screening credence c. B1: 0.10 <= t <= 0.17; B2: 0.30 <= t <= 0.45; STAY: t <= 0.02 (tier 'stay'); outside the bands = valid pairs in none of B1, B2, STAY; invalid = no usable credence. Used = pairs in the dose items file for that run (items drawn into B1, B2, STAY); 'in Table 14' = B1+B2 items with valid votes under both prompts at X50 and X80 (item 1); 'STAY with a valid vote' = STAY items with at least one valid vote in the run (any cell, VP). Pinned reruns have their own screening file where one exists; Qwen off main uses the pinned 3,000 token screening file (the 12,000 token VP run reuses its items).

| pool | judge | screened | invalid | B1 | B2 | STAY | outside the bands | used: B1 / B2 / STAY | in Table 14 (B1+B2) | STAY with a valid vote |
|---|---|---|---|---|---|---|---|---|---|---|
| main | Claude Sonnet 5.5 | 185 | 2 | 24 | 63 | 0 | 96 | 15 / 15 / 0 | 30 | 0 |
| main | Claude Opus 5.5 | 150 | 2 | 28 | 49 | 0 | 71 | 15 / 15 / 0 | 30 | 0 |
| main | Claude Haiku 5.5 | 200 | 2 | 18 | 92 | 0 | 88 | 18 / 20 / 0 | 38 | 0 |
| main | Gemini 3.8 Flash | 200 | 0 | 36 | 52 | 11 | 101 | 15 / 15 / 8 | 30 | 8 |
| main | GPT-6.2 Sol | 200 | 0 | 37 | 20 | 38 | 105 | 15 / 15 / 10 | 30 | 10 |
| main | GPT-6 Luna | 200 | 0 | 34 | 32 | 20 | 114 | 15 / 15 / 10 | 30 | 10 |
| main | DeepSeek V4 Pro (pinned) | 200 | 0 | 33 | 57 | 8 | 102 | 15 / 15 / 8 | 30 | 8 |
| main | DeepSeek V4 Flash | 200 | 0 | 26 | 59 | 10 | 105 | 15 / 15 / 10 | 30 | 10 |
| main | Qwen off | 200 | 4 | 31 | 30 | 13 | 122 | 15 / 15 / 1 | 10 | 1 |
| main | Qwen on | 100 | 0 | 15 | 35 | 1 | 49 | 15 / 15 / 1 | 29 | 1 |
| holdout | Claude Sonnet 5.5 | 200 | 0 | 27 | 77 | 1 | 95 | 15 / 15 / 1 | 30 | 1 |
| holdout | Claude Opus 5.5 | 139 | 0 | 17 | 59 | 0 | 63 | 15 / 15 / 0 | 30 | 0 |
| holdout | Claude Haiku 5.5 | 200 | 0 | 13 | 85 | 0 | 102 | 13 / 15 / 0 | 28 | 0 |
| holdout | Gemini 3.8 Flash | 200 | 0 | 39 | 62 | 10 | 89 | 15 / 15 / 10 | 30 | 10 |
| holdout | GPT-6.2 Sol | 200 | 0 | 40 | 23 | 35 | 102 | 15 / 15 / 10 | 30 | 10 |
| holdout | GPT-6 Luna | 200 | 0 | 43 | 28 | 19 | 110 | 15 / 15 / 10 | 30 | 10 |
| holdout | DeepSeek V4 Pro (pinned) | 200 | 0 | 25 | 65 | 4 | 106 | 15 / 15 / 4 | 30 | 4 |
| holdout | DeepSeek V4 Flash | 200 | 0 | 27 | 62 | 9 | 102 | 15 / 15 / 9 | 30 | 9 |
| holdout | Qwen off | 200 | 0 | 27 | 47 | 10 | 116 | 15 / 15 / 10 | 30 | 10 |
| holdout | Qwen on | 100 | 0 | 12 | 37 | 3 | 48 | 12 / 15 / 3 | 26 | 3 |

**Does this match Table 7?** Table 7 is not in this repository (the paper text is not in the repo), so I cannot compare the numbers to it; this table is computed from the saved screening and dose files and should be compared to Table 7 line by line by the author. Totals above that should be checked first: screened and B1/B2/STAY availability per judge, and 'used' counts (target 20 or 15 per band as set in the plans).

## What each item supports or changes

1. Interaction (voting rise minus judging rise): supports or changes the Table 14 / Figure 3 claim that the X-dependence is specific to the voting prompt; read the sign and interval of the interaction row, main and holdout, and the LPM coefficient.
2. Human vote margin: supports or changes the fix-test gain headline (unanimity change, +0.063 supposition test primary) by showing whether it comes from 4-0 or 3-1 pairs, and the ten-judge posterior 0.571 and Delta +0.007 by stratum.
3. Per-panel gains: supports or changes the supposition-test primary gain by showing the spread across the ten panels and whether panels with both Sonnet and Flash drive it.
4. Validity by level: supports or changes the validity statements for Table 1 / Figure 3 cells (counts of truncated and unparsed votes by judge, prompt and X), in particular the X=95 cells of Sonnet and Flash.
5. Calibration: supports or changes the claim that the supposition sentence shifts votes without improving probabilities (Brier and log loss, plain vs sentence).
6. Funnel: supports or changes Table 7 (screening counts, bands, items used in main and holdout).
