# Reconciling the pivotal posteriors (no API)

Posterior = P(the response under unanimity is the human majority | focal credence in band 1/17 < q <= 0.5, both co-judges vote for it). Counts pool each focal model over its 6 co-judge pairs (items repeat across pairs); distinct items in brackets.

| definition | sonnet | flash | haiku | gpt6luna | dsflash |
|---|---|---|---|---|---|
| A: theory definition (T = focal's disfavoured response, O = screening verdicts, all 150 items, both orientations) | 0.38 (74; 31 items) | 0.59 (79; 33 items) | 0.67 (76; 33 items) | 0.66 (157; 42 items) | 0.52 (127; 39 items) |
| C: fixed random U, band on U, O = screening verdicts | 0.55 (44; 16 items) | 0.55 (40; 17 items) | 0.69 (48; 21 items) | 0.76 (85; 22 items) | 0.71 (49; 16 items) |
| B: fix test definition (fixed random U, band on U, O = REAL arm S sample 0 votes for U) | 0.43 (30; 13 items) | 0.50 (34; 10 items) | 0.77 (30; 14 items) | 0.89 (54; 20 items) | 0.87 (23; 9 items) |

By co-judge pair family (all focals pooled):

| definition | co-judge pair | counts | posterior |
|---|---|---|---|
| A theory definition | both Claude co-judges | 53 | 0.68 |
| A theory definition | other co-judge pair | 460 | 0.57 |
| B fix test definition | both Claude co-judges | 15 | 0.80 |
| B fix test definition | other co-judge pair | 156 | 0.70 |

Co-judge votes for U, screening verdict (plain prompt, no rule) versus REAL arm S sample 0 vote (rule note, MTB system prompt):

| model | share voting U, screening | share voting U, REAL S | agreement item by item |
|---|---|---|---|
| sonnet | 0.50 | 0.32 | 0.81 |
| flash | 0.51 | 0.47 | 0.85 |
| haiku | 0.47 | 0.41 | 0.89 |
| gpt6luna | 0.51 | 0.45 | 0.81 |
| dsflash | 0.55 | 0.49 | 0.83 |