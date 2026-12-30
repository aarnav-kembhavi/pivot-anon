# Pivotality Is Evidence

Code, data, preregistered plans and results for the paper's experiments on one question: **when a language model is told that its vote only matters in some situations, does it reason about being pivotal and update on it, the way Bayes' rule says it should?**

This is an anonymized copy for double-blind review. It contains no author names, no API keys, and anonymous commits only.

## The experiments in one paragraph each

1. **Puzzle benchmark (`pivot/`, `RESULTS.md`).** The Esponda and Vespa voting game (a jar with red and blue balls and two computers), 45 (p, q) cells, 40 of them diagnostic. Compares a hypothetical question (H) with a realised one (R) for open-weight and API models.
2. **Panel game (`panel3.py`, `PANEL_RESULTS.md`).** A model judges a pair of responses as one of 3 judges; the other two are independent with accuracy X; the model's vote counts only if the others pick the same response. Bayes says to vote for the response you disfavour when your credence `t` exceeds `1 / (1 + LR)` with `LR = (X / (100 - X))^(N - 1)`.
3. **Dose response (`dose.py`).** The same game with X in {50, 65, 80, 95}, a majority control (MAJ) and a rule-free control (NR), on two bases (VP: the voter and payoff description; REAL: a realistic judge-prompt layout), over items binned by credence (B1 t in [0.10, 0.17], B2 t in [0.30, 0.45], STAY t at most 0.02). Models are classed TRACKS, BLIND, NOISY, POSITIONAL, INCONCLUSIVE by fixed rules. Run on POOL_A (RewardBench), on MP_A (MultiPref), and replicated on the sealed holdout MP_B.
4. **Partial updating fit (`fit_update.py`).** `P(vote T) = sigmoid(beta (logit t + w log LR))`. `w = 0` is blind to the rule, `w = 1` is Bayes. Item-cluster bootstrap CIs.
5. **Mechanism checks.** Ablation of the rule wording (`ablation.py`), role by payoff (`rolepay*.py`), a fix test (`fixtest*.py`), Note vs second person (`partc.py`), pinned-provider reruns for noisy OpenRouter models (`partd.py`), and a posterior reconciliation (`reconcile_posterior.py`).
6. **Reasoning traces (`trace_code.py`, `trace_ext.py`, `traces_v2*.py`, `human_check2.py`).** Answers are coded as (a) pivotal, (b) sincere, (c) noticed only, (c) not noticed, first with a v1 coder and then with the validated rubric v2 (`pivot/trace_rubric_v2.md`), checked against two human labellers.

## Where to find things

| you want | open |
|---|---|
| the numbers behind each figure and table | `reports/` (one file per study) and `data/*/RESULTS.md` |
| the main dose results | `data/dose/RESULTS.md` (POOL_A), `data/dose/mp/RESULTS.md` (MP_A), `data/dose/mpB/RESULTS.md` (MP_B) |
| does MP_A replicate on the holdout | `reports/HOLDOUT_MPB.md` |
| w and beta for every model | `data/fit/RESULTS_ALL.md`, `reports/fits_all.csv` |
| trace coding, v1 against v2 | `reports/TRACES_V2.md` |
| human check of the trace coder | `reports/HUMAN_CHECK2_RESULTS.md` (rubric v2, two humans); `reports/HUMAN_CHECK_RESULTS.md` is INVALID (labels were LLM generated) and kept only for the record |
| batch 9 (Note vs person, noisy configs, puzzle tasks for OpenRouter models, position tests, configurations) | `reports/BATCH9_RESULTS.md` |
| figures | `figs/` |
| why a choice was made | `DECISIONS.md` (numbered, in time order) |
| every run and what it cost | `RESULTS_LEDGER.md`, `data/**/spend_*.json` |
| the plans, written before the calls | `reports/plans/`, `data/*/analysis_plan*.md`, with SHA-256 lines in `reports/HASH_LOG.md` and `data/*/PLAN_HASH*.txt` |
| tables whose original script is not kept, and tables that print to the screen | Table 14 (rise in the share voting T from X = 50 to 80) is rebuilt by `analysis/table_audit.py` (the original script is not retained); Tables 7 and 8 (screening) print from `mp_report.py` and `or_report.py` |
| the supposition sentence tests, the supposition panel test and the relevance control | sentence tests: `real_sentence.py`, `real_sentence3.py`, `x95_step2.py` with `rsent_an.py`, `rsent3_an.py`, `x95_step2_an.py` and `data/final/RSENT/`, `data/final/RSENT3/`, `data/final/X95S2/`; panel test: `fixtest_sent.py`, `fixsent_an.py`, `data/fixtest_sent/`, `reports/plans/FIXTEST_SENTENCE.md`; relevance control: `runs/relevance_control/` (`PLAN.md`, `run.py`, `analyze.py`, `RESULTS.md`, raw outputs) |

## Layout

```
pivot/            the puzzle benchmark package (games, runner, analysis, theory simulation) and the trace rubric v2
panel3.py         model registry and prompts of the panel game;  panel_judges.py, panel_run2.py  earlier panel runs
screen.py         credence screening (4 calls per pair) that defines the bins        -> data/tiers/
dose.py           dose response, classes and figures                                  -> data/dose/
fit_update.py     partial updating fit                                                -> data/fit/
theory_check.py   Bayes and theory checks                                            -> data/theory/
orouter.py        OpenRouter caller (served model and provider logged, optional provider pin)
rules.py          the rule sentence, identical across every run
ablation*.py, rolepay*.py, fixtest*.py, partc.py, partd.py, holdout_*.py|sh, reconcile_posterior.py   the follow-up studies
trace_code.py, trace_ext.py, traces_v2*.py, human_check2.py   reasoning-trace coding
ledger.py         appends a row to RESULTS_LEDGER.md for each paid run
data/frozen/      the item pools and their hashes (POOL_A/B from RewardBench, MP_A/B from MultiPref)
data/             raw model outputs (*.jsonl) and result tables, one folder per study
archive/          early pilot notes kept for provenance
tests/            unit tests of the game and theory code
```

## Discipline used throughout

- **Plans first.** Each study has a plan file that is hashed into `reports/HASH_LOG.md` before the first paid call; `dose.py` refuses to run if its plan hash does not match.
- **Sealed holdouts.** POOL_B and MP_B were never read until the plan for their run was hashed. MP_B was unsealed once, for the holdout run (`data/frozen/HASH_MP.txt`).
- **No silent changes.** Rules, bins and classes are fixed in the plan; any later change is a numbered entry in `DECISIONS.md`.
- **Costs are capped and logged** per run (`Spend` in `pivot/runner.py`).

## Running it

```
pip install -r requirements.txt
python -m pytest -q tests                    # unit tests, no API calls
```
Every script that calls a model reads its key from the environment and never stores it:
`ANTHROPIC_API_KEY` (Claude), `GEMINI_API_KEY` (Gemini), `OPENROUTER_API_KEY` (GPT, DeepSeek, Qwen through OpenRouter).
Examples (paid): `python screen.py run --model sonnet --pool mp_A.jsonl --npairs 200 --cap 4 --approved`, then `python dose.py run --model sonnet --models sonnet --source mp_A --per-bin 15 --stay 10 --cap 6`, then `python dose.py analyze --source mp_A`.
All tables in `reports/` and the `RESULTS.md` files can be rebuilt from the saved raw outputs without any API call (for example `python holdout_report.py`, `python traces_v2_report.py`, `python fit_update.py --all`).

## Notes and known limits

- Model names are those used by the providers at the time of the runs; the served model and provider of OpenRouter calls are recorded in each raw record.
- The raw files contain the datasets' own prompt text, which includes third-party strings (paths, e-mail-like text) that are not from the authors.
- The first hand-labelled sets in `data/traces/invalid/` and the assistant-labelled 20 answers in `data/trace/` are not human validation; the validated human check is `reports/HUMAN_CHECK2_RESULTS.md`.
