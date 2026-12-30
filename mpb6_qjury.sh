#!/bin/bash
# Qwen majority n=3 jury lines (plan MPB_SIX_JURY.md, line d). Keys from the caller's environment. Sequential, run once.
for r in or_qwen_jury or_qwenon_jury; do
  python -W ignore kaggle_run.py --api --config config_mpb6_jury.yaml --only $r --out data --spend-file spend_mpb6_jury.json --cap 1.0 --run-cap > data/mpB6/log_jury_$r.txt 2>&1
  echo "[$r] done $(date -u +%H:%M)"
done
echo DONE
