# Partial updating fit, addendum v2 (written and hashed before the fits below are run; no API calls; main plan hash 95749fcc...)

Everything in data/fit/analysis_plan.md applies unchanged (model, estimation, 2000 cluster bootstrap resamples on prompt_group, seed 20261221, LR tests, reading rule). The only change is the set of datasets: all models with dose data at the time of this addendum, per base (VP, REAL) and item source:
- POOL_A: Haiku (full view), Sonnet, Opus (degraded view) (as before);
- MP_A: Sonnet, Flash (as before), and the OpenRouter configurations GPT-6.2 Sol, GPT-6 Luna, DeepSeek V4 Flash, DeepSeek V4 Pro, Qwen3.8 27B (reasoning off) and Qwen3.8 27B (reasoning on), dose runs under dose plan v8.
Outputs: data/fit/RESULTS_ALL.md, data/fit/fit_all.json and figs/fig15_fit_all.png (the first results file and figure are kept). The earlier ten fits are recomputed in the same way, so the first table is reproduced inside the new one.
