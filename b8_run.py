"""B8: Qwen3.8 27B reasoning off, pinned Wafer, 12,000 token limit, VP, X50/65/80/95, the 31 items of the reasoning run, 2 samples (plan reports/plans/FINAL_B8.md; the 12,000 limit is the owner's later instruction, hashed in reports/plans/FILL_changes.md). python b8_run.py --phase smoke|full --cap C"""
import argparse, json, random
import dose, panel3 as p3, screen, orouter, gen_run
dose.set_source("mp_A"); screen.set_pool("mp_A.jsonl")
orouter.OR["qwen_pin12"] = dict(orouter.OR["qwen_pin"], name="Qwen3.8 27B (reasoning off, pinned Wafer, 12000 tokens)", max_out=12000); v = orouter.OR["qwen_pin12"]; p3.MODELS["qwen_pin12"] = dict(vendor="openrouter", alloc=2.0, thinking={"reasoning": v["reasoning"]}, **v)
ITEMS = json.load(open("data/dose/mp/items_qwenon.json"))
ap = argparse.ArgumentParser(); ap.add_argument("--phase", default="full"); ap.add_argument("--cap", type=float, required=True); a = ap.parse_args()
J = [dict(it=it, cell=f"X{X}", s=s) for it in ITEMS for X in (50, 65, 80, 95) for s in range(2)]; random.Random(20261408).shuffle(J)
gen_run.execute("B8", "qwen_pin12", J, lambda ps, T, j: dose.build(ps, T, "VP", j["cell"]), ("cell", "s"), "data/final/B8", a.cap, a.phase)
