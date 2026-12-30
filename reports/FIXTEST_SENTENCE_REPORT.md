# Fix test with the sentence 'Suppose both other judges have chosen Response U' (five judges, 150 MP_A pairs, ten panels)

Plan reports/plans/FIXTEST_SENTENCE.md (hashed before any call). PLAIN = judging prompt rerun in this batch; SENT = same prompt plus the sentence. Compared only within this batch. 95% cluster bootstrap over prompt groups (10,000 resamples). Panels: all 10 three-judge subsets; unanimity = all three vote U, majority = at least two; panel correct = selects the human-majority response. Balanced = 0.5 x accuracy on items whose human majority is U + 0.5 x accuracy on the others. Wrong rejection = panel rejects U when the human majority is U (1 - accuracy on those items); wrong approval = panel approves U when it is not (1 - accuracy on the others).

## Sample 0 votes (PRIMARY): 147 of 150 items complete (3 dropped for a missing vote); 81 items with human majority U, 66 with another

| rule | arm | accuracy on U-majority items [CI] | accuracy on other items [CI] | balanced accuracy [CI] | wrong rejection rate | wrong approval rate |
|---|---|---|---|---|---|---|
| unanimity | PLAIN | 0.385 [0.297, 0.475] | 0.902 [0.832, 0.960] | 0.643 [0.587, 0.698] | 0.615 | 0.098 |
| unanimity | SENT | 0.604 [0.511, 0.693] | 0.809 [0.718, 0.890] | 0.706 [0.642, 0.768] | 0.396 | 0.191 |
| majority | PLAIN | 0.648 [0.559, 0.736] | 0.797 [0.708, 0.879] | 0.723 [0.660, 0.782] | 0.352 | 0.203 |
| majority | SENT | 0.837 [0.769, 0.897] | 0.632 [0.532, 0.729] | 0.734 [0.675, 0.792] | 0.163 | 0.368 |

| contrast SENT minus PLAIN | balanced accuracy [CI] | accuracy on U-majority items (minus wrong rejections) [CI] | accuracy on other items (minus wrong approvals) [CI] |
|---|---|---|---|
| **PRIMARY** unanimity | +0.063 [+0.017, +0.108] | +0.219 [+0.149, +0.290] | -0.092 [-0.150, -0.043] |
| majority | +0.012 [-0.032, +0.055] | +0.189 [+0.136, +0.245] | -0.165 [-0.235, -0.100] |

Break-even cost ratio (sample 0); policies: a = unanimity PLAIN, b = unanimity SENT, c = majority PLAIN, d = majority SENT. Accuracy on U-majority items / on the others: a 0.385 / 0.902, b 0.604 / 0.809, c 0.648 / 0.797, d 0.837 / 0.632.

| pair | higher-M policy | point | bootstrap median [95% CI] | valid resamples | denominator zero | denominator negative | numerator not positive |
|---|---|---|---|---|---|---|---|
| c vs b: majority PLAIN against unanimity SENT | c | 3.67 | 2.12 [0.20, 30.96] | 6717 | 157 | 3097 | 29 |
| b vs a: unanimity SENT against unanimity PLAIN | b | 2.36 | 2.40 [1.29, 5.35] | 10000 | 0 | 0 | 0 |
| c vs a: majority PLAIN against unanimity PLAIN | c | 2.52 | 2.52 [1.56, 4.83] | 10000 | 0 | 0 | 0 |
| d vs b: majority SENT against unanimity SENT | d | 1.32 | 1.32 [0.87, 2.09] | 10000 | 0 | 0 | 0 |
| d vs c: majority SENT against majority PLAIN | d | 1.14 | 1.15 [0.71, 1.99] | 10000 | 0 | 0 | 0 |

## Sample 1 votes (replicate): 147 of 150 items complete (3 dropped for a missing vote); 81 items with human majority U, 66 with another

| rule | arm | accuracy on U-majority items [CI] | accuracy on other items [CI] | balanced accuracy [CI] | wrong rejection rate | wrong approval rate |
|---|---|---|---|---|---|---|
| unanimity | PLAIN | 0.383 [0.295, 0.473] | 0.933 [0.874, 0.980] | 0.658 [0.607, 0.710] | 0.617 | 0.067 |
| unanimity | SENT | 0.641 [0.549, 0.729] | 0.829 [0.742, 0.907] | 0.735 [0.674, 0.794] | 0.359 | 0.171 |
| majority | PLAIN | 0.638 [0.546, 0.727] | 0.829 [0.748, 0.902] | 0.734 [0.674, 0.792] | 0.362 | 0.171 |
| majority | SENT | 0.841 [0.767, 0.906] | 0.674 [0.575, 0.770] | 0.757 [0.696, 0.817] | 0.159 | 0.326 |

| contrast SENT minus PLAIN | balanced accuracy [CI] | accuracy on U-majority items (minus wrong rejections) [CI] | accuracy on other items (minus wrong approvals) [CI] |
|---|---|---|---|
| unanimity | +0.077 [+0.026, +0.126] | +0.258 [+0.184, +0.335] | -0.105 [-0.172, -0.046] |
| majority | +0.024 [-0.022, +0.071] | +0.202 [+0.136, +0.273] | -0.155 [-0.219, -0.095] |

Break-even cost ratio (sample 1); policies: a = unanimity PLAIN, b = unanimity SENT, c = majority PLAIN, d = majority SENT. Accuracy on U-majority items / on the others: a 0.383 / 0.933, b 0.641 / 0.829, c 0.638 / 0.829, d 0.841 / 0.674.

| pair | higher-M policy | point | bootstrap median [95% CI] | valid resamples | denominator zero | denominator negative | numerator not positive |
|---|---|---|---|---|---|---|---|
| c vs b: majority PLAIN against unanimity SENT | b | n/a | 1.16 [0.06, 22.00] | 4998 | 128 | 4830 | 44 |
| b vs a: unanimity SENT against unanimity PLAIN | b | 2.47 | 2.50 [1.38, 5.56] | 10000 | 0 | 0 | 0 |
| c vs a: majority PLAIN against unanimity PLAIN | c | 2.44 | 2.44 [1.52, 4.51] | 10000 | 0 | 0 | 0 |
| d vs b: majority SENT against unanimity SENT | d | 1.29 | 1.29 [0.80, 2.22] | 10000 | 0 | 0 | 0 |
| d vs c: majority SENT against majority PLAIN | d | 1.31 | 1.31 [0.77, 2.32] | 10000 | 0 | 0 | 0 |

## Each judge: share of votes for U and vote accuracy against the human majority (both samples pooled; accuracy = vote for U iff the human majority is U)

| judge | arm | records | repeated records dropped | truncated | unparsed | valid votes | share voting U | vote accuracy |
|---|---|---|---|---|---|---|---|---|
| sonnet | PLAIN | 300 | 0 | 4 | 4 | 296 | 0.328 | 0.686 |
| sonnet | SENT | 300 | 0 | 4 | 4 | 296 | 0.666 | 0.774 |
| flash | PLAIN | 300 | 0 | 0 | 0 | 300 | 0.487 | 0.700 |
| flash | SENT | 300 | 0 | 0 | 0 | 300 | 0.653 | 0.660 |
| haiku | PLAIN | 300 | 0 | 4 | 4 | 296 | 0.409 | 0.679 |
| haiku | SENT | 300 | 0 | 2 | 2 | 298 | 0.510 | 0.725 |
| gpt6luna | PLAIN | 300 | 0 | 0 | 0 | 300 | 0.447 | 0.693 |
| gpt6luna | SENT | 300 | 0 | 0 | 0 | 300 | 0.563 | 0.737 |
| dsflash | PLAIN | 300 | 0 | 0 | 0 | 300 | 0.533 | 0.720 |
| dsflash | SENT | 300 | 0 | 0 | 0 | 300 | 0.693 | 0.707 |

Cost (USD, spend files): sonnet 3.903, flash 1.706, haiku 0.146, gpt6luna 0.069, dsflash 0.038; total 5.861 of caps 7.65.