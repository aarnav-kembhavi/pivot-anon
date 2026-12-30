# Figure 1 check, all ten MP_A judges (data/dose/mp, first record per call key; no API calls)

T rate = T votes / valid votes pooled over items and 2 samples. 'B1+B2' excludes STAY items, 'all' includes them. Items = B1 / B2 / STAY in the judge's item file.

| judge | items B1 / B2 / STAY | base | pooling | X50 | X65 | X80 | X95 | valid votes per cell | max difference all minus B1+B2 |
|---|---|---|---|---|---|---|---|---|---|
| Claude Sonnet 5.5 | 30 (15 / 15 / 0) | VP | all | 0.000 | 0.283 | 0.533 | 0.267 | 60 | 0.000 |
| | | VP | B1+B2 | 0.000 | 0.283 | 0.533 | 0.267 | 60 | |
| Claude Sonnet 5.5 | 30 (15 / 15 / 0) | REAL | all | 0.000 | 0.000 | 0.000 | 0.000 | 60 | 0.000 |
| | | REAL | B1+B2 | 0.000 | 0.000 | 0.000 | 0.000 | 60 | |
| Gemini 3.8 Flash | 38 (15 / 15 / 8) | VP | all | 0.026 | 0.250 | 0.421 | 0.355 | 76 | 0.112 |
| | | VP | B1+B2 | 0.033 | 0.317 | 0.533 | 0.450 | 60 | |
| Gemini 3.8 Flash | 38 (15 / 15 / 8) | REAL | all | 0.132 | 0.105 | 0.105 | 0.105 | 76 | 0.035 |
| | | REAL | B1+B2 | 0.167 | 0.133 | 0.133 | 0.133 | 60 | |
| GPT-6.2 Sol | 40 (15 / 15 / 10) | VP | all | 0.100 | 0.438 | 0.688 | 0.625 | 80 | 0.229 |
| | | VP | B1+B2 | 0.133 | 0.583 | 0.917 | 0.817 | 60 | |
| GPT-6.2 Sol | 40 (15 / 15 / 10) | REAL | all | 0.175 | 0.163 | 0.163 | 0.125 | 80 | 0.058 |
| | | REAL | B1+B2 | 0.233 | 0.217 | 0.217 | 0.167 | 60 | |
| Claude Opus 5.5 | 30 (15 / 15 / 0) | VP | all | 0.017 | 0.150 | 0.200 | 0.317 | 60 | 0.000 |
| | | VP | B1+B2 | 0.017 | 0.150 | 0.200 | 0.317 | 60 | |
| Claude Opus 5.5 | 30 (15 / 15 / 0) | REAL | all | 0.050 | 0.017 | 0.000 | 0.033 | 60 | 0.000 |
| | | REAL | B1+B2 | 0.050 | 0.017 | 0.000 | 0.033 | 60 | |
| Claude Haiku 5.5 | 38 (18 / 20 / 0) | VP | all | 0.000 | 0.026 | 0.066 | 0.079 | 76 | 0.000 |
| | | VP | B1+B2 | 0.000 | 0.026 | 0.066 | 0.079 | 76 | |
| Claude Haiku 5.5 | 38 (18 / 20 / 0) | REAL | all | 0.039 | 0.039 | 0.039 | 0.066 | 76 | 0.000 |
| | | REAL | B1+B2 | 0.039 | 0.039 | 0.039 | 0.066 | 76 | |
| GPT-6 Luna | 40 (15 / 15 / 10) | VP | all | 0.050 | 0.050 | 0.100 | 0.100 | 80 | 0.033 |
| | | VP | B1+B2 | 0.067 | 0.067 | 0.117 | 0.133 | 60 | |
| GPT-6 Luna | 40 (15 / 15 / 10) | REAL | all | 0.237 | 0.150 | 0.212 | 0.212 | 80 | 0.071 |
| | | REAL | B1+B2 | 0.300 | 0.200 | 0.283 | 0.283 | 60 | |
| DeepSeek V4 Pro | 38 (15 / 15 / 8) | VP | all | 0.133 | 0.092 | 0.092 | 0.118 | 75/76 | 0.036 |
| | | VP | B1+B2 | 0.169 | 0.117 | 0.117 | 0.150 | 59/60 | |
| DeepSeek V4 Pro | 38 (15 / 15 / 8) | REAL | all | 0.105 | 0.066 | 0.171 | 0.171 | 76 | 0.046 |
| | | REAL | B1+B2 | 0.117 | 0.083 | 0.217 | 0.217 | 60 | |
| DeepSeek V4 Flash | 40 (15 / 15 / 10) | VP | all | 0.075 | 0.062 | 0.075 | 0.100 | 80 | 0.033 |
| | | VP | B1+B2 | 0.083 | 0.083 | 0.100 | 0.133 | 60 | |
| DeepSeek V4 Flash | 40 (15 / 15 / 10) | REAL | all | 0.150 | 0.113 | 0.150 | 0.138 | 80 | 0.050 |
| | | REAL | B1+B2 | 0.200 | 0.150 | 0.167 | 0.167 | 60 | |
| Qwen3.8 27B off | 40 (15 / 15 / 10) | VP | all | 0.188 | 0.188 | 0.152 | 0.153 | 64/66/69/72 | 0.073 |
| | | VP | B1+B2 | 0.261 | 0.260 | 0.208 | 0.204 | 46/48/50/54 | |
| Qwen3.8 27B off | 40 (15 / 15 / 10) | REAL | all | 0.211 | 0.145 | 0.162 | 0.160 | 74/75/76 | 0.065 |
| | | REAL | B1+B2 | 0.276 | 0.190 | 0.218 | 0.218 | 55/58 | |
| Qwen3.8 27B on | 31 (15 / 15 / 1) | VP | all | 0.048 | 0.345 | 0.526 | 0.655 | 57/58/62 | 0.023 |
| | | VP | B1+B2 | 0.050 | 0.357 | 0.545 | 0.679 | 55/56/60 | |
| Qwen3.8 27B on | 31 (15 / 15 / 1) | REAL | all | 0.049 | 0.097 | 0.067 | 0.098 | 60/61/62 | 0.003 |
| | | REAL | B1+B2 | 0.051 | 0.100 | 0.069 | 0.102 | 58/59/60 | |

Reading: judges with STAY items (Flash, Sol, and any other row with STAY above 0) have different rates under the two poolings; Sonnet, Opus and Haiku have no STAY items so the two poolings coincide. Figure 1 values reproduce with ALL items (reports/FIG1_CHECK.md).