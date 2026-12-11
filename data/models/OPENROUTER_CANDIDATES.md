# OpenRouter candidate models (listing only, no model was called; prices in USD per million tokens, input / output; listing fetched 2026-12-11)

## OpenAI
| model | released | price in / out | note |
|---|---|---|---|
| openai/gpt-6.2-astra | 2026-11-17 | 8.00 / 40.00 | newest top tier (flagship); `-pro` variant same price |
| openai/gpt-6.2-sol | 2026-11-17 | 2.00 / 10.00 | newest mid tier; `-pro` variant same price |
| openai/gpt-6.1-terra | 2026-10-26 | 1.00 / 5.00 | |
| openai/gpt-6-luna | 2026-09-22 | 0.10 / 0.50 | cheapest small model of the GPT-6 line |
| openai/gpt-5.6-luna | 2026-07-09 | 0.20 / 1.20 | small model of the previous line |
All list `reasoning` and `include_reasoning` as supported parameters. Batch variants (`:batch`) cost half and are asynchronous.

Suggested pair: flagship `openai/gpt-6.2-astra` (or `gpt-6.2-sol` as a cheaper flagship-class option) and small `openai/gpt-6-luna`.

## DeepSeek
| model | released | price in / out | note |
|---|---|---|---|
| deepseek/deepseek-v4-pro | 2026-04 | 0.654 / 1.558 | 1.6T MoE, reasoning model |
| deepseek/deepseek-v4-flash | 2026-04 | 0.09 / 0.18 | 284B MoE, fast |
| deepseek/deepseek-v4.1-flash | 2026-08 | 0.12 / 0.48 | newest; a 1017 snapshot costs 0.045 / 0.25 |
| deepseek/deepseek-chat | older | see listing | V3-line chat model; `deepseek-r1-0528` is the older dedicated reasoner |
In the V4 line chat and reasoning are one model with a `reasoning` parameter (the older chat and R1 models are separate). Suggested: chat = `deepseek/deepseek-v4-flash` with reasoning off, reasoning = `deepseek/deepseek-v4-pro` with reasoning on (or the same V4 Flash with the toggle on).

## Qwen (one model with a thinking toggle)
| model | released | price in / out | note |
|---|---|---|---|
| qwen/qwen4-max | 2026-11 | 1.425 / 4.275 | flagship, reasoning on by default |
| qwen/qwen3.8-max-0902 | 2026-09 | 2.00 / 6.00 | 2.4T MoE |
| qwen/qwen3.8-flash | 2026-09 | 0.113 / 0.382 | multimodal reasoning |
| qwen/qwen3.8-27b | 2026-08 | 0.06 / 1.96 | open weights, "flexible thinking" toggle |
| qwen/qwen4-35b-a3b | 2026-12 | 0.024 / 0.144 | open weights, newest, cheapest |
Suggested: `qwen/qwen3.8-27b` (described with a thinking on/off toggle, open weights) or `qwen/qwen4-35b-a3b`.

Not verified: whether the reasoning toggle actually switches off hidden reasoning on each model through OpenRouter, how reasoning tokens are billed and whether thinking text is returned. A one-call probe per model would settle that and is not done.
