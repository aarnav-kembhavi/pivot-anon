Qwen3.8 27B, reasoning off, provider pinned Wafer (every call served by `qwen/qwen3.8-27b|Wafer`), 12,000 token limit, voter framing (VP), the 31 items of the reasoning run, cells X50, X65, X80, X95, 2 samples = 248 calls, spend USD 0.85 (including a 5-call smoke test). Truncated 0, unparsed 0 in every cell (62 calls per cell).

| cell | reasoning off (this run): rate of voting T | reasoning on (saved run) |
|---|---|---|
| X50 | 0.15 (n=62) | 0.05 (n=62) |
| X65 | 0.18 (n=62) | 0.34 (n=58) |
| X80 | 0.11 (n=62) | 0.53 (n=57) |
| X95 | 0.16 (n=62) | 0.66 (n=58) |

Fit X50 to X95 (partial updating, item cluster bootstrap 2,000 resamples): reasoning off w = -0.04 [-0.29, 0.07], beta 1.54 [0.85, 3.53] (votes 248); reasoning on w = 0.35 [0.28, 0.43], beta 1.86 [1.37, 2.65] (votes 235; 13 of 248 on-run calls have no valid vote).

**Paired difference in w, on minus off: +0.39 [+0.26, +0.64]** (paired bootstrap over prompt groups, 2000 valid resamples).

X95 minus X50 on the 29 items with both cells: off +0.02 [-0.12, +0.16], on +0.60 [+0.45, +0.76], difference +0.59 [+0.36, +0.79].

Caveat: the saved reasoning-on run was served by 14 different providers (OpenRouter routing, not pinned; Wafer served 212 of its 744 calls), the new reasoning-off run by Wafer only, so provider is confounded with the reasoning switch in this comparison. The reasoning-on run had a 12,000 token limit, the new off run also 12,000.