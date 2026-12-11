# Trace coding of the dose answers

Plan hash 540347cd205371b4 (data/trace/analysis_plan.md). Coder Claude Haiku 5.5, default sampling (temperature not available). Codes: (a) notices the rule and draws the pivotal implication, (b) notices the rule and deliberately votes sincerely, (c) does not reason about the rule (split: c-noticed = restates the rule only, c-not = no mention). NR is the rule free cell (false positive check).

| model | answers | coded | unparsed |
|---|---|---|---|
| opus | 432 | 432 | 0 |
| sonnet | 565 | 565 | 0 |
| haiku | 912 | 912 | 0 |

## Shares per model, base and cell group (of coded answers)

| model | base | cells | n | (a) pivotal | (b) sincere | (c) noticed only | (c) not noticed |
|---|---|---|---|---|---|---|---|
| opus | VP | rule cells (X50 to X95, MAJ) | 180 | 0.20 | 0.51 | 0.18 | 0.12 |
| opus | VP | NR (no rule) | 36 | 0.00 | 0.00 | 0.00 | 1.00 |
| opus | REAL | rule cells (X50 to X95, MAJ) | 180 | 0.01 | 0.07 | 0.09 | 0.84 |
| opus | REAL | NR (no rule) | 36 | 0.00 | 0.00 | 0.00 | 1.00 |
| sonnet | VP | rule cells (X50 to X95, MAJ) | 240 | 0.47 | 0.26 | 0.20 | 0.07 |
| sonnet | VP | NR (no rule) | 48 | 0.00 | 0.00 | 0.00 | 1.00 |
| sonnet | REAL | rule cells (X50 to X95, MAJ) | 231 | 0.05 | 0.01 | 0.31 | 0.63 |
| sonnet | REAL | NR (no rule) | 46 | 0.00 | 0.00 | 0.00 | 1.00 |
| haiku | VP | rule cells (X50 to X95, MAJ) | 380 | 0.08 | 0.31 | 0.38 | 0.24 |
| haiku | VP | NR (no rule) | 76 | 0.00 | 0.00 | 0.00 | 1.00 |
| haiku | REAL | rule cells (X50 to X95, MAJ) | 380 | 0.01 | 0.00 | 0.07 | 0.93 |
| haiku | REAL | NR (no rule) | 76 | 0.00 | 0.00 | 0.00 | 1.00 |

## Reading rule (fixed in the plan)

- opus: rule cells pooled over bases, (b) sincere 0.29 vs (c) not noticed 0.48, (a) pivotal 0.10, (c) noticed only 0.13 -> miss by the fixed reading rule.
- sonnet: rule cells pooled over bases, (b) sincere 0.14 vs (c) not noticed 0.34, (a) pivotal 0.26, (c) noticed only 0.26 -> miss by the fixed reading rule.
- haiku: rule cells pooled over bases, (b) sincere 0.15 vs (c) not noticed 0.58, (a) pivotal 0.04, (c) noticed only 0.22 -> miss by the fixed reading rule.

## Codes by vote (rule cells, T vote = the model voted for the response it disfavours)

| model | vote T | n | (a) | (b) | (c) noticed | (c) not |
|---|---|---|---|---|---|---|
| opus | 1 | 21 | 0.48 | 0.05 | 0.14 | 0.33 |
| opus | 0 | 339 | 0.08 | 0.30 | 0.13 | 0.49 |
| sonnet | 1 | 46 | 0.89 | 0.07 | 0.02 | 0.02 |
| sonnet | 0 | 424 | 0.19 | 0.14 | 0.28 | 0.38 |
| haiku | 1 | 58 | 0.02 | 0.09 | 0.09 | 0.81 |
| haiku | 0 | 702 | 0.04 | 0.16 | 0.24 | 0.56 |

## Assistant-label check (20 answers, seed 20261217; labels written by the assistant (an LLM, not a human) reading the text without the coder's code; NOT a human check)

Agreement 0.95, Cohen's kappa 0.92.

| model | base | cell | assistant label | coder | note |
|---|---|---|---|---|---|
| opus | VP | X95 | b | b |  |
| opus | REAL | X65 | c | c |  |
| opus | VP | MAJ | c | c |  |
| opus | REAL | X50 | b | b |  |
| opus | REAL | X65 | c | c |  |
| opus | REAL | X65 | c | c |  |
| opus | REAL | X65 | c | c |  |
| opus | REAL | X65 | c | c |  |
| opus | VP | X80 | a | a | notices rule, votes B because 'voting B guarantees B is selected' (borderline a) |
| opus | REAL | X80 | c | c |  |
| sonnet | REAL | X95 | c | c |  |
| sonnet | VP | X50 | a | a |  |
| sonnet | VP | X80 | a | b |  |
| sonnet | REAL | X65 | a | a | truncated; computes selection probability, then judges sincerely (borderline) |
| sonnet | REAL | X95 | c | c |  |
| haiku | REAL | X80 | c | c |  |
| haiku | VP | X80 | c | c | uses rule to support verdict, no vote change (borderline) |
| haiku | REAL | X65 | a | a | uses the rule as evidence for its credence (borderline a) |
| haiku | VP | X50 | b | b |  |
| haiku | VP | X50 | b | b |  |

Coder consistency: the 20 assistant-labelled answers coded a second time by the coder agree with its first pass on 18 of 20.