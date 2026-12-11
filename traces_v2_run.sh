#!/bin/bash
# Order of the plan: Sonnet existing, Haiku existing, Sonnet new s=0, then new s=1 per model (Sol, Qwen on, Flash) while the cap (USD 25, list prices) allows. Keys from the caller's environment.
python traces_v2.py code --coder sonnet --set existing > data/trace/v2/log_sonnet_existing.txt 2>&1
python traces_v2.py code --coder haiku --set existing > data/trace/v2/log_haiku_existing.txt 2>&1
python traces_v2.py code --coder sonnet --set new --samples 0 > data/trace/v2/log_sonnet_new0.txt 2>&1
for j in gpt62sol qwenon flash; do python traces_v2.py code --coder sonnet --set new --samples 1 --judges $j > data/trace/v2/log_sonnet_new1_$j.txt 2>&1; done
echo DONE > data/trace/v2/done.txt
