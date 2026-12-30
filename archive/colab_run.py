"""Colab fallback: the same driver, writing to /content/data. Use it to run OLMo 2 logprob on a free Colab T4
while Kaggle is stuck.

Colab steps (new notebook, Runtime > Change runtime type > T4 GPU):
  1. Upload the project files config.yaml, kaggle_run.py, colab_run.py and the pivot/ folder to /content
     (or upload a zip and unzip it).
  2. !pip install -q -U transformers accelerate bitsandbytes pyyaml scipy
  3. !python colab_run.py            # OLMo 2 base, SFT, DPO, Instruct, logprob only
     Optional: !python colab_run.py --only olmo2_base      or      --phase cot --only llama31_8b
  4. Download /content/data (raw/*.jsonl, skipped.json, timing.json) and copy raw/ into data/raw/ of this project.

A Colab T4 is a single 15 GB GPU. The driver notices fewer than 2 GPUs and loads 7B to 9B models in nf4 (recorded in
/content/data/gpu_note.json), so those numbers differ slightly from the 2x T4 Kaggle fp16 runs. Say so when reporting.
Set HF_TOKEN in the environment if you hit download rate limits (not needed: the OLMo repos are ungated).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import kaggle_run  # noqa: E402

if __name__ == "__main__":
    args = sys.argv[1:]
    if "--out" not in args:
        args += ["--out", "/content/data"]
    if "--phase" not in args:
        args += ["--phase", "logprob"]
    if "--only" not in args:
        args += ["--only", "olmo2_base,olmo2_sft,olmo2_dpo,olmo2_instruct"]
    if "--config" not in args:
        args += ["--config", str(Path(__file__).parent / "config.yaml")]
    sys.argv = [sys.argv[0]] + args
    try:
        kaggle_run.main()
    except Exception:
        import traceback
        traceback.print_exc()
