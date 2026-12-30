# Cost estimate: REAL vs VP sentence run (no call made yet)

Calls: 960 per judge (30 items x 16 cells x 2 samples), 1,920 in all, plus 10 smoke calls (5 per judge, counted inside the 960).

Per call cost from this project's saved spend files (same prompts and models): Sonnet 0.0069 (X95 step 2), 0.0079 (B4), 0.0061 (MP_A dose); Flash 0.0054 (X95 step 2), 0.0056 (B4), 0.0026 (MP_A dose, shorter answers). REAL answers are usually shorter than VP answers.

| judge | calls | per call used | estimate | range |
|---|---|---|---|---|
| Sonnet 5.5 | 960 | 0.0072 | 6.9 | 5.9 to 7.6 |
| Gemini 3.8 Flash | 960 | 0.0050 | 4.8 | 2.5 to 5.4 |
| total | 1,920 | | 11.7 | 8.4 to 13.0 |

Proposed caps: Sonnet 8.5, Flash 6.0 (total 14.5). The run stops itself if the 100-call projection exceeds the cap.
