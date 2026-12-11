#!/bin/bash
# Sol rerun after the provider-key fix (orouter.py: "pin" is also the price). Keys from the caller's environment.
python screen.py run --model gpt62sol --pool mp_B.jsonl --npairs 200 --cap 2 --approved > data/mpB_log_screen_gpt62sol.txt 2>&1
python dose.py run --model gpt62sol --models gpt62sol --source mp_B --per-bin 15 --stay 10 --cap 3.5 > data/mpB_log_dose_gpt62sol.txt 2>&1
echo "[gpt62sol] done, holdout cumulative USD $(python cum_spend.py)" | tee -a data/mpB_driver.txt; echo DONE > data/mpB_done.txt
