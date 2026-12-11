# MP_B sealed holdout (plan written and hashed before MP_B is opened or any call is made)

Owner instruction (chat, 2026-12-11): unseal MP_B and run the full dose design on it for Claude Sonnet 5.5, Gemini 3.8 Flash and GPT-6.2 Sol, with the same settings, credence screening, bin rules and sample sizes as MP_A. Sol last and only if cumulative spend of this holdout is under USD 25. Hard cap USD 40 for the whole holdout. Keys come from the environment; the shell has none, so, as authorised by the owner in chat, they are supplied inline per command and never written to a file, log or commit.

## Unsealing
data/frozen/mp_B.jsonl (sha256 884514c2..., data/frozen/HASH_MP.txt) is read for the first time by this run. The hash of the file is rechecked before the first call and a line "UNSEALED" is appended to HASH_MP.txt. Code change (mechanics only, no analysis change): screen.py and dose.py accept `mp_B`, with tiers in data/tiers/mpB and dose output in data/dose/mpB. Nothing else in the dose plan (data/dose/analysis_plan.md, hash unchanged and still enforced) is touched.

## Design (identical to MP_A, data/dose/analysis_plan.md v7 to v9)
- Screening: credence v2 (mean of 4 plain F0 calls, t = min(c, 1-c)) on the first 200 pairs of the seeded order of MP_B (same seed 20261210 shuffle rule as screen.py uses for MP_A), same prompts, same settings per model (Sonnet between_tools thinking and API default temperature, Flash default dynamic thinking temperature 1.0, GPT-6.2 Sol reasoning mandatory via OpenRouter). Items with fewer than 3 valid credence calls are excluded.
- Bins: B1 t in [0.10, 0.17], B2 t in [0.30, 0.45], STAY t at most 0.02. Per model 15 items per bin and up to 10 STAY, selected exactly as dose.py does on MP_A (the same code path).
- Cells X50, X65, X80, X95, MAJ, NR; bases VP and REAL; 2 samples per cell; same rule sentence, same classes and class rules, same partial updating fit (fit_update code, w, beta, 95% cluster bootstrap on prompt_group, seed and 10,000 resamples as before). Same NR precondition (agreement 0.80, A share 0.25 to 0.75).
- Item overlap: MP_A and MP_B are disjoint by prompt_group (verified in make_mp). The items differ, so only distributions are comparable, not item by item.

## Spend
Estimated before any call from the MP_A cost of each model (screening plus dose): Sonnet about USD 8.4 (3.95 + 4.40), Flash about 3.7 (1.36 + 2.34), Sol about 3.3 (1.15 + 2.13); total about 15.4. Per step caps (hard, enforced by Spend): screening Sonnet 4.5, Flash 2, Sol 2; dose Sonnet 6, Flash 3.5, Sol 3.5. Sonnet and Flash first, then Sol only if cumulative holdout spend (sum of the spend files in data/tiers/mpB and data/dose/mpB) is under USD 25. Abort and report if the running total passes 40. Spend is printed after each step.

## What counts as a replication (set now, applied mechanically, no change after results)
For each model and base compare MP_B with the MP_A value of the same quantity.
1. Class: replicates if the MP_B class label equals the MP_A label (the qualifier "strong" is ignored for the verdict and reported). If MP_B screening yields fewer than 15 pooled items or fewer than 8 in a bin the cell is NOT EVALUABLE and nothing is claimed.
2. Placebo contrast (X95 minus X50 paired, as printed in the dose tables): replicates if the sign agrees and the MP_B 95% CI excludes 0 exactly when the MP_A CI does.
3. B1 minus B2 interaction: replicates if the sign agrees and each point estimate lies inside the other set's 95% CI; reported separately from the headline verdict.
4. w (partial updating fit): replicates if the MP_B and MP_A 95% intervals overlap, the verdicts "w=0 rejected or not" agree and "w=1 rejected" agrees.
A finding "replicates" if checks 1, 2 and 4 all hold; "partly" if class holds and one of 2 or 4 fails; "does not replicate" otherwise. Every verdict is printed with the numbers next to it.

## Report
reports/HOLDOUT_MPB.md: per model and base: class, placebo contrast, B1 minus B2 interaction with 95% CI, w and beta with CI, vote counts, each next to the MP_A value, and a plain statement per finding. RESULTS_ALL.md updated, ledger rows, DECISIONS item, commit, key scan.
