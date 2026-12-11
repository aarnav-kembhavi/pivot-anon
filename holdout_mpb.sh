#!/bin/bash
# MP_B holdout driver (plan reports/plans/HOLDOUT_MPB.md). Keys must be in the environment of the caller; none are stored here.
set -u
step() {  # model screencap dosecap
  m=$1
  python screen.py run --model $m --pool mp_B.jsonl --npairs 200 --cap $2 --approved > data/mpB_log_screen_$m.txt 2>&1
  python dose.py run --model $m --models $m --source mp_B --per-bin 15 --stay 10 --cap $3 > data/mpB_log_dose_$m.txt 2>&1
  echo "[$m] done, holdout cumulative USD $(python cum_spend.py)"
}
mkdir -p data/tiers/mpB data/dose/mpB
step sonnet 4.5 6 &
step flash 2 3.5 &
wait
C=$(python cum_spend.py); echo "after Sonnet and Flash: cumulative USD $C"
if python -c "import sys; sys.exit(0 if float('$C')<25 else 1)"; then step gpt62sol 2 3.5; else echo "Sol skipped: cumulative $C not under 25"; fi
echo "FINAL cumulative USD $(python cum_spend.py)"; echo DONE > data/mpB_done.txt
