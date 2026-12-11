# Frozen test pool

`test_pool.jsonl` (hash in HASH.txt) is TEST data. No wording, threshold, close-call definition, parser or analysis choice may be tuned on it.
Dev set = the 150 pairs in data/panel/pairs.jsonl (manifest: dev_manifest.json). Rebuild check: `sha256sum test_pool.jsonl` must equal HASH.txt.
Selection: RewardBench filtered split, same 12 subsets and same length filter (<= 3500 characters in total) as dev; excluded the 150 dev pairs, anything with the same prompt,
prompt 3-gram Jaccard >= 0.8 or full-text Jaccard >= 0.5 against any dev pair, ; repeated prompts inside the pool are kept (needed to reach 1000) and share a `prompt_group` id, so analyses must cluster on it; seeded; A/B position randomised once with the seed.
Allocation follows the dev stratum proportions, capped by availability, remainder redistributed (see audit).
