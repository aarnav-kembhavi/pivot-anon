# Why Sonnet "notices the rule" in 0.95 of ablation REAL answers but about 0.37 of dose REAL answers

Written 2026-12-11. No definition was changed; the coder prompt (`trace_code.PROMPT`) is byte identical in the main pass and the extensions (git history: only the temperature argument and the retry token cap changed, both logged in DECISIONS 56), the text coded is the full saved answer in both, and the two-stage token rule (300, then 2000) was applied to both.

## Prompts and code versions
- Ablation REAL and dose REAL X80 send the same string for the same item and orientation (checked: 8 of 8 items present in both MP_A runs with the same orientation, `ablation.build` against `dose.build`; the plan asserts it in `self_check`).
- The coded answers differ in which items they belong to: the 0.37 comes from the POOL_A degraded dose run (Sonnet, REAL, all rule cells pooled including X50 to X95 and MAJ; MAJ answers are coded as noticing the rule 0.00 of the time), the 0.95 from the MP_A ablation (50 SWITCH items, t >= 0.16).

## Recode with the identical current coder (40 random answers per group, seed 20261220, cost USD 0.03)
| group | n | notices the rule | (a) | (b) | (c) noticed | (c) not | votes T |
|---|---|---|---|---|---|---|---|
| POOL_A degraded dose, REAL X80 | 40 | 0.50 | 0.03 | 0.00 | 0.47 | 0.50 | 0.00 |
| MP_A dose, REAL X80 (not coded before) | 40 | 0.80 | 0.12 | 0.00 | 0.68 | 0.20 | 0.00 |
| MP_A ablation, REAL | 40 | 0.93 | 0.05 | 0.10 | 0.78 | 0.07 | 0.00 |
Coder stability: on the POOL_A dose group the recode agrees with the earlier code on 38 of 40 answers and gives the same notice share (0.50 vs 0.50).

## Explanation
The coder is not the cause; the answers differ. A keyword check independent of the coder (answer mentions voters, panel, selected, judges, unanimous or rule) gives the same ordering: 0.50 (POOL_A dose X80), 0.77 (MP_A dose X80), 0.95 (ablation REAL). What drives it is the item mix:
- Noticing depends on how uncertain Sonnet is about the pair. In the dose run, bin B2 (t 0.30 to 0.45) answers mention the rule 0.94 (POOL_A) and 0.97 (MP_A) of the time, bin B1 (t 0.10 to 0.17, Sonnet is fairly sure) only 0.27 and 0.57. The ablation SWITCH items all have t >= 0.16 (mean 0.32): 0.90 for t 0.16 to 0.30 and 1.00 for t 0.30 to 0.50.
- The dose sets are half B1 items, the ablation set contains none, so the dose average is lower. The POOL_A set is also dominated by math items (math-prm 14 of 30) where Sonnet works the problem and rarely mentions the panel (0.46 there, 0.00 on hep-python code items).
- On the 16 MP_A items that are in both runs, the rates agree: dose X80 0.94, ablation REAL 1.00 (keyword check; 32 answers each).
- The pooled 0.37 also includes X50 to X95 and MAJ cells; MAJ answers are coded as not noticing in REAL (0.00), which pulls the pooled share down. The coder prompt says "all or some of the panel", so this is probably a real difference (the REAL majority wording is short) but I have not read those answers.

Conclusion: no contradiction. Noticing is high wherever Sonnet is uncertain (t >= 0.30: about 0.95) and low where it is confident, and both runs agree on the same items. Neither base nor run condition made Sonnet vote T under REAL (0.00 in every recoded group).
