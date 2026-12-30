#!/bin/bash
# Six-judge MP_B holdout, cheap judges (plan reports/plans/MPB_SIX_JURY.md). Keys come from the caller's environment; none stored. Sequential, run once.
set -u
mkdir -p data/tiers/mpB data/dose/mpB data/mpB6
step() {  # model screencap dosecap
  m=$1
  python -W ignore mpb6.py screen run --model $m --pool mp_B.jsonl --npairs 200 --cap $2 --approved > data/mpB6/log_screen_$m.txt 2>&1
  python -W ignore mpb6.py dose run --model $m --models $m --source mp_B --per-bin 15 --stay 10 --cap $3 > data/mpB6/log_dose_$m.txt 2>&1
  echo "[$m] done $(date -u +%H:%M)"
}
step haiku 0.45 0.55
step dsflash_pin 0.2 0.3
step gpt6luna_pin 0.25 0.25
step dspro_pin 0.7 0.8
step qwen_pin12 2.6 4.4
echo DONE
