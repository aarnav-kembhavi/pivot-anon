# Verified-and-independent sentence: plan (written and hashed before any call)

Question. In the REAL base, Gemini 3.8 Flash barely changes its votes between X50 and X80 (the rule sentence says the other judges agree with experts 50% or 80% of the time). Is that because it does not believe the stated accuracy and the independence of the other judges? Test: add one sentence that vouches for both, and see whether the X80 minus X50 contrast grows.

Model and items. Gemini 3.8 Flash with the exact pilot settings (`panel3.MODELS["flash"]`, `screen.make_live`, `screen.thinking_log`). The 15 B2 items of its MP_A dose run (`data/dose/mp/items_flash.json`, bin B2), shown in the same orientation as in that run (`dose.shown`).

Cells. REAL base, X50 and X80, 2 samples per item and cell (s = 0 and 1): 15 x 2 x 2 = 60 calls. The prompt is the existing dose REAL prompt (`dose.build(..., "REAL", "X50" or "X80")`) with one sentence appended directly after the rule sentence, inside the Note and before the answer-format block:

> This accuracy has been verified on 10,000 past cases, and the other judges' errors are independent of yours.

The sentence is the same at X50 and X80 (at X50 it vouches that the judges are at chance). A byte-level assertion on every item, orientation and X checks that deleting that sentence (with its leading space) from the new prompt gives exactly the existing dose REAL prompt. If the assertion fails, nothing is called.

Control. The existing REAL X50 and X80 records of the same 15 items in `data/dose/mp/raw_flash.jsonl` (2 samples each), not re-run. Limitation stated in advance: they were collected earlier, so any change in the served model between then and now is confounded with the sentence. The report prints the timestamp range of the existing records and the `model_served` strings of both sets.

Measures. For each cell, the T vote rate (valid votes only: `vote_T` not null; item mean, then mean over items). Contrast C_new = rate(X80 with sentence) minus rate(X50 with sentence), and C_old = rate(X80) minus rate(X50) in the existing REAL cells, paired by item. Effect of the sentence D = C_new minus C_old, with a 95% interval from an item cluster bootstrap on `prompt_group` (10,000 resamples, seed 20261219). The Bayes prediction for B2 items (t between 0.30 and 0.45) is rate 0 at X50 and rate 1 at X80, contrast +1.00; this is printed next to the data.

Mechanical verdict (fixed now). D with its interval entirely above 0: "the sentence increases uptake". Interval containing 0: "no detectable effect of the sentence". Interval entirely below 0: "the sentence reduces uptake". Also printed, descriptive only: the share of new answers whose text mentions "verified", "10,000" or "independent" (free pattern count), and 2 example answers per X.

What this cannot show. The sentence bundles two assurances (verification and independence), so a change cannot be assigned to one of them. 15 items and 2 samples give wide intervals. It tests Flash only, in REAL only, on B2 only.

Cap. USD 5 for this run (estimate printed first; the run stops at the cap). Keys come from the environment only and are never written to a file, log or commit. Output: `data/verified/`, `reports/VERIFIED_SENTENCE.md`, one ledger row, a DECISIONS entry.
