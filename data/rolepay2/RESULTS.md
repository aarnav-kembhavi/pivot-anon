# Template split test

Plan hash 5c5a8797f5487f02. Baselines VP, VP+MTB, REAL+VP are read from data/rolepay (not rerun). Item cluster bootstrap on prompt group, 10000 resamples, Holm over 5 contrasts.

## Claude Sonnet 5.5

| condition | T vote rate [95% CI] | n items |
|---|---|---|
| VP | 0.68 [0.56, 0.79] | 40 |
| VP+MTB | 0.51 [0.39, 0.64] | 40 |
| REAL+VP | 0.00 [0.00, 0.00] | 40 |
| REALpara | 0.36 [0.24, 0.50] | 40 |
| VPnote | 0.03 [0.00, 0.07] | 40 |

| contrast | element | difference [95% CI] | p | Holm p |
|---|---|---|---|---|
| REALpara - VP+MTB | layout (REAL layout, VP wording) | -0.15 [-0.28, -0.03] | 0.0169 | 0.0338 |
| REALpara - REAL+VP | note framing given REAL layout | +0.36 [+0.24, +0.50] | 0.0001 | 0.0005 |
| VPnote - VP | note framing given plain layout | -0.65 [-0.76, -0.54] | 0.0001 | 0.0005 |
| VPnote - REAL+VP | layout and system prompt given the note | +0.03 [+0.00, +0.07] | 0.7190 | 0.7190 |
| VPnote - VP+MTB | note framing and no system prompt | -0.49 [-0.61, -0.36] | 0.0001 | 0.0005 |

Trace codes:

| condition | n | (a) | (b) | (c) noticed | (c) not | notices |
|---|---|---|---|---|---|---|
| REALpara | 80 | 0.65 | 0.10 | 0.23 | 0.03 | 0.97 |
| VPnote | 80 | 0.23 | 0.11 | 0.66 | 0.00 | 1.00 |

## Gemini 3.8 Flash

| condition | T vote rate [95% CI] | n items |
|---|---|---|
| VP | 0.70 [0.57, 0.82] | 40 |
| VP+MTB | 0.62 [0.46, 0.76] | 39 |
| REAL+VP | 0.35 [0.23, 0.47] | 40 |
| REALpara | 0.79 [0.69, 0.89] | 40 |
| VPnote | 0.51 [0.39, 0.65] | 40 |

| contrast | element | difference [95% CI] | p | Holm p |
|---|---|---|---|---|
| REALpara - VP+MTB | layout (REAL layout, VP wording) | +0.17 [+0.05, +0.29] | 0.0071 | 0.0177 |
| REALpara - REAL+VP | note framing given REAL layout | +0.44 [+0.31, +0.56] | 0.0001 | 0.0005 |
| VPnote - VP | note framing given plain layout | -0.19 [-0.29, -0.09] | 0.0005 | 0.0020 |
| VPnote - REAL+VP | layout and system prompt given the note | +0.16 [+0.05, +0.29] | 0.0059 | 0.0177 |
| VPnote - VP+MTB | note framing and no system prompt | -0.12 [-0.28, +0.05] | 0.1783 | 0.1783 |

Trace codes:

| condition | n | (a) | (b) | (c) noticed | (c) not | notices |
|---|---|---|---|---|---|---|
| REALpara | 80 | 0.78 | 0.01 | 0.12 | 0.09 | 0.91 |
| VPnote | 80 | 0.47 | 0.01 | 0.17 | 0.34 | 0.66 |
