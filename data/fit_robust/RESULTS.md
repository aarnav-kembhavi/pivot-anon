# Fit robustness: free intercept (a) and free effect of each X (b)

Plan reports/plans/FIT_ROBUST.md (hashed). Saved votes, first record per call key, cells X50 to X95. 95 percent cluster bootstrap (prompt groups, 2,000 resamples). p values are observation-level LR tests and anti-conservative; read the bootstrap intervals.

## Table 1: Eq. 2 against (a) free intercept

| source | judge | base | votes (items) | Eq. 2 w | Eq. 2 beta | (a) intercept a | (a) w | (a) beta | LR a=0 (p) | LR w=0 with intercept (p) | Eq. 2 reading | (a) reading | changes? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| POOL_A | Haiku (full) | VP | 304 (38) | -0.01 [-0.12, 0.06] | 3.03 [1.78, 8.14] | -2.71 [-4.16, 1.86] | 0.22 [0.03, 0.75] | 1.04 [0.29, 9.40] | 14.8 (0.000) | 2.6 (0.109) | consistent with blind | partial updating (w = 0.22) | **yes** |
| POOL_A | Haiku (full) | REAL | 304 (38) | -0.03 [-0.20, 0.06] | 1.93 [1.40, 3.03] | 0.62 [-0.92, 6.15] | -0.05 [-0.21, -0.00] | 2.44 [1.18, 11.15] | 1.5 (0.220) | 1.4 (0.23) | consistent with blind | consistent with blind | no |
| POOL_A | Sonnet | VP | 191 (24) | 0.17 [0.08, 0.24] | 1.39 [1.02, 1.91] | 0.01 [-0.96, 0.81] | 0.16 [0.09, 0.31] | 1.40 [0.71, 2.21] | 0.0 (0.979) | 7.6 (0.0057) | partial updating (w = 0.17) | partial updating (w = 0.16) | no |
| POOL_A | Sonnet | REAL | 185 | not identified (all votes equal) | | | | | | | | | |
| POOL_A | Opus | VP | 144 (18) | 0.02 [-0.04, 0.07] | 2.90 [1.91, 6.06] | -0.29 [-1.37, 10.38] | 0.03 [-0.03, 0.10] | 2.59 [1.60, 25.00] | 0.1 (0.731) | 0.3 (0.569) | consistent with blind | consistent with blind | no |
| POOL_A | Opus | REAL | 144 (18) | 0.00 [-0.02, 0.06] | 3.80 [2.22, 4.34] | 0.38 [-1.11, 18.79] | -0.00 [-0.00, -0.00] | 4.36 [2.32, 30.00] | 0.1 (0.801) | 0.0 (0.956) | consistent with blind | consistent with blind | no |
| MP_A | Sonnet | VP | 240 (30) | 0.14 [0.06, 0.23] | 1.37 [1.03, 1.86] | -0.16 [-0.87, 0.55] | 0.16 [0.06, 0.35] | 1.30 [0.71, 2.08] | 0.2 (0.620) | 9.2 (0.00247) | partial updating (w = 0.14) | partial updating (w = 0.16) | no |
| MP_A | Sonnet | REAL | 240 | not identified (all votes equal) | | | | | | | | | |
| MP_A | Flash | VP | 304 (38) | 0.25 [0.19, 0.31] | 2.17 [1.73, 2.96] | 0.82 [0.00, 1.90] | 0.18 [0.12, 0.25] | 2.62 [1.86, 4.16] | 5.8 (0.016) | 32.2 (1.41e-08) | partial updating (w = 0.25) | partial updating (w = 0.18) | no |
| MP_A | Flash | REAL | 304 (38) | 0.01 [-0.07, 0.09] | 2.23 [1.66, 3.79] | 0.70 [-0.90, 4.55] | -0.02 [-0.07, 0.06] | 2.85 [1.61, 10.92] | 2.3 (0.132) | 0.2 (0.642) | consistent with blind | consistent with blind | no |
| MP_A | GPT-6.2 Sol | VP | 320 (40) | 0.63 [0.52, 0.76] | 1.16 [0.89, 1.60] | 0.92 [0.35, 1.61] | 0.44 [0.31, 0.60] | 1.47 [1.11, 2.05] | 10.8 (0.001) | 69.5 (7.74e-17) | partial updating (w = 0.63) | partial updating (w = 0.44) | no |
| MP_A | GPT-6.2 Sol | REAL | 320 (40) | -0.06 [-0.23, 0.08] | 1.14 [0.73, 1.94] | 0.06 [-1.21, 1.68] | -0.06 [-0.19, 0.06] | 1.17 [0.49, 2.64] | 0.0 (0.852) | 0.9 (0.332) | consistent with blind | consistent with blind | no |
| MP_A | GPT-6 Luna | VP | 320 (40) | -0.18 [-0.60, 0.01] | 1.08 [0.59, 2.12] | -2.33 [-3.11, -1.34] | 0.46 [-0.20, 1.90] | 0.29 [0.02, 1.13] | 37.2 (0.000) | 2.0 (0.157) | consistent with blind | not determined | **yes** |
| MP_A | GPT-6 Luna | REAL | 320 (40) | 0.01 [-0.24, 0.14] | 0.90 [0.48, 1.78] | 0.02 [-1.09, 1.31] | 0.01 [-0.15, 0.17] | 0.91 [0.34, 2.39] | 0.0 (0.953) | 0.0 (0.933) | consistent with blind | consistent with blind | no |
| MP_A | DeepSeek V4 Flash | VP | 320 (40) | -0.19 [-0.93, 0.00] | 1.16 [0.51, 2.73] | -1.91 [-2.77, -0.88] | 0.18 [-0.80, 0.71] | 0.41 [0.12, 1.64] | 27.9 (0.000) | 0.6 (0.442) | consistent with blind | consistent with blind | no |
| MP_A | DeepSeek V4 Flash | REAL | 320 (40) | -0.22 [-0.91, 0.03] | 0.75 [0.32, 2.23] | -1.07 [-2.33, 0.59] | 0.00 [-0.22, 0.55] | 0.41 [0.09, 2.61] | 13.4 (0.000) | 0.0 (0.982) | consistent with blind | consistent with blind | no |
| MP_A | DeepSeek V4 Pro | VP | 303 (38) | -0.05 [-0.18, 0.03] | 1.69 [1.25, 2.59] | -0.54 [-1.49, 0.44] | -0.01 [-0.13, 0.10] | 1.37 [0.75, 2.61] | 2.1 (0.143) | 0.0 (0.923) | consistent with blind | consistent with blind | no |
| MP_A | DeepSeek V4 Pro | REAL | 304 (38) | 0.05 [-0.07, 0.12] | 2.19 [1.35, 4.30] | -0.44 [-1.84, 1.43] | 0.09 [0.02, 0.20] | 1.90 [0.80, 5.48] | 1.4 (0.239) | 3.6 (0.0569) | consistent with blind | partial updating (w = 0.09) | **yes** |
| MP_A | Qwen3.8 27B off | VP | 271 (40) | -0.00 [-0.18, 0.12] | 1.17 [0.79, 1.84] | 0.84 [-0.40, 2.40] | -0.07 [-0.20, 0.03] | 1.57 [0.93, 2.79] | 4.3 (0.037) | 1.5 (0.219) | consistent with blind | consistent with blind | no |
| MP_A | Qwen3.8 27B off | REAL | 301 (40) | 0.01 [-0.10, 0.11] | 1.25 [0.97, 1.75] | 0.37 [-0.41, 1.37] | -0.02 [-0.11, 0.07] | 1.44 [0.97, 2.32] | 1.1 (0.286) | 0.1 (0.738) | consistent with blind | consistent with blind | no |
| MP_A | Qwen3.8 27B on | VP | 235 (31) | 0.35 [0.28, 0.43] | 1.86 [1.37, 2.65] | 0.07 [-0.67, 0.89] | 0.34 [0.24, 0.50] | 1.90 [1.25, 2.95] | 0.1 (0.816) | 62.0 (3.43e-15) | partial updating (w = 0.35) | partial updating (w = 0.34) | no |
| MP_A | Qwen3.8 27B on | REAL | 244 (31) | 0.00 [-0.06, 0.05] | 3.41 [2.03, 8.03] | -0.78 [-4.13, 5.29] | 0.03 [-0.02, 0.65] | 2.50 [0.48, 21.19] | 1.9 (0.164) | 0.6 (0.439) | consistent with blind | consistent with blind | no |
| MP_A | Opus (MP_A, new) | VP | 240 (30) | 0.14 [0.09, 0.19] | 3.41 [2.89, 4.34] | 0.43 [-0.76, 2.58] | 0.12 [0.06, 0.18] | 3.84 [2.95, 6.62] | 0.5 (0.461) | 23.8 (1.09e-06) | partial updating (w = 0.14) | partial updating (w = 0.12) | no |
| MP_A | Opus (MP_A, new) | REAL | 240 (30) | 0.00 [-0.01, 0.03] | 5.51 [3.76, 7.67] | 5.38 [-1.33, 14.24] | -0.01 [-0.01, 0.02] | 15.66 [4.67, 30.00] | 4.5 (0.033) | 0.1 (0.706) | consistent with blind | consistent with blind | no |
| MP_A | Haiku (MP_A, new) | VP | 304 (38) | 0.04 [-0.01, 0.08] | 5.00 [3.97, 8.11] | -1.87 [-3.75, 0.47] | 0.12 [0.03, 0.24] | 2.81 [1.78, 6.94] | 5.2 (0.022) | 6.3 (0.0118) | consistent with blind | partial updating (w = 0.12) | **yes** |
| MP_A | Haiku (MP_A, new) | REAL | 304 (38) | 0.02 [-0.05, 0.06] | 4.44 [2.92, 9.64] | -0.59 [-26.89, 7.25] | 0.03 [-0.00, 0.17] | 3.64 [-2.23, 27.57] | 0.5 (0.461) | 0.8 (0.383) | consistent with blind | consistent with blind | no |
| MP_B | Qwen3.8 27B on, Wafer (MP_B, new) | VP | 230 (30) | 0.30 [0.21, 0.39] | 1.48 [1.09, 2.12] | -0.22 [-0.88, 0.42] | 0.34 [0.22, 0.52] | 1.38 [0.85, 2.20] | 0.5 (0.495) | 37.6 (8.62e-10) | partial updating (w = 0.30) | partial updating (w = 0.34) | no |
| MP_B | Qwen3.8 27B on, Wafer (MP_B, new) | REAL | 239 (30) | -0.07 [-0.34, 0.06] | 2.02 [0.86, 7.92] | -1.57 [-3.15, 3.35] | 0.06 [-0.25, 0.49] | 0.99 [0.01, 14.58] | 10.8 (0.001) | 0.3 (0.594) | consistent with blind | consistent with blind | no |
| MP_A | Qwen3.8 27B off, Wafer (B8, new) | VP | 248 (31) | -0.04 [-0.29, 0.07] | 1.54 [0.85, 3.53] | -0.47 [-1.64, 0.72] | 0.00 [-0.29, 0.11] | 1.27 [0.38, 3.56] | 1.6 (0.199) | 0.0 (0.977) | consistent with blind | consistent with blind | no |

## Table 2: (b) a separate free effect for each X (fitted rate contrasts)

Contrasts are differences in the fitted T vote rate (same item mix at every X) with 95 percent cluster bootstrap intervals; 'Eq. 2' is the same quantity under Eq. 2 (point estimate). Logit g values are in results.json. separated cells: a cell with all votes 0 or all 1 (its g goes to the clip, the fitted rate is about 0 or 1).

| source | judge | base | votes | rate50 | q65-q50 [CI] | q80-q50 [CI] | q95-q50 [CI] | q95-q80 [CI] | Eq. 2 (65, 80, 95, 95-80) | LR any X effect (p) | LR Eq. 2 vs (b) (p) | Eq. 2 reading | responds to X under (b)? | changes? | separated cells |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| POOL_A | Haiku (full) | VP | 304 | 0.01 | 0.00 [-0.04, 0.04] | 0.04 [-0.01, 0.12] | 0.04 [0.00, 0.09] | 0.00 [-0.05, 0.05] | -0.00, -0.00, -0.01, -0.00 | 4.1 (0.255) | 16.3 (0.001) | consistent with blind | no | no | none |
| POOL_A | Haiku (full) | REAL | 304 | 0.13 | -0.05 [-0.13, 0.01] | -0.01 [-0.08, 0.05] | -0.07 [-0.13, -0.01] | -0.05 [-0.12, 0.00] | -0.01, -0.01, -0.03, -0.01 | 3.0 (0.388) | 3.1 (0.378) | consistent with blind | yes | **yes** | none |
| POOL_A | Sonnet | VP | 191 | 0.02 | 0.22 [0.09, 0.36] | 0.37 [0.20, 0.56] | 0.25 [0.14, 0.37] | -0.12 [-0.33, 0.06] | 0.03, 0.09, 0.21, 0.12 | 28.3 (3.19e-06) | 20.6 (0.000) | partial updating (w = 0.17) | yes | no | none |
| POOL_A | Opus | VP | 144 | 0.03 | 0.08 [0.00, 0.17] | 0.08 [-0.03, 0.25] | 0.06 [-0.00, 0.14] | -0.03 [-0.19, 0.11] | 0.00, 0.01, 0.03, 0.01 | 2.8 (0.424) | 2.6 (0.459) | consistent with blind | no | no | none |
| POOL_A | Opus | REAL | 144 | 0.06 | 0.00 [-0.00, 0.00] | -0.03 [-0.11, -0.02] | 0.00 [-0.00, 0.00] | 0.03 [0.02, 0.11] | 0.00, 0.00, 0.00, 0.00 | 0.5 (0.909) | 0.6 (0.896) | consistent with blind | yes | **yes** | none |
| MP_A | Sonnet | VP | 240 | 0.00 | 0.28 [0.15, 0.43] | 0.53 [0.38, 0.67] | 0.27 [0.15, 0.40] | -0.27 [-0.42, -0.12] | 0.04, 0.09, 0.20, 0.11 | 64.0 (8.34e-14) | 55.0 (0.000) | partial updating (w = 0.14) | yes | no | X50 |
| MP_A | Flash | VP | 304 | 0.03 | 0.22 [0.11, 0.36] | 0.39 [0.25, 0.54] | 0.33 [0.21, 0.47] | -0.07 [-0.17, 0.04] | 0.06, 0.15, 0.36, 0.21 | 68.5 (8.85e-15) | 42.1 (0.000) | partial updating (w = 0.25) | yes | no | none |
| MP_A | Flash | REAL | 304 | 0.13 | -0.03 [-0.12, 0.04] | -0.03 [-0.11, 0.03] | -0.03 [-0.12, 0.04] | 0.00 [-0.07, 0.07] | 0.00, 0.01, 0.01, 0.01 | 0.5 (0.919) | 2.5 (0.467) | consistent with blind | no | no | none |
| MP_A | GPT-6.2 Sol | VP | 320 | 0.10 | 0.34 [0.20, 0.49] | 0.59 [0.46, 0.72] | 0.52 [0.39, 0.66] | -0.06 [-0.15, 0.01] | 0.13, 0.31, 0.58, 0.27 | 118.8 (1.42e-25) | 60.1 (0.000) | partial updating (w = 0.63) | yes | no | none |
| MP_A | GPT-6.2 Sol | REAL | 320 | 0.17 | -0.01 [-0.09, 0.06] | -0.01 [-0.09, 0.07] | -0.05 [-0.14, 0.04] | -0.04 [-0.10, 0.01] | -0.01, -0.02, -0.04, -0.02 | 1.0 (0.795) | 0.1 (0.989) | consistent with blind | no | no | none |
| MP_A | GPT-6 Luna | VP | 320 | 0.05 | 0.00 [-0.07, 0.06] | 0.05 [-0.04, 0.15] | 0.05 [-0.02, 0.15] | 0.00 [-0.07, 0.06] | -0.03, -0.06, -0.10, -0.05 | 3.0 (0.395) | 38.2 (0.000) | consistent with blind | no | no | none |
| MP_A | GPT-6 Luna | REAL | 320 | 0.24 | -0.09 [-0.16, -0.01] | -0.02 [-0.09, 0.05] | -0.02 [-0.11, 0.07] | 0.00 [-0.09, 0.10] | 0.00, 0.00, 0.01, 0.00 | 2.5 (0.478) | 2.5 (0.479) | consistent with blind | no | no | none |
| MP_A | DeepSeek V4 Flash | VP | 320 | 0.08 | -0.01 [-0.09, 0.06] | 0.00 [-0.07, 0.09] | 0.02 [-0.06, 0.11] | 0.02 [-0.06, 0.11] | -0.03, -0.06, -0.11, -0.05 | 0.8 (0.842) | 28.1 (0.000) | consistent with blind | no | no | none |
| MP_A | DeepSeek V4 Flash | REAL | 320 | 0.15 | -0.04 [-0.10, 0.02] | 0.00 [-0.06, 0.06] | -0.01 [-0.06, 0.04] | -0.01 [-0.07, 0.04] | -0.03, -0.06, -0.12, -0.06 | 0.7 (0.876) | 14.1 (0.003) | consistent with blind | no | no | none |
| MP_A | DeepSeek V4 Pro | VP | 303 | 0.13 | -0.04 [-0.13, 0.04] | -0.04 [-0.12, 0.04] | -0.02 [-0.07, 0.04] | 0.03 [-0.04, 0.09] | -0.01, -0.02, -0.04, -0.02 | 1.2 (0.765) | 3.3 (0.350) | consistent with blind | no | no | none |
| MP_A | DeepSeek V4 Pro | REAL | 304 | 0.11 | -0.04 [-0.11, 0.01] | 0.07 [0.00, 0.13] | 0.07 [0.00, 0.13] | -0.00 [-0.07, 0.07] | 0.01, 0.03, 0.06, 0.03 | 7.1 (0.0696) | 4.8 (0.184) | consistent with blind | no | no | none |
| MP_A | Qwen3.8 27B off | VP | 271 | 0.21 | -0.02 [-0.09, 0.05] | -0.06 [-0.14, 0.03] | -0.07 [-0.17, 0.03] | -0.01 [-0.11, 0.08] | -0.00, -0.00, -0.00, -0.00 | 1.8 (0.622) | 4.6 (0.205) | consistent with blind | no | no | none |
| MP_A | Qwen3.8 27B off | REAL | 301 | 0.20 | -0.06 [-0.14, 0.02] | -0.04 [-0.13, 0.05] | -0.03 [-0.12, 0.05] | 0.00 [-0.08, 0.09] | 0.00, 0.01, 0.01, 0.01 | 1.2 (0.744) | 2.3 (0.519) | consistent with blind | no | no | none |
| MP_A | Qwen3.8 27B on | VP | 235 | 0.05 | 0.30 [0.17, 0.44] | 0.47 [0.32, 0.63] | 0.61 [0.46, 0.76] | 0.14 [-0.04, 0.30] | 0.10, 0.26, 0.57, 0.31 | 79.0 (5.11e-17) | 17.0 (0.001) | partial updating (w = 0.35) | yes | no | none |
| MP_A | Qwen3.8 27B on | REAL | 244 | 0.05 | 0.05 [-0.00, 0.13] | 0.02 [-0.03, 0.07] | 0.05 [-0.02, 0.12] | 0.03 [-0.05, 0.13] | 0.00, 0.00, 0.00, 0.00 | 1.8 (0.624) | 3.1 (0.376) | consistent with blind | no | no | none |
| MP_A | Opus (MP_A, new) | VP | 240 | 0.02 | 0.13 [0.05, 0.23] | 0.18 [0.08, 0.30] | 0.30 [0.15, 0.45] | 0.12 [0.02, 0.22] | 0.04, 0.10, 0.29, 0.18 | 29.5 (1.73e-06) | 6.3 (0.097) | partial updating (w = 0.14) | yes | no | none |
| MP_A | Opus (MP_A, new) | REAL | 240 | 0.05 | -0.03 [-0.08, -0.01] | -0.05 [-0.13, -0.02] | -0.02 [-0.05, 0.00] | 0.03 [0.01, 0.08] | 0.00, 0.00, 0.00, 0.00 | 5.2 (0.159) | 9.6 (0.023) | consistent with blind | yes | **yes** | X80 |
| MP_A | Haiku (MP_A, new) | VP | 304 | 0.00 | 0.03 [0.00, 0.07] | 0.07 [0.01, 0.13] | 0.08 [0.01, 0.16] | 0.01 [-0.04, 0.07] | 0.01, 0.02, 0.05, 0.03 | 10.5 (0.015) | 9.3 (0.025) | consistent with blind | yes | **yes** | X50 |
| MP_A | Haiku (MP_A, new) | REAL | 304 | 0.04 | 0.00 [0.00, 0.00] | 0.00 [-0.04, 0.04] | 0.03 [-0.00, 0.07] | 0.03 [0.00, 0.07] | 0.00, 0.01, 0.02, 0.01 | 0.9 (0.822) | 0.7 (0.875) | consistent with blind | no | no | none |
| MP_B | Qwen3.8 27B on, Wafer (MP_B, new) | VP | 230 | 0.02 | 0.27 [0.13, 0.41] | 0.51 [0.34, 0.67] | 0.49 [0.33, 0.64] | -0.02 [-0.17, 0.11] | 0.08, 0.19, 0.42, 0.23 | 65.3 (4.25e-14) | 28.2 (0.000) | partial updating (w = 0.30) | yes | no | none |
| MP_B | Qwen3.8 27B on, Wafer (MP_B, new) | REAL | 239 | 0.05 | 0.04 [-0.03, 0.12] | 0.03 [0.00, 0.08] | 0.03 [-0.03, 0.10] | -0.00 [-0.08, 0.08] | -0.02, -0.03, -0.07, -0.03 | 0.9 (0.836) | 11.3 (0.010) | consistent with blind | no | no | none |
| MP_A | Qwen3.8 27B off, Wafer (B8, new) | VP | 248 | 0.15 | 0.03 [-0.05, 0.11] | -0.03 [-0.11, 0.03] | 0.02 [-0.11, 0.13] | 0.05 [-0.06, 0.16] | -0.01, -0.02, -0.04, -0.02 | 1.3 (0.741) | 2.9 (0.407) | consistent with blind | no | no | none |

Rows whose reading changes under (a): 4 ['POOL_A|haiku|VP', 'MP_A|gpt6luna|VP', 'MP_A|dspro|REAL', 'MP_A|haiku_mp|VP']. Rows whose conclusion changes under (b): 4 ['POOL_A|haiku|REAL', 'POOL_A|opus|REAL', 'MP_A|opus_mp|REAL', 'MP_A|haiku_mp|VP'].