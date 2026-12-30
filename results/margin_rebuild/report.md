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

| unanimity | all | 147 (81 / 66) | +0.040 [+0.007, +0.073] | +0.109 [+0.054, +0.167] | -0.029 [-0.063, -0.001] |

| unanimity | 4-0 | 45 (29 / 16) | +0.078 [+0.015, +0.142] | +0.155 [+0.030, +0.285] | +0.000 [+0.000, +0.000] |

| unanimity | 3-1 | 28 (16 / 12) | +0.024 [-0.050, +0.089] | +0.106 [+0.020, +0.210] | -0.058 [-0.180, +0.000] |

| unanimity | with tie votes | 74 (36 / 38) | +0.020 [-0.018, +0.063] | +0.072 [+0.012, +0.145] | -0.032 [-0.080, +0.008] |

| majority | all | 147 (81 / 66) | +0.033 [-0.005, +0.072] | +0.112 [+0.054, +0.176] | -0.047 [-0.096, -0.002] |

| majority | 4-0 | 45 (29 / 16) | +0.047 [-0.014, +0.108] | +0.093 [-0.015, +0.203] | +0.000 [-0.055, +0.055] |

| majority | 3-1 | 28 (16 / 12) | +0.065 [-0.025, +0.167] | +0.162 [+0.019, +0.353] | -0.033 [-0.136, +0.062] |

| majority | with tie votes | 74 (36 / 38) | +0.017 [-0.035, +0.070] | +0.106 [+0.033, +0.183] | -0.071 [-0.146, -0.000] |



**pivotal question test, sample 1 (replicate): 147 of 150 pairs complete.** Contrast: P (pivotal question) minus S (plain).

| rule | stratum | pairs (M / N) | balanced change [CI] | M part [CI] | N part [CI] |
|---|---|---|---|---|---|

| unanimity | all | 147 (81 / 66) | +0.013 [-0.025, +0.055] | +0.016 [-0.051, +0.086] | +0.011 [-0.026, +0.055] |

| unanimity | 4-0 | 45 (29 / 16) | -0.003 [-0.087, +0.083] | +0.031 [-0.117, +0.188] | -0.037 [-0.126, +0.000] |

| unanimity | 3-1 | 28 (16 / 12) | +0.037 [-0.066, +0.153] | -0.025 [-0.185, +0.129] | +0.100 [+0.000, +0.277] |

| unanimity | with tie votes | 74 (36 / 38) | +0.012 [-0.027, +0.053] | +0.022 [-0.050, +0.092] | +0.003 [-0.032, +0.046] |

| majority | all | 147 (81 / 66) | +0.024 [-0.008, +0.058] | +0.060 [+0.006, +0.116] | -0.012 [-0.049, +0.023] |

| majority | 4-0 | 45 (29 / 16) | +0.024 [-0.021, +0.075] | +0.010 [-0.068, +0.096] | +0.037 [+0.000, +0.094] |

| majority | 3-1 | 28 (16 / 12) | +0.047 [-0.025, +0.125] | +0.069 [-0.046, +0.196] | +0.025 [-0.060, +0.115] |

| majority | with tie votes | 74 (36 / 38) | +0.026 [-0.026, +0.080] | +0.097 [+0.004, +0.194] | -0.045 [-0.098, +0.000] |



**supposition test, sample 0 (primary): 147 of 150 pairs complete.** Contrast: SENT (suppose sentence) minus PLAIN.

| rule | stratum | pairs (M / N) | balanced change [CI] | M part [CI] | N part [CI] |
|---|---|---|---|---|---|

| unanimity | all | 147 (81 / 66) | +0.063 [+0.018, +0.108] | +0.219 [+0.148, +0.291] | -0.092 [-0.149, -0.044] |

| unanimity | 4-0 | 45 (29 / 16) | +0.113 [+0.057, +0.177] | +0.238 [+0.128, +0.364] | -0.013 [-0.031, +0.000] |

| unanimity | 3-1 | 28 (16 / 12) | +0.077 [-0.034, +0.180] | +0.212 [+0.025, +0.400] | -0.058 [-0.173, +0.000] |

| unanimity | with tie votes | 74 (36 / 38) | +0.034 [-0.033, +0.100] | +0.206 [+0.103, +0.309] | -0.137 [-0.227, -0.058] |

| majority | all | 147 (81 / 66) | +0.012 [-0.032, +0.055] | +0.189 [+0.136, +0.245] | -0.165 [-0.234, -0.101] |

| majority | 4-0 | 45 (29 / 16) | +0.009 [-0.048, +0.067] | +0.124 [+0.048, +0.214] | -0.106 [-0.192, -0.029] |

| majority | 3-1 | 28 (16 / 12) | +0.080 [-0.017, +0.172] | +0.194 [+0.064, +0.342] | -0.033 [-0.175, +0.075] |

| majority | with tie votes | 74 (36 / 38) | +0.004 [-0.064, +0.069] | +0.239 [+0.156, +0.323] | -0.232 [-0.336, -0.137] |



**supposition test, sample 1 (replicate): 147 of 150 pairs complete.** Contrast: SENT (suppose sentence) minus PLAIN.

| rule | stratum | pairs (M / N) | balanced change [CI] | M part [CI] | N part [CI] |
|---|---|---|---|---|---|

| unanimity | all | 147 (81 / 66) | +0.077 [+0.027, +0.125] | +0.258 [+0.185, +0.334] | -0.105 [-0.172, -0.047] |

| unanimity | 4-0 | 45 (29 / 16) | +0.106 [+0.012, +0.194] | +0.300 [+0.173, +0.435] | -0.087 [-0.237, +0.000] |

| unanimity | 3-1 | 28 (16 / 12) | +0.057 [-0.057, +0.168] | +0.206 [+0.052, +0.388] | -0.092 [-0.260, +0.000] |

| unanimity | with tie votes | 74 (36 / 38) | +0.066 [-0.005, +0.132] | +0.247 [+0.139, +0.354] | -0.116 [-0.208, -0.040] |

| majority | all | 147 (81 / 66) | +0.024 [-0.022, +0.070] | +0.202 [+0.134, +0.273] | -0.155 [-0.218, -0.097] |

| majority | 4-0 | 45 (29 / 16) | +0.020 [-0.074, +0.103] | +0.166 [+0.066, +0.276] | -0.125 [-0.293, +0.000] |

| majority | 3-1 | 28 (16 / 12) | -0.005 [-0.100, +0.088] | +0.131 [+0.006, +0.269] | -0.142 [-0.283, -0.025] |

| majority | with tie votes | 74 (36 / 38) | +0.046 [-0.021, +0.117] | +0.264 [+0.154, +0.384] | -0.171 [-0.255, -0.093] |



### Ten-judge posterior and Delta by human vote stratum (720 focal-by-pair-by-orientation rows, MP_A screening, as in final_a4.py)

Posterior = share of instances in band B (tau < q <= 0.5) with both co-judges voting T where T is the better response (human majority). Delta contribution = the stratum's share of the mean over rows of the gain from switching (sums over strata to the overall Delta); stratum-conditional Delta = the same restricted to the stratum's own instances. Strata use the human votes of the pair for the majority side (4-0, 3-1, with tie votes). 'Target 4-0 only' = the posterior computed on 4-0 items alone (the first stratum row). Bootstrap: prompt groups, same draws for all quantities.


720 rows, 95658 instances. 

| stratum | band-B-and-O instances | posterior [CI] | Delta contribution [CI] | stratum-conditional Delta [CI] |
|---|---|---|---|---|

| all | 5049 | 0.571 [0.510, 0.632] | +0.0070 [+0.0005, +0.0137] | +0.0070 [+0.0005, +0.0137] |

| 4-0 (= posterior using only 4-0 items as the target) | 1128 | 0.679 [0.556, 0.803] | +0.0039 [+0.0009, +0.0069] | +0.0125 [+0.0030, +0.0221] |

| 3-1 | 1011 | 0.604 [0.478, 0.728] | +0.0022 [-0.0004, +0.0049] | +0.0119 [-0.0024, +0.0251] |

| with tie votes | 2910 | 0.518 [0.428, 0.601] | +0.0009 [-0.0044, +0.0062] | +0.0018 [-0.0089, +0.0122] |

