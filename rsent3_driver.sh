#!/bin/bash
python -W ignore real_sentence3.py run --model qwenon_pin --phase full --cap 3.0
python -W ignore real_sentence3.py run --model gpt62sol --phase smoke --cap 1.5
python -W ignore real_sentence3.py run --model gpt62sol --phase full --cap 1.5
echo DRIVER_DONE
