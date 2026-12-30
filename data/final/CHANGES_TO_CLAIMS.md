# Changes to existing claims (Part A; old against new)

| claim | old | new | why |
|---|---|---|---|
| Fix test table, unanimity instructed, group M | 0.457 | 0.463 [0.370, 0.554] | cell was averaged over 82 items, the others over 81 or 66; complete case uses 147 common items |
| Fix test, group sizes | M 83, N 67 | M 81, N 66 | complete case |
| Fix test balanced and unbalanced gain from the cells | +0.037, +0.044 (implied by the table) | +0.040 and +0.047 (paired, unchanged) | the table cell, not the gain, was off |
| Group M gain in the log | +0.109 (cells gave +0.103) | +0.109, cells now give +0.109 | same cause |
| Proposition 1 prediction, balanced | +0.036 [-0.002, +0.071] | +0.034 [-0.003, +0.071] | complete case |
| Proposition 1 prediction, unbalanced | +0.047 [+0.007, +0.088] | +0.045 [+0.004, +0.088] | complete case |
| Weight w on the voter framing (X50 to X95 fit) | Sonnet MP_A 0.14, Flash 0.25, Sol 0.63, Qwen on 0.35, MP_B Flash 0.19, Sol 0.72, Sonnet 0.21 | without X95: 0.48, 0.51, 1.05, 0.50, 0.52, 1.05, 0.44 | X95 pulls w down; exploratory |
| Weight w on the judge framing | about 0 | about 0 (unchanged) | |
| Coded answers | 2,728 (as quoted) | 2,729 coded; 2,728 is the Haiku-v2 agreement n (1 unparsed) | |
| Single cue ablation, pivotal column (REAL 0.05, R1 0.18, R2 0.09, R3 0.13, R4 0.15, R5 0.11) | first rubric (Haiku) | validated v2 gives 0.00 in every condition | recoded |
| Qwen without reasoning run "pinned provider" | pinned (assumed) | unpinned in the dose run (17 providers); only the screening config is pinned (Wafer) | raw served-model field |
| Flash judge template 0.17, 0.13, 0.13, 0.13 and Sol 0.23, 0.22, 0.22, 0.17 | as quoted | confirmed (MP_A REAL, B1 + B2 pooled, X50 to X95) | |
| Panels counted | 720 | 720 rows = 10 focals x 36 pairs x 2 orientations; only 120 distinct triples | clarification, intervals now cluster by item |
