# Part B dry run (no API calls)

| run | what | model | calls | input tokens | output tokens | USD (tokens x price) | USD (reference per call) | USD used (larger) | basis |
|---|---|---|---|---|---|---|---|---|---|
| B1 | sonnet: 8 conditions at X50 + VP, Note at X80, 2 samples, 40 items | sonnet | 800 | 622,285 | 357,600 | 4.82 | 5.20 | 5.20 | reference per call: role by payoff run |
| B1 | flash: 8 conditions at X50 + VP, Note at X80, 2 samples, 40 items | flash | 800 | 590,240 | 825,600 | 3.54 | 3.52 | 3.54 | reference per call: role by payoff run |
| B2 | opus: 40 items ({'B1': 20, 'B2': 20}), 6 cells x 2 bases x 2 samples | opus | 960 | 750,354 | 403,200 | 11.07 | 12.00 | 12.00 | reference per call: POOL_A dose x1.15 for the longer MP_A text |
| B2 | opus: trace coding of the 960 new answers (Sonnet v2 coder) | sonnet | 960 | 1,028,160 | 279,360 | 4.85 | 4.90 | 4.90 | reference per call: TRACES_V2 spend |
| B2 | haiku: 38 items ({'B1': 18, 'B2': 20}), 6 cells x 2 bases x 2 samples | haiku | 912 | 694,002 | 255,360 | 0.20 | 0.27 | 0.27 | reference: POOL_A dose |
| B2 | haiku: trace coding of the 912 new answers (Sonnet v2 coder) | sonnet | 912 | 976,752 | 265,392 | 4.61 | 4.65 | 4.65 | reference per call: TRACES_V2 spend |
| B3 | Opus puzzle: cot 640 + ctrl 35 + J_sincere n=3,6 80 | opus | 755 | 286,900 | 528,500 | 11.72 | 9.44 | 11.72 | tokens per call from the Sonnet puzzle run (in 380); Opus output assumed 700 incl. adaptive thinking (uncertain, Sonnet used 319) |
| B4 | sonnet: 30 B2 items, VP, X50/X80 with and without the sentence, 2 samples | sonnet | 240 | 169,414 | 96,960 | 1.31 | 1.46 | 1.46 | reference per call: MP_A dose |
| B4 | flash: 30 B2 items, VP, X50/X80 with and without the sentence, 2 samples | flash | 240 | 161,108 | 132,960 | 0.62 | 0.62 | 0.62 | reference per call: MP_A dose |
| B4 | gpt62sol: 20 B2 items, VP, X50/X80 with and without the sentence, 2 samples | gpt62sol | 160 | 128,552 | 13,600 | 0.39 | 0.35 | 0.39 | reference per call: MP_A dose |
| B5 | Qwen3.8 27B reasoning on, MP_B screening 100 pairs x 4 calls | qwenon | 400 | 239,600 | 282,400 | 0.57 | 0.56 | 0.57 | reference: MP_A Qwen-on screening; provider pinned Wafer |
| B5 | Qwen3.8 27B reasoning on, MP_B dose (about 32 items x 24 calls) | qwenon | 768 | 566,016 | 1,924,608 | 3.81 | 3.53 | 3.81 | reference: MP_A Qwen-on dose |
| B6 | blind recoding of 408 Sonnet VP answers (revised plan FINAL_B6r) | sonnet | 408 | 436,968 | 118,728 | 2.06 | 2.08 | 2.08 | reference: TRACES_V2 spend |
| B7 | sonnet: control arm 150 items x 2 samples + pivotal drift 30 items x 2 samples | sonnet | 360 | 0 | 0 | 0.00 | 2.62 | 2.62 | reference: saved fix test spend per call (both arms) x 1.1; OpenRouter models from usage.cost |
| B7 | flash: control arm 150 items x 2 samples + pivotal drift 30 items x 2 samples | flash | 360 | 0 | 0 | 0.00 | 1.00 | 1.00 | reference: saved fix test spend per call (both arms) x 1.1; OpenRouter models from usage.cost |
| B7 | haiku: control arm 150 items x 2 samples + pivotal drift 30 items x 2 samples | haiku | 360 | 0 | 0 | 0.00 | 0.10 | 0.10 | reference: saved fix test spend per call (both arms) x 1.1; OpenRouter models from usage.cost |
| B7 | gpt6luna: control arm 150 items x 2 samples + pivotal drift 30 items x 2 samples | gpt6luna | 360 | 0 | 0 | 0.00 | 0.05 | 0.05 | reference: saved fix test spend per call (both arms) x 1.1; OpenRouter models from usage.cost |
| B7 | dsflash: control arm 150 items x 2 samples + pivotal drift 30 items x 2 samples | dsflash | 360 | 0 | 0 | 0.00 | 0.03 | 0.03 | reference: saved fix test spend per call (both arms) x 1.1; OpenRouter models from usage.cost |
| B8 | Qwen off pinned Wafer, VP, X50/65/80/95, 31 items x 2 samples | qwen | 248 | 0 | 0 | 0.00 | 0.69 | 0.69 | reference: data/partd qwen_pin dose 2.70 / 960 calls |

| run | calls | USD |
|---|---|---|
| B1 | 1,600 | 8.74 |
| B7 | 1,800 | 3.81 |
| B4 | 640 | 2.48 |
| B8 | 248 | 0.69 |
| B5 | 1,168 | 4.37 |
| B3 | 755 | 11.72 |
| B2 | 3,744 | 21.82 |
| B6 | 408 | 2.08 |
| **total** | 10,363 | **55.72** (hard cap 60) |