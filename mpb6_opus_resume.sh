#!/bin/bash
# Resume of the Opus MP_B dose run (items fixed in data/dose/mpB/items_opus.json), cap 11 USD. Keys from the caller's environment.
python -W ignore mpb6.py dose run --model opus --models opus --source mp_B --per-bin 15 --stay 0 --cap 11 > data/mpB6/log_dose_opus_resume.txt 2>&1
echo "[opus] dose resume done $(date -u +%H:%M)"; echo DONE
