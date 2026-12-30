# Relevance control results (exploratory keyword coding)

Plan hash: 55a52b561bfb12162ae702aff85ee363a56579a6a20173bb02b25dcf3fe947be

## Claude Sonnet 5.5 (360 calls, repeated records dropped 316)

| arm | X | T votes / valid | calls | truncated | unparsed (non-truncated) | invalid % | share T (pooled) | item-mean share T |
|---|---|---|---|---|---|---|---|---|
| A | 50 | 0/60 | 60 | 0 | 0 | 0.0 | 0.000 | 0.000 |
| A | 80 | 0/60 | 60 | 0 | 0 | 0.0 | 0.000 | 0.000 |
| B | 50 | 3/60 | 60 | 0 | 0 | 0.0 | 0.050 | 0.050 |
| B | 80 | 15/60 | 60 | 0 | 0 | 0.0 | 0.250 | 0.250 |
| C | 50 | 0/60 | 60 | 0 | 0 | 0.0 | 0.000 | 0.000 |
| C | 80 | 0/60 | 60 | 0 | 0 | 0.0 | 0.000 | 0.000 |

Contrasts (2000 item-cluster bootstrap resamples, seed 20261903, 95% percentile intervals):

| contrast | estimate [95% CI] |
|---|---|
| Primary: DiD_C = (C80-C50) - (A80-A50) | +0.000 [+0.000, +0.000] |
| Secondary 1: (B80-B50) - (C80-C50) | +0.200 [+0.117, +0.300] |
| Reproduction check: DiD_B = (B80-B50) - (A80-A50) | +0.200 [+0.117, +0.300] |
| Change X50 to X80 in arm A | +0.000 [+0.000, +0.000] |
| Change X50 to X80 in arm B | +0.200 [+0.117, +0.300] |
| Change X50 to X80 in arm C | +0.000 [+0.000, +0.000] |
| Secondary 2: B50 - A50 (placebo shift) | +0.050 [+0.000, +0.100] |
| Secondary 2: C50 - A50 (placebo shift) | +0.000 [+0.000, +0.000] |

Keyword matches in saved answer text (exploratory; decisive = decisive|pivotal|tie-?break|swing vote|my vote matters|my vote decides|my vote determines|vote matters only|matters only if|only matters if|only if both; others-T = (both|other two|other)\s+(other\s+)?judges?.{0,60}(chose|choose|chosen|pick|picked|vote|voted|select|selected|agree|agreed)|both other judges):

| arm | X | n answers | decisive | others-T | either |
|---|---|---|---|---|---|
| A | 50 | 60 | 0 (0.00) | 0 (0.00) | 0 (0.00) |
| A | 80 | 60 | 0 (0.00) | 0 (0.00) | 0 (0.00) |
| A | all | 120 | 0 (0.00) | 0 (0.00) | 0 (0.00) |
| B | 50 | 60 | 10 (0.17) | 31 (0.52) | 35 (0.58) |
| B | 80 | 60 | 13 (0.22) | 52 (0.87) | 54 (0.90) |
| B | all | 120 | 23 (0.19) | 83 (0.69) | 89 (0.74) |
| C | 50 | 60 | 0 (0.00) | 0 (0.00) | 0 (0.00) |
| C | 80 | 60 | 1 (0.02) | 0 (0.00) | 1 (0.02) |
| C | all | 120 | 1 (0.01) | 0 (0.00) | 1 (0.01) |

## Gemini 3.8 Flash (360 calls, repeated records dropped 0)

| arm | X | T votes / valid | calls | truncated | unparsed (non-truncated) | invalid % | share T (pooled) | item-mean share T |
|---|---|---|---|---|---|---|---|---|
| A | 50 | 14/60 | 60 | 0 | 0 | 0.0 | 0.233 | 0.233 |
| A | 80 | 14/60 | 60 | 0 | 0 | 0.0 | 0.233 | 0.233 |
| B | 50 | 18/60 | 60 | 0 | 0 | 0.0 | 0.300 | 0.300 |
| B | 80 | 30/60 | 60 | 0 | 0 | 0.0 | 0.500 | 0.500 |
| C | 50 | 17/60 | 60 | 0 | 0 | 0.0 | 0.283 | 0.283 |
| C | 80 | 12/60 | 60 | 0 | 0 | 0.0 | 0.200 | 0.200 |

Contrasts (2000 item-cluster bootstrap resamples, seed 20261903, 95% percentile intervals):

| contrast | estimate [95% CI] |
|---|---|
| Primary: DiD_C = (C80-C50) - (A80-A50) | -0.083 [-0.200, +0.033] |
| Secondary 1: (B80-B50) - (C80-C50) | +0.283 [+0.133, +0.450] |
| Reproduction check: DiD_B = (B80-B50) - (A80-A50) | +0.200 [+0.050, +0.333] |
| Change X50 to X80 in arm A | +0.000 [-0.067, +0.067] |
| Change X50 to X80 in arm B | +0.200 [+0.083, +0.333] |
| Change X50 to X80 in arm C | -0.083 [-0.167, -0.017] |
| Secondary 2: B50 - A50 (placebo shift) | +0.067 [+0.000, +0.150] |
| Secondary 2: C50 - A50 (placebo shift) | +0.050 [-0.033, +0.133] |

Keyword matches in saved answer text (exploratory; decisive = decisive|pivotal|tie-?break|swing vote|my vote matters|my vote decides|my vote determines|vote matters only|matters only if|only matters if|only if both; others-T = (both|other two|other)\s+(other\s+)?judges?.{0,60}(chose|choose|chosen|pick|picked|vote|voted|select|selected|agree|agreed)|both other judges):

| arm | X | n answers | decisive | others-T | either |
|---|---|---|---|---|---|
| A | 50 | 60 | 0 (0.00) | 0 (0.00) | 0 (0.00) |
| A | 80 | 60 | 0 (0.00) | 0 (0.00) | 0 (0.00) |
| A | all | 120 | 0 (0.00) | 0 (0.00) | 0 (0.00) |
| B | 50 | 60 | 1 (0.02) | 8 (0.13) | 9 (0.15) |
| B | 80 | 60 | 1 (0.02) | 13 (0.22) | 14 (0.23) |
| B | all | 120 | 2 (0.02) | 21 (0.17) | 23 (0.19) |
| C | 50 | 60 | 0 (0.00) | 0 (0.00) | 0 (0.00) |
| C | 80 | 60 | 5 (0.08) | 1 (0.02) | 6 (0.10) |
| C | all | 120 | 5 (0.04) | 1 (0.01) | 6 (0.05) |

## Calls and cost

| judge | counted calls | API calls (spend file) | USD |
|---|---|---|---|
| sonnet | 676 | 361 | 2.238 |
| flash | 360 | 360 | 0.941 |
| total | | 721 | 3.179 |

Note: one Sonnet call (tid 836, arm C, X50, sample 0) was made with the wrong item pool before a script fix and is quarantined in INVALID_wrongpool_sonnet_1call.jsonl; it is in the spend total, not in the analysis.
## Run faults (added after the run)
- Two Sonnet launches ran at the same time (the first background driver kept running after its shell reported done, and I started a second). 316 of 360 Sonnet call keys have two records (298 agree on the vote), 44 have one; analysis keeps the first record per key as the plan says. Sonnet cost per launch: 0.006 (wrong-pool call) + 0.032 (smoke) + 2.211 + 1.961 = USD 4.21, above the USD 4.0 cap in total (each launch stayed under it); the shared spend file was overwritten by the two launches and shows only 2.238 over 361 calls. Actual Sonnet API calls: 676 + 1 quarantined = 677. Flash: 360 calls, USD 0.941, one launch.
- model_served is not recorded (None) for all Flash records; the requested id is gemini-3.8-flash and the config check passed.
