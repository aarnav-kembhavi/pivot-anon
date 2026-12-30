#!/bin/bash
# Opus jury lines (plan MPB_SIX_JURY.md lines b and c). Keys from the caller's environment. Run once. Cap 4.5 = 1.5 per condition.
python -W ignore kaggle_run.py --api --config config_mpb6_jury.yaml --only claude_opus_jury --out data --spend-file spend_mpb6_opus_jury.json --cap 4.5 --run-cap > data/mpB6/log_jury_claude_opus_jury.txt 2>&1
echo "[claude_opus_jury] done $(date -u +%H:%M)"; echo DONE
