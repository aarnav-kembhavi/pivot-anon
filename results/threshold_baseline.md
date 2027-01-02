Supposition panel test, first sample, 147 pairs (81 with majority U, 66 with majority the other), 5 judges, 10 three-judge panels. Threshold c = 0.3 (pooled share voting U: plain 0.446, sentence 0.620, threshold 0.612). 10,000 prompt-group resamples, seed 20261902.

**Unanimity rule.** Plain level: wrong approvals 0.098, wrong rejections 0.615, balanced accuracy 0.643.

| quantity (change vs plain) | sentence arm [95% CI] | threshold baseline [95% CI] | sentence minus threshold [95% CI] |
|---|---|---|---|
| wrong approvals | +0.092 [+0.043, +0.150] | +0.123 [+0.070, +0.184] | -0.030 [-0.077, +0.019] |
| wrong rejections | -0.219 [-0.290, -0.149] | -0.231 [-0.302, -0.162] | +0.012 [-0.052, +0.076] |
| balanced accuracy | +0.063 [+0.017, +0.106] | +0.054 [+0.008, +0.099] | +0.009 [-0.031, +0.049] |

**Majority rule.** Plain level: wrong approvals 0.203, wrong rejections 0.352, balanced accuracy 0.723.

| quantity (change vs plain) | sentence arm [95% CI] | threshold baseline [95% CI] | sentence minus threshold [95% CI] |
|---|---|---|---|
| wrong approvals | +0.165 [+0.100, +0.233] | +0.205 [+0.131, +0.282] | -0.039 [-0.095, +0.013] |
| wrong rejections | -0.189 [-0.246, -0.134] | -0.175 [-0.236, -0.120] | -0.014 [-0.053, +0.023] |
| balanced accuracy | +0.012 [-0.032, +0.055] | -0.015 [-0.062, +0.032] | +0.026 [-0.005, +0.059] |

Wrong approvals and wrong rejections are changes in rates, so negative is better; balanced accuracy change = minus half the sum of the two changes.
