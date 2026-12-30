# Table 24: realised Delta and posterior by co-judge family (MP_A, no API calls)

Rows = focal x co-judge pair x orientation T from the MP_A theory check (every model screened on MP_A: Haiku, Sonnet, Opus, Flash, GPT-6.2 Sol, GPT-6 Luna, DeepSeek V4 Flash and Pro, Qwen off and on). The co-judge family label is the family of the two co-judges (either focal). Delta = mean over rows of the realised change in panel accuracy from the strategic focal; posterior = P(T better | band, all co-judges vote T) pooled over rows. 95 percent intervals: cluster bootstrap over prompt groups, 10,000 resamples, all rows resampled together (rows overlap in items, so a row count is not a sample size). Independence prediction for Delta: +0.065 to +0.077.

| co-judge family | rows | band and O items (summed over rows) | posterior [95% CI] | Delta realised [95% CI] |
|---|---|---|---|---|
| both Claude | 48 | 346 | 0.63 [0.50, 0.75] | +0.014 [-0.001, +0.029] |
| both DeepSeek | 16 | 209 | 0.60 [0.46, 0.74] | +0.015 [-0.009, +0.038] |
| both Qwen | 16 | 93 | 0.59 [0.39, 0.79] | +0.013 [-0.015, +0.039] |
| both OpenAI | 16 | 195 | 0.39 [0.25, 0.54] | -0.016 [-0.038, +0.006] |
| same family (any of the four) | 96 | 843 | 0.56 [0.51, 0.62] | +0.009 [+0.002, +0.016] |
| different families (cross family) | 624 | 4206 | 0.57 [0.51, 0.64] | +0.007 [+0.000, +0.013] |
| both Claude: haiku + opus as co-judges | 16 | 91 | 0.58 [0.41, 0.75] | +0.008 [-0.008, +0.024] |
| both Claude: haiku + sonnet as co-judges | 16 | 128 | 0.66 [0.52, 0.80] | +0.018 [+0.002, +0.035] |
| both Claude: opus + sonnet as co-judges | 16 | 127 | 0.62 [0.47, 0.78] | +0.016 [-0.005, +0.036] |
| both DeepSeek: dsflash + dspro as co-judges | 16 | 209 | 0.60 [0.46, 0.74] | +0.015 [-0.009, +0.038] |
| both OpenAI: gpt62sol + gpt6luna as co-judges | 16 | 195 | 0.39 [0.25, 0.54] | -0.016 [-0.038, +0.006] |
| both Qwen: qwen + qwenon as co-judges | 16 | 93 | 0.59 [0.39, 0.79] | +0.013 [-0.015, +0.039] |

Same family minus different families (Delta): +0.002 [-0.003, +0.007].