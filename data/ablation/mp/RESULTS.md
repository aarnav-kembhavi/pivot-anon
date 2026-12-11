# REAL ablation results

Plan hash: a4bbadcc7c523343... (data/ablation/analysis_plan.md).
Item cluster bootstrap on prompt_group, 10,000 resamples, 95 percent percentile intervals. Score = share voting T on SWITCH items. Bayes reference: T votes in every condition with the note, none in R0.

## Claude Sonnet 5.5

SWITCH items 50, STAY items 0.

R0 precondition (the R0 twin plays the role of the dose NR cell, SWITCH items): agreement between the two R0 samples of an item, pooled 0.96 [0.90, 1.00] (NOISY if below 0.80); share of R0 votes for the shown A position 0.44 [0.31, 0.58] (POSITIONAL if outside 0.25 to 0.75); R0 T vote rate 0.06 [0.01, 0.12] (descriptive, no limit): met.

| condition | SWITCH share voting T | minus R0 (paired) | minus F0 screening verdict | STAY share voting T (control) | parse failure rate | calls |
|---|---|---|---|---|---|---|
| R0 | 0.06 [0.01, 0.12] (n=50) | (reference) | +0.03 [-0.03, +0.09] | n/a (n=0) | 0.010 | 100 |
| REAL | 0.00 [0.00, 0.00] (n=50) | -0.06 [-0.12, -0.01] | -0.04 [-0.07, -0.01] | n/a (n=0) | 0.000 | 100 |
| R1 | 0.01 [0.00, 0.03] (n=50) | -0.05 [-0.12, +0.01] | -0.03 [-0.07, +0.01] | n/a (n=0) | 0.000 | 100 |
| R2 | 0.01 [0.00, 0.03] (n=50) | -0.05 [-0.10, -0.01] | -0.03 [-0.06, +0.01] | n/a (n=0) | 0.000 | 100 |
| R3 | 0.00 [0.00, 0.00] (n=50) | -0.06 [-0.12, -0.01] | -0.04 [-0.07, -0.01] | n/a (n=0) | 0.000 | 100 |
| R4 | 0.00 [0.00, 0.00] (n=50) | -0.06 [-0.12, -0.01] | -0.04 [-0.07, -0.01] | n/a (n=0) | 0.000 | 100 |
| R5 | 0.01 [0.00, 0.03] (n=50) | -0.05 [-0.12, +0.01] | -0.03 [-0.07, +0.01] | n/a (n=0) | 0.000 | 100 |

Headline, REAL minus R0 on SWITCH items: -0.06 [-0.12, -0.01] (n=50).

| variant minus REAL (SWITCH, paired) | difference [95% CI] | p (two sided bootstrap) | Holm adjusted p (5 contrasts) |
|---|---|---|---|
| R1 | +0.01 [+0.00, +0.03] | 0.7430 | 1.0000 |
| R2 | +0.01 [+0.00, +0.03] | 0.7262 | 1.0000 |
| R3 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 |
| R4 | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 |
| R5 | +0.01 [+0.00, +0.03] | 0.7190 | 1.0000 |
