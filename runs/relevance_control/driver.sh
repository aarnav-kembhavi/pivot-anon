#!/bin/bash
cd <repo>
R="bash run_with_keys_usr.sh python runs/relevance_control/run.py"
$R --model sonnet --phase full --cap 4.0
$R --model flash --phase full --cap 2.5
echo DRIVER_DONE
