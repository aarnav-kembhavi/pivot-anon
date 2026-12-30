"""Wrapper for the six-judge MP_B holdout (plan reports/plans/MPB_SIX_JURY.md). Registers the pinned OpenRouter configs, then runs screen.py or dose.py.
Usage: python mpb6.py screen|dose <args as for screen.py / dose.py>. No keys are read or stored here (environment only)."""
import sys, runpy
import panel3 as p3, orouter
OR = orouter.OR
OR["qwen_pin12"] = dict(OR["qwen_pin"], name="Qwen3.8 27B (reasoning off, pinned Wafer, 12000 tokens)", max_out=12000)
OR["dsflash_pin"] = dict(OR["dsflash"], name="DeepSeek V4 Flash (reasoning off, provider pinned DeepInfra)", pin="DeepInfra")
for k in ("qwen_pin12", "dsflash_pin"):
    v = OR[k]; p3.MODELS[k] = dict(vendor="openrouter", alloc=2.0, thinking={"reasoning": v["reasoning"]}, **v)
which = sys.argv[1]; sys.argv = [which + ".py"] + sys.argv[2:]
runpy.run_path(which + ".py", run_name="__main__")
