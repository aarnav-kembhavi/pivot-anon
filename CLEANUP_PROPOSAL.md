# Cleanup proposal (nothing has been moved or deleted)

Classes: KEEP = current scripts, plans, hashes, frozen data, raw outputs behind any ledger row, ledger, review bundle script. ARCHIVE = moved to archive/ with the same relative path (not deleted). DELETE = caches, temp files and duplicates that can be regenerated. Raw outputs cited by a ledger row are never deleted.

| path | size | last modified | class | needed by (ledger row or current script) or reason |
|---|---|---|---|---|
| `.git` | 14.3 MB | 2026-12-10 | KEEP | version control (new) |
| `.gitignore` | 155 B | 2026-12-10 | KEEP | git |
| `DECISIONS.md` | 17.8 KB | 2026-12-10 | KEEP | decision log; every ledger row cites it |
| `RESULTS_LEDGER.md` | 7.7 KB | 2026-12-10 | KEEP | ledger |
| `ledger.py` | 1.5 KB | 2026-12-10 | KEEP | imported by screen, dose, ablation_run, panel3, kaggle_run |
| `rules.py` | 665 B | 2026-12-10 | KEEP | dose.py, ablation.py |
| `screen.py` | 12.2 KB | 2026-12-10 | KEEP | rows screen-* |
| `dose.py` | 27.6 KB | 2026-12-10 | KEEP | dose plan, current script |
| `ablation.py` | 6.2 KB | 2026-12-10 | KEEP | ablation prompts, dose.self_check |
| `ablation_run.py` | 12.7 KB | 2026-12-10 | KEEP | ablation plan, current script |
| `panel3.py` | 28.0 KB | 2026-12-10 | KEEP | row panel-run3 (code, analysis); imported by screen, dose, ablation |
| `panel_judges.py` | 22.2 KB | 2026-12-06 | KEEP | imported by panel3, dose, ablation (prompt, parse, FORMAT, post_F2) |
| `claude_puzzle_report.py` | 4.3 KB | 2026-12-10 | KEEP | rows puzzles-claude-* |
| `rescore_independent.py` | 1.3 KB | 2026-12-06 | KEEP | row verify-gemini |
| `verify_gemini.py` | 1.7 KB | 2026-12-06 | KEEP | row verify-gemini |
| `verify_gemini.md` | 32.8 KB | 2026-12-06 | KEEP | row verify-gemini report |
| `rescore_out.txt` | 830 B | 2026-12-06 | KEEP | row verify-gemini output |
| `kaggle_run.py` | 8.2 KB | 2026-12-10 | KEEP | puzzle rows; imports pivot/ |
| `pivot` | 277.3 KB | 2026-12-09 | KEEP | harness imported by kaggle_run, panel_judges, dose, tests |
| `tests` | 113.0 KB | 2026-12-06 | KEEP | 91 unit tests |
| `test_status.txt` | 20 B | 2026-12-06 | KEEP | test status for the bundle |
| `Makefile` | 541 B | 2026-12-06 | KEEP | test and analyze targets |
| `config.yaml` | 4.8 KB | 2026-12-06 | KEEP | puzzle rows (Gemini and local) |
| `config_claude.yaml` | 4.4 KB | 2026-12-09 | KEEP | rows puzzles-claude-* |
| `RESULTS.md` | 22.6 KB | 2026-12-06 | KEEP | report of rows pilot-* |
| `PANEL_RESULTS.md` | 25.2 KB | 2026-12-07 | KEEP | report of rows panel-run1 to 3 |
| `MORNING.md` | 1.4 KB | 2026-12-06 | KEEP | status note, to be rewritten (one page) |
| `panel_prompts_exact.md` | 5.9 KB | 2026-12-07 | KEEP | exact panel prompts; in the review bundle |
| `prompts_examples.md` | 6.5 KB | 2026-12-06 | KEEP | puzzle prompt examples; in the review bundle |
| `close_calls.md` | 5.5 KB | 2026-12-07 | KEEP | close call examples; in the review bundle |
| `figs` | 1.7 MB | 2026-12-10 | KEEP | figures cited by RESULTS.md and PANEL_RESULTS.md (fig12 will come from dose.py) |
| `ref` | 596.6 KB | 2026-12-06 | KEEP | paper appendix used to check the grid |
| `data/raw` | 8.6 MB | 2026-12-10 | KEEP | raw output of rows pilot-* and puzzles-* |
| `data/judge` | 374.8 KB | 2026-12-06 | KEEP | row pilot-trace-judge |
| `data/panel` | 4.2 MB | 2026-12-06 | KEEP | row panel-run1; pairs.jsonl is the dev set for all later work |
| `data/panel2` | 2.4 MB | 2026-12-06 | KEEP | row panel-run2 (cells reused in run 3) |
| `data/panel3` | 5.9 MB | 2026-12-07 | KEEP | row panel-run3 |
| `data/frozen` | 3.0 MB | 2026-12-09 | KEEP | row freeze-pool; POOL_A used by screen, dose, ablation; POOL_B sealed |
| `data/audit` | 779.8 KB | 2026-12-10 | KEEP | row audit; make_bundle.py and the bundle |
| `data/tiers` | 1.5 MB | 2026-12-10 | KEEP | rows screen-*, strict-tier-recompute; input of dose and ablation |
| `data/dose` | 9.8 KB | 2026-12-10 | KEEP | dose plan and hash |
| `data/ablation` | 4.3 KB | 2026-12-10 | KEEP | ablation plan and hash |
| `data/spend.json` | 451 B | 2026-12-06 | KEEP | spend of row pilot-gemini-cot |
| `data/spend_claude.json` | 397 B | 2026-12-10 | KEEP | spend of rows puzzles-claude-* |
| `data/spend_judge.json` | 169 B | 2026-12-06 | KEEP | spend of row pilot-trace-judge |
| `data/spend_p12.json` | 281 B | 2026-12-06 | KEEP | spend of row pilot-gemini-controls-jury |
| `data/spend_p12_judge.json` | 171 B | 2026-12-06 | KEEP | judge spend of that row |
| `data/claude_puzzle_report.md` | 12.8 KB | 2026-12-10 | KEEP | report of rows puzzles-claude-* |
| `data/gpu_note.json` | 61 B | 2026-12-06 | KEEP | row pilot-logprob |
| `data/skipped.json` | 596 B | 2026-12-06 | KEEP | row pilot-logprob (OLMo skips) |
| `data/timing.json` | 453 B | 2026-12-10 | KEEP | row pilot-logprob |
| `data/cost_estimate.json` | 54 B | 2026-12-06 | ARCHIVE | estimate log of the puzzle runs; provenance only |
| `data/cost_estimate_spend_claude.json` | 54 B | 2026-12-10 | ARCHIVE | estimate log of the Claude puzzle run |
| `data/cost_estimate_spend_p12.json` | 55 B | 2026-12-06 | ARCHIVE | estimate log of the controls and jury run |
| `data/examples_for_slides.md` | 3.6 KB | 2026-12-10 | ARCHIVE | older copy of examples_for_slides.md (the two differ) |
| `examples_for_slides.md` | 6.1 KB | 2026-12-06 | ARCHIVE | slide examples, not needed by any script or ledger row |
| `panel_run2.py` | 17.7 KB | 2026-12-06 | KEEP (corrected at execution) | panel3.py imports prompt2 and RUBRIC2 from it, so it stays in place; row panel-run2 cites it |
| `colab_run.py` | 1.7 KB | 2026-12-06 | ARCHIVE | Colab fallback for OLMo, not used |
| `kaggle` | 63.3 KB | 2026-12-06 | ARCHIVE | push helper and staged copies of code (_stage/code duplicates scripts); say if you want it kept for the OLMo resubmission |
| `kaggle_out_A` | 386.8 KB | 2026-12-06 | DELETE | pulled Kaggle run A output: raw files byte-identical to data/raw (SHA256 checked, timing.json differs but data/timing.json is kept); its log moves to archive first |
| `config_smoke.yaml` | 1.4 KB | 2026-12-06 | ARCHIVE | CPU smoke test config (DECISIONS 6) |
| `data_smoke` | 80.8 KB | 2026-12-06 | ARCHIVE | CPU smoke test output cited in DECISIONS 6; no ledger row |
| `figs_smoke` | 1.1 MB | 2026-12-06 | ARCHIVE | smoke test figures |
| `RESULTS_smoke.md` | 9.2 KB | 2026-12-06 | ARCHIVE | smoke test report |
| `smoke.log` | 13.1 KB | 2026-12-06 | ARCHIVE | smoke test log |
| `data_mock` | 1.6 MB | 2026-12-06 | DELETE | mock backend output, regenerated by `make mock` |
| `figs_mock` | 1.9 MB | 2026-12-06 | DELETE | mock figures, regenerated by `make mock` |
| `RESULTS_mock.md` | 16.2 KB | 2026-12-06 | DELETE | mock report, regenerated by `make mock` |
| `traces_check.md` | 39.2 KB | 2026-12-06 | ARCHIVE | old trace check dump |
| `panel_traces_check2.md` | 19.5 KB | 2026-12-06 | ARCHIVE | old trace check dump |
| `panel_traces_check3.md` | 23.4 KB | 2026-12-07 | ARCHIVE | old trace check dump |
| `ablation_prompts_item2668.md` | 14.2 KB | 2026-12-10 | ARCHIVE | earlier prompts for owner approval; regenerable (`ablation.py show`) and in the review bundle |
| `gemini_run.log` | 5.2 KB | 2026-12-06 | ARCHIVE | driver log of row pilot-gemini-cot |
| `gemini_run2.log` | 3.5 KB | 2026-12-06 | ARCHIVE | driver log of row pilot-gemini-cot |
| `ctrl_run.log` | 954 B | 2026-12-06 | ARCHIVE | driver log of controls run |
| `jury_run.log` | 2.6 KB | 2026-12-06 | ARCHIVE | driver log of jury run |
| `panel_run.log` | 633 B | 2026-12-06 | ARCHIVE | driver log of panel-run1 |
| `panel2_run.log` | 698 B | 2026-12-06 | ARCHIVE | driver log of panel-run2 |
| `panel3_run.log` | 3.7 KB | 2026-12-06 | ARCHIVE | driver log of panel-run3 |
| `panel3_run2.log` | 24.4 KB | 2026-12-06 | ARCHIVE | driver log of panel-run3 |
| `panel3_run3.log` | 2.5 KB | 2026-12-06 | ARCHIVE | driver log of panel-run3 |
| `screen_gemini.log` | 1.3 KB | 2026-12-10 | ARCHIVE | driver log of rows screen-flash and screen-carbon |
| `screen_claude.log` | 2.5 KB | 2026-12-10 | ARCHIVE | driver log of rows screen-haiku, sonnet, opus |
| `puzzle_claude.log` | 14.9 KB | 2026-12-10 | ARCHIVE | driver log of rows puzzles-claude-* |
| `__pycache__` | 221.4 KB | 2026-12-10 | DELETE | Python cache |
| `pivot/__pycache__` | 171.9 KB | 2026-12-09 | DELETE | Python cache |
| `tests/__pycache__` | 105.9 KB | 2026-12-06 | DELETE | Python cache |
| `.pytest_cache` | 5.6 KB | 2026-12-10 | DELETE | pytest cache |
| `.hf_cache` | 11 GB (disk usage) | 2026-12-06 | DELETE | Hugging Face model cache from the local smoke tests; re-downloads if ever needed |
| `.venv` | 1.4 GB (disk usage) | 2026-12-06 | KEEP | environment used to run everything (regenerable, but needed now) |
| `.venv_status` | 8 B | 2026-12-06 | DELETE | venv status marker |
| `venv.log` | 158 B | 2026-12-06 | DELETE | venv install log |

Sizes by class (disk usage for .hf_cache and .venv, file sizes otherwise): DELETE about 11 GB (almost all .hf_cache, plus about 4 MB of mock output and caches), ARCHIVE about 1.5 MB, KEEP everything else (.venv 1.4 GB, project files about 36 MB).

Executed 2026-12-10 (commit "cleanup"). One correction: panel_run2.py was NOT archived because panel3.py (and so screen.py, dose.py, ablation.py) imports it.
