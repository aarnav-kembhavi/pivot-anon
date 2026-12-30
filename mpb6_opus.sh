#!/bin/bash
# Opus MP_B holdout (plan addendum 2026-12-23): screen in blocks of 20 pairs of the hashed order, stop when >=15 B1 and >=15 B2 items or at 200 pairs; no STAY; dose on those items only.
# Keys from the caller's environment; none stored. Screening cap 7, dose cap 11 (hard; spend files are per run, so remaining cap is tracked here).
set -u
mkdir -p data/tiers/mpB data/dose/mpB data/mpB6
N=20
while [ $N -le 200 ]; do
  SP0=$(python -c "import json,os;f='data/tiers/mpB/spend_screen_opus.json';print(json.load(open(f))['total'] if os.path.exists(f) else 0)")
  CAPREM=$(python -c "print(round(7-float('$SP0'),4))")
  python -W ignore mpb6.py screen run --model opus --pool mp_B.jsonl --npairs $N --cap $CAPREM --approved >> data/mpB6/log_screen_opus.txt 2>&1
  SP=$(python -c "import json;print(json.load(open('data/tiers/mpB/spend_screen_opus.json'))['total'])")
  read B1 B2 <<< $(python -c "
import json
r=[json.loads(l) for l in open('data/tiers/mpB/opus.jsonl')]
r=[x for x in r if x['tier']!='invalid' and x['t'] is not None]
print(sum(0.10<=x['t']<=0.17 for x in r), sum(0.30<=x['t']<=0.45 for x in r))")
  echo "[opus] pairs $N spend $SP B1 $B1 B2 $B2"
  if [ "$B1" -ge 15 ] && [ "$B2" -ge 15 ]; then echo "[opus] bins filled at $N pairs"; break; fi
  if python -c "import sys;sys.exit(0 if float('$SP')>=6.9 else 1)"; then echo "[opus] screening cap reached"; break; fi
  N=$((N+20))
done
python -W ignore mpb6.py dose run --model opus --models opus --source mp_B --per-bin 15 --stay 0 --cap 11 > data/mpB6/log_dose_opus.txt 2>&1
echo "[opus] dose done"; echo DONE
