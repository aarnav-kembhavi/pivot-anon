# Plan: sealed holdout MP_B for six more judges, and the missing jury cells (written 2026-12-23 before any call; no call made under this plan yet)

Owner instruction of 2026-12-23. Nothing in this plan changes data/dose/analysis_plan.md or reports/plans/HOLDOUT_MPB.md, whose design is reused unchanged.

## A. MP_B holdout, both framings (VP and REAL) for six judges
Judges and settings (same settings as their MP_A runs):
- Claude Opus 5.5 (adaptive thinking summarized, effort medium, 8000 tokens), Claude Haiku 5.5 (thinking off, 2000 tokens): Anthropic API.
- Qwen3.8 27B reasoning OFF, 12,000 token limit, OpenRouter pinned to Wafer (config qwen_pin12 of b8_run.py).
- DeepSeek V4 Pro reasoning off, pinned to Relace (config dspro_pin). DeepSeek V4 Flash reasoning off, pinned to DeepInfra (the provider that served most of its MP_A calls: 443 of 960; no pinned config existed, a new one dsflash_pin is added). GPT-6 Luna reasoning off, pinned to OpenAI (config gpt6luna_pin).
Design, identical to the Sonnet MP_B holdout run (HOLDOUT_MPB.md): screening credence v2 on the first 200 pairs of the seeded MP_B order (4 plain F0 calls per pair, t = min(c, 1 - c), at least 3 valid calls), bins B1 t in [0.10, 0.17], B2 t in [0.30, 0.45], STAY t at most 0.02, 15 items per bin and up to 10 STAY chosen exactly as dose.py does; cells X50, X65, X80, X95, MAJ, NR, bases VP and REAL, 2 samples per cell, same rule sentence, same classification rules, same NR precondition (agreement 0.80, A share 0.25 to 0.75, the "noise check"), partial updating fit (fit_update code, 2,000 resamples) and replication rules against the MP_A value. If a judge has fewer than 15 pooled items or fewer than 8 in a bin after screening it is reported as NOT EVALUABLE by the plan's rule, but all items it has are still run and every number is printed (the owner's instruction: use all it has and say so).
Reported per judge: rates in all cells (B1+B2 pooled and per bin, with counts), w and beta with 95 percent cluster bootstrap intervals, the same fit with a free intercept (fit_robust.py, model (a)), class, noise check, truncated and unparsed counts per cell.

## B. Jury runs (same prompts, settings, 20 samples per cell as the existing jury tables)
Cells: number of jurors n and own signal (0, 1); 20 samples per cell.
- Opus: J_copies at n = 3 and 6 (4 cells, 80 calls).
- Opus: J_sincere at n = 3 and 6 (80 calls) and J_majority at n = 3 (2 cells, 40 calls).
- Haiku and Sonnet: skipped, all three conditions already exist (data/raw/claude_haiku_jury.jsonl and claude_sonnet_jury.jsonl, 240 calls each, 0 truncated or invalid).
- Qwen3.8 27B off and on: J_majority at n = 3 (40 calls each), same configuration as their existing E1 jury runs (OpenRouter, unpinned, as in PART_E_gap_fill.md), so that the cells match the existing J_copies and J_sincere cells.

## Run rules
Keys in the process environment only. Check before every launch that no other process of this project is running, and a lock file refuses a second launch. One record per call key; analysis keeps the first record per key. 5 smoke calls per judge first; after 100 calls the run projects its cost and stops if it exceeds its cap. Runs one after another, each launched once in the background. Interleaved order within each run, fixed seeds. No extra samples, no dropped items, no changed thresholds; report whatever comes out. Caps are in reports/MPB_SIX_JURY_ESTIMATE.md. Do not push.

## Addendum, 2026-12-23 (owner instruction), hashed before any call under this plan
1. Opus holdout item rule. Opus screens the MP_B pairs in the same hashed seeded order as every other judge (seed 20261210 shuffle rule of screen.py), in blocks of 20 pairs (80 plain calls), and stops after the first block at which there are at least 15 B1 items and 15 B2 items (t in [0.10, 0.17] and [0.30, 0.45]), or after 200 pairs. The items are the first 15 of each bin in that order. No STAY items. The dose run is on those 30 items only, both framings, cells X50, X65, X80, X95, MAJ, NR, 2 samples (720 calls). Caps: Opus screening 7, Opus dose 11 (replacing 11 and 15 in the estimate).
   Conflict check against the Sonnet holdout item rule: dose.select_items takes `[r for r in rows if 0.10 <= t <= 0.17][:15]` and the same for B2 over the screened rows in screening (pair) order, so the first 15 of each bin in the hashed order is the same selection whether screening stops early or runs all 200 pairs. The only differences: (i) no STAY items (select_items called with stay = 0), (ii) the early stop saves screening calls; later pairs are not screened, which cannot change the first 15 of a bin. The item to item A/B swap bits are drawn from the same seeded generator as select_items. No conflict.
2. Run order: Haiku and the cheap OpenRouter judges first (Haiku, DeepSeek V4 Flash, GPT-6 Luna, DeepSeek V4 Pro, Qwen off), then the Qwen jury lines (off and on, majority n = 3), then the Opus jury lines (copies, sincere, majority), then the Opus holdout last. Each run launched once; no two at once.
3. The Job 2 (REAL vs VP sentence) analysis and report are sent before any run of this plan starts.
