#!/bin/bash
for spec in dsflash:0.15 gpt6luna:0.20 haiku:0.30 flash:2.0 sonnet:5.0; do
  m=${spec%%:*}; c=${spec##*:}
  python -W ignore fixtest_sent.py run --model $m --phase smoke --cap $c
  python -W ignore fixtest_sent.py run --model $m --phase full --cap $c
done
echo DRIVER_DONE
