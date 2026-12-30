# Changes to the hashed plans for the "fill every missing number" run (written 2026-12-22 before the full runs; smoke calls of B8 were made before this file was hashed)

Keys from the environment, never written. Per run: smoke test 5 calls per model first; after 100 calls the spend is projected and the run stops if the projection passes the cap; no extra samples; truncated and unparsed counted per cell.

- B1 Flash: unchanged plan (FINAL_B1); only the missing 294 calls; cap USD 2.
- X95 step 2: plan X95_STEP2_conditioning.md unchanged (sentence placed directly before the payoff sentence, text "Suppose both other voters have chosen Response {T}."); cap split 2.25 per judge (total 4.50).
- B4: FINAL_B4.md unchanged (voter framing VP, sentence inserted before the payoff sentence, B2 items of dose.select_items(m,30,0), Sol provider pinned to OpenAI); caps Sonnet 1.7, Flash 0.7, Sol 0.6 (total 3.0).
- B8: FINAL_B8.md with one change by the owner: output limit 12,000 tokens (was 3000), reasoning off, provider pinned Wafer, VP, cells X50, X65, X80, X95, the 31 items of items_qwenon.json, 2 samples, seed 20261408. Cap 2.
- B5: FINAL_B5.md unchanged except that both framings (VP, REAL) are reported; cap 5.
- B6: FINAL_B6r.md unchanged (408 Sonnet VP answers); cap 3.
- B3: FINAL_B3.md reduced by the owner: Opus voting game only (H and R cells), half the planned samples, no jury, no controls beyond those in the H/R cells; cap 8.
- B2: FINAL_B2.md with Opus at 15 B1 and 15 B2 items and Haiku as planned (20 per bin, all if fewer), both bases, cells NR, X50, X65, X80, X95, MAJ, 2 samples; cap 20. Trace coding of new answers is not part of this run.

## Addendum (written before the B3 call): B3 half samples
Planned H and R samples: 40 diagnostic cells x 3 samples per condition = 240 calls. Half = 120 calls, built as: per condition (H, R), a random 20 of the 40 cells (seed 20261403) get 2 samples and the other 20 get 1 sample; config_b3.yaml (task list fixed before the run). Opus 5.5 with the settings of config_claude.yaml (adaptive thinking summarized, effort medium, 8000 tokens). EV, H_hint, Hd, Rd, controls and the jury are not run. Smoke test: config_b3_smoke.yaml, 6 calls in a separate output folder (data/final/B3_smoke).
