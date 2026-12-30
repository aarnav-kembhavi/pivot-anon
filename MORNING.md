# MORNING (provisional, updated as runs finish)

**Status at 15:30:** Run B (cot, shrunk) is RUNNING on Kaggle as `pivot-pilot-cot-s` (40 diagnostic cells, 3 samples per cell, Qwen3 thinking last). Only one GPU kernel is allowed at a time, so OLMo 2 logprob (4 stages) is NOT submitted; it goes after run B finishes. Fallback: `colab_run.py` runs OLMo logprob on a free Colab T4 (instructions in its docstring).

**Done:** anchor item labelled; CPU smoke tests (Qwen2.5 0.5B, Qwen3 0.6B on/off, OLMo 2 1B base and instruct; forced vote path works); 80 unit tests pass; Kaggle run A logprob for Qwen3 8B, Llama 3.1 8B, Gemma 2 9B, Qwen2.5 14B (2x T4, about 20 min GPU).

**Preliminary stage gate (logprob, 4 models): NO.** Only one run (Qwen2.5 14B, disguised pair) has a gap of at least 0.2 with CI excluding zero, so the two-model bar is not met.

**H and R separately (diagnostic cells, logprob):** Qwen3 8B H 0.26, R 0.40; Llama 3.1 8B H 0.70, R 0.68 (good at both, so no gap); Gemma 2 9B H 0.36, R 0.39; Qwen2.5 14B H 0.34, R 0.30. Three of four fail R too (R < 0.6): a zero gap there means weak in both, not strong in both.

**Hd/Rd caveat (corrected):** a constant label bias cannot create a gap between Hd and Rd. The open confound is copying the label shown in the prompt. Cot Rd traces are coded inference vs echo in RESULTS.md; logprob Rd versus Hd gaps stay confounded.

See DECISIONS.md for every decision.
