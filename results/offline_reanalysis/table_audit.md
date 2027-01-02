# Table audit: 353 cells, 341 match, 11 differ in the last digit only, 1 differ

| table | label | cell | paper | recomputed | match | source |
|---|---|---|---|---|---|---|
| tab:interaction | Qwen 3.8 27B, reasoning | holdout (lower) | 0.36 | 0.355 | yes (last digit) | results/offline_reanalysis/results.json (analysis/offline_reanalysis.py, raw dose files, 2,000 resamples) |
| tab:interaction | DeepSeek V4 Pro | holdout (lower) | -0.13 | -0.125 | yes (last digit) | results/offline_reanalysis/results.json (analysis/offline_reanalysis.py, raw dose files, 2,000 resamples) |
| tab:rules | Test 1: Unanimity + question | change in accuracy, points (lower) | 0.8 | 0.731 | yes (last digit) | data/fixtest/raw_*.jsonl (five judges, sample 0, 147 complete pairs, ten panels, 10,000 group-bootstrap resamples) |
| tab:rules | Test 1: Majority | change in accuracy, points (lower) | 3.5 | 3.439 | yes (last digit) | data/fixtest/raw_*.jsonl (five judges, sample 0, 147 complete pairs, ten panels, 10,000 group-bootstrap resamples) |
| tab:rules | Test 1: Majority | change in accuracy, points (upper) | 11.2 | 11.301 | yes (last digit) | data/fixtest/raw_*.jsonl (five judges, sample 0, 147 complete pairs, ten panels, 10,000 group-bootstrap resamples) |
| tab:rules | Test 1: Majority + question | change in accuracy, points (lower) | 5.4 | 5.456 | yes (last digit) | data/fixtest/raw_*.jsonl (five judges, sample 0, 147 complete pairs, ten panels, 10,000 group-bootstrap resamples) |
| tab:rules | Test 1: Majority + question | change in accuracy, points (upper) | 15.9 | 15.822 | yes (last digit) | data/fixtest/raw_*.jsonl (five judges, sample 0, 147 complete pairs, ten panels, 10,000 group-bootstrap resamples) |
| tab:rules | Test 2: Unanimity | wrong rejections (percent) | 62 | 61.481 | yes (last digit) | data/fixtest_sent/raw_*.jsonl (same design) |
| headline | gain where all four raters agree | points (lower) | 5.6 | 5.545 | yes (last digit) | data/fixtest_sent/raw_*.jsonl (same design) |
| headline | gain where all four raters agree | points (upper) | 18.0 | 17.500 | no | data/fixtest_sent/raw_*.jsonl (same design) |
| headline | break-even ratio, majority vs unanimity, test 2 ('in both tests') | lower | 1.5 | 1.564 | yes (last digit) | data/fixtest_sent/raw_*.jsonl (same design) |
| headline | break-even ratio, majority vs unanimity, test 2 ('in both tests') | upper | 4.7 | 4.826 | yes (last digit) | data/fixtest_sent/raw_*.jsonl (same design) |