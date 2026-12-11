import json, glob
t = 0.0
for f in glob.glob("data/tiers/mpB/spend_*.json") + glob.glob("data/dose/mpB/spend_*.json"):
    try: t += json.load(open(f))["total"]
    except Exception: pass
print(f"{t:.2f}")
