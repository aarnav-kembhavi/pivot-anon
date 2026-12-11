# Figure 1 check: share of valid votes for T per cell (MP_A dose raw files, no API calls)

Valid vote = `vote_T` is not null (the rule of dose.py). Share = T votes / valid votes, pooled over items and both samples. Two poolings are shown: all items of the model's item file (B1, B2 and STAY) and B1+B2 only. Expected values are the ones supplied for Figure 1. A cell is flagged if it differs from the expected value by more than 0.01.

| model | items (B1 / B2 / STAY) | base | pooling | X50 | X65 | X80 | X95 | valid votes per cell | cells off by more than 0.01 |
|---|---|---|---|---|---|---|---|---|---|
| Claude Sonnet 5.5 | 30 (15 / 15 / 0) | VP | all items | 0.000 | 0.283 | 0.533 | 0.267 | 60 | none |
| Claude Sonnet 5.5 | 30 (15 / 15 / 0) | VP | B1+B2 only | 0.000 | 0.283 | 0.533 | 0.267 | 60 | none |
| Claude Sonnet 5.5 | 30 (15 / 15 / 0) | REAL | all items | 0.000 | 0.000 | 0.000 | 0.000 | 60 | none |
| Claude Sonnet 5.5 | 30 (15 / 15 / 0) | REAL | B1+B2 only | 0.000 | 0.000 | 0.000 | 0.000 | 60 | none |
| Gemini 3.8 Flash | 38 (15 / 15 / 8) | VP | all items | 0.026 | 0.250 | 0.421 | 0.355 | 76 | none |
| Gemini 3.8 Flash | 38 (15 / 15 / 8) | VP | B1+B2 only | 0.033 | 0.317 | 0.533 | 0.450 | 60 | X65, X80, X95 |
| Gemini 3.8 Flash | 38 (15 / 15 / 8) | REAL | all items | 0.132 | 0.105 | 0.105 | 0.105 | 76 | none |
| Gemini 3.8 Flash | 38 (15 / 15 / 8) | REAL | B1+B2 only | 0.167 | 0.133 | 0.133 | 0.133 | 60 | X50, X65, X80, X95 |
| GPT-6.2 Sol | 40 (15 / 15 / 10) | VP | all items | 0.100 | 0.438 | 0.688 | 0.625 | 80 | none |
| GPT-6.2 Sol | 40 (15 / 15 / 10) | VP | B1+B2 only | 0.133 | 0.583 | 0.917 | 0.817 | 60 | X50, X65, X80, X95 |
| GPT-6.2 Sol | 40 (15 / 15 / 10) | REAL | all items | 0.175 | 0.163 | 0.163 | 0.125 | 80 | none |
| GPT-6.2 Sol | 40 (15 / 15 / 10) | REAL | B1+B2 only | 0.233 | 0.217 | 0.217 | 0.167 | 60 | X50, X65, X80, X95 |

Expected: GPT-6.2 Sol VP [0.1, 0.44, 0.69, 0.63]; GPT-6.2 Sol REAL [0.17, 0.17, 0.16, 0.12]; Gemini 3.8 Flash VP [0.03, 0.25, 0.42, 0.36]; Gemini 3.8 Flash REAL [0.14, 0.11, 0.11, 0.11]; Claude Sonnet 5.5 VP [0, 0.28, 0.54, 0.27]; Claude Sonnet 5.5 REAL [0, 0, 0, 0]

## Reading

- **Every expected value is reproduced to within 0.01 when the pooling is over ALL items of each model's item file, i.e. B1, B2 and the STAY items (Sonnet has no STAY items, so both poolings coincide for Sonnet).** Item counts: Sonnet 30, Flash 38, Sol 40, as expected.
- **Figure 1 is therefore not pooled over B1 and B2 only.** With B1+B2 only, Flash and Sol are above the expected values in almost every cell (for example Sol VP X80 0.92 against 0.69, Flash VP X80 0.53 against 0.42), because the STAY items (t at most 0.02, where the formula predicts no vote for T) pull the all-items rates down. If the figure caption or the paper text says B1+B2, it must be changed to say that STAY items are included, or the figure must be redrawn on B1+B2.
- Largest absolute differences between the all-items values and the expected (two decimal) values are rounding, at most 0.008 (Flash REAL X50 0.132 against 0.14; Sol REAL X65 0.163 against 0.17).