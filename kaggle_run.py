"""Single driver. `python kaggle_run.py --config config.yaml --out /kaggle/working/data` (or --mock on CPU).
Order: all logprob runs, then non thinking cot, then thinking cot. Each model is loaded once per group,
sanity checked in fp16, run, then freed and (optionally) deleted from the HF cache."""
import datetime
import argparse
import gc
import json
import os
import shutil
import sys
import time
import traceback
from itertools import groupby
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from pivot import games                                   # noqa: E402
from pivot.runner import (CostCap, GeminiBackend, make_api_backend, HFBackend, MockBackend, SanityError, Spend, estimate_cost, rerun_truncated,   # noqa: E402
                          load_config, run_cot,   # noqa: E402
                          run_logprob)


def phase(r):
    return 0 if r["mode"] == "logprob" else (2 if r.get("thinking") else 1)


def ordered_groups(cfg, only=None, api=False):
    is_api = lambda r: cfg["models"][r["model"]].get("backend") in ("gemini", "anthropic", "openrouter")
    runs = [r for r in cfg["runs"] if (not only or r["name"] in only or r["model"] in only) and is_api(r) == api]
    runs = sorted(runs, key=phase)                         # stable
    return [(k, list(g)) for k, g in groupby(runs, key=lambda r: (phase(r), r["model"]))]


def log_json(path, key, value):
    d = json.load(open(path)) if Path(path).exists() else {}
    d[key] = value
    json.dump(d, open(path, "w"), indent=1)


def pick_cache():
    """Choose a writable cache dir with the most free space; print df. Sets PIVOT_CACHE."""
    best = None
    for base in ("/kaggle/tmp", "/content", "/tmp", "/kaggle/working", os.environ.get("HF_HOME", "")):
        if not base or not os.path.isdir(base):
            continue
        d = Path(base) / "pivot_hf"
        try:
            d.mkdir(parents=True, exist_ok=True)
            t = d / ".w"
            t.write_text("x")
            t.unlink()
            free = shutil.disk_usage(d).free / 1e9
        except Exception as e:
            print(f"  cache candidate {base} unusable: {e}", flush=True)
            continue
        print(f"  cache candidate {base}: {free:.0f} GB free", flush=True)
        if best is None or free > best[0]:
            best = (free, d)
    if best:
        os.environ["PIVOT_CACHE"] = str(best[1])
    return best


def delete_cache(repo):
    root = os.environ.get("PIVOT_CACHE")
    if not root:
        return
    shutil.rmtree(Path(root) / ("models--" + repo.replace("/", "--")), ignore_errors=True)


def adapt_to_gpus(cfg, out, cpu):
    """If the machine is not 2 GPUs, 8B and 9B fp16 models cannot fit: switch them to nf4 and record it."""
    if cpu:
        return
    try:
        import torch
        n = torch.cuda.device_count()
        names = [torch.cuda.get_device_name(i) for i in range(n)]
    except Exception:
        return
    note = {"gpus": names}
    if n < 2:
        sw = [m for m, sp in cfg["models"].items() if sp.get("quant") is None and sp.get("chat") is not None
              and any(k in sp["repo"].lower() for k in ("8b", "9b", "7b"))]
        for m in sw:
            cfg["models"][m]["quant"] = "nf4"
        note["switched_to_nf4"] = sw
    print("GPU adaptation:", note, flush=True)
    log_json(Path(out) / "gpu_note.json", "gpu", note)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config.yaml")
    ap.add_argument("--out", default="data")
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--cpu", action="store_true")
    ap.add_argument("--only", default="", help="comma separated run or model names")
    ap.add_argument("--phase", default="all", choices=["all", "logprob", "cot"])
    ap.add_argument("--run-cap", action="store_true", help="--cap limits what this invocation spends, not the spend file total")
    ap.add_argument("--cap", type=float, default=None, help="spend cap in USD (default: spend_cap_usd in the config)")
    ap.add_argument("--spend-file", default="spend.json")
    ap.add_argument("--skip-estimate", action="store_true")
    ap.add_argument("--rerun-truncated", action="store_true", help="with --api: rerun calls that hit the output cap, at 8000 tokens")
    ap.add_argument("--api", action="store_true", help="run only the Gemini API runs (run C); default runs everything else")
    a = ap.parse_args()
    cfg = load_config(a.config)
    out = Path(a.out)
    (out / "raw").mkdir(parents=True, exist_ok=True)
    only = set(filter(None, a.only.split(",")))
    if a.phase != "all":
        cfg["runs"] = [r for r in cfg["runs"] if (r["mode"] == "logprob") == (a.phase == "logprob")]
    if not a.api:
        adapt_to_gpus(cfg, out, a.mock or a.cpu)
    spend = Spend(out / a.spend_file, a.cap if a.cap is not None else cfg.get('spend_cap_usd', 20), per_run=a.run_cap) if a.api else None
    token = os.environ.get("HF_TOKEN") or None
    skipped, timing = out / "skipped.json", out / "timing.json"
    sanity_user = games.build("H", 7, 0.5, 0, "logprob")["user"]
    t_all = time.time()
    groups = ordered_groups(cfg, only, a.api)
    if a.api and not a.skip_estimate:                           # cost estimate first, abort if over the cap
        total, backends = 0.0, {}
        for (ph, model), runs in groups:
            b = make_api_backend(cfg["models"][model], spend)
            per, est = 0.0, 0.0
            for r_ in runs:
                per, e_ = estimate_cost(b, cfg, r_.get("max_new_tokens", 4000), run=r_, out_dir=out)
                est += e_
            total += est
            print(f"  cost estimate {model} ({b.name}): ${per:.4f} per call, about ${est:.2f} for {runs[0]['name']}", flush=True)
        total_est = total
        print(f"TOTAL ESTIMATE ${total_est:.2f} vs cap ${spend.cap:.2f} (pilot spend so far ${spend.d['total']:.3f})", flush=True)
        log_json(out / ("cost_estimate_" + a.spend_file), "estimate", {"usd": round(total_est, 2), "cap": spend.cap})
        if total_est > spend.cap:
            print("ESTIMATE EXCEEDS CAP: not starting", flush=True)
            return
    for (ph, model), runs in groups:
        spec = cfg["models"][model]
        t0 = time.time()
        print(f"\n=== phase {ph}: {model} ({spec['repo']}) runs={[r['name'] for r in runs]}", flush=True)
        backend = None
        if not (a.mock or a.cpu or a.api):
            pick_cache()
        try:
            backend = (make_api_backend(spec, spend) if a.api else
                       MockBackend(cfg["seed"]) if a.mock else HFBackend(spec, token, cpu=a.cpu))
            backend.sanity(sanity_user)
        except Exception as e:
            reason = f"{type(e).__name__}: {e}"
            print(f"  SKIP {model}: {reason}", flush=True)
            if not isinstance(e, SanityError):
                traceback.print_exc()
            log_json(skipped, f"{model}@phase{ph}", reason)
            if backend is not None:
                backend.close()
            gc.collect()
            if cfg.get("delete_hf_cache") and not a.mock:
                delete_cache(spec["repo"])
            continue
        for r in runs:
            path = out / "raw" / f"{r['name']}.jsonl"
            t1 = time.time()
            try:
                (rerun_truncated if a.rerun_truncated else run_logprob if r["mode"] == "logprob" else run_cot)(backend, r, cfg, path)
            except Exception as e:
                print(f"  RUN FAILED {r['name']}: {type(e).__name__}: {e}", flush=True)
                traceback.print_exc()
                log_json(skipped, r["name"], f"{type(e).__name__}: {e}")
            log_json(timing, r["name"], round(time.time() - t1, 1))
        backend.close()
        del backend
        gc.collect()
        if cfg.get("delete_hf_cache") and not a.mock:
            delete_cache(spec["repo"])
        print(f"  group time {(time.time() - t0) / 60:.1f} min, total {(time.time() - t_all) / 60:.1f} min", flush=True)
    if a.api:
        import ledger
        ledger.add(f"puzzles-{a.spend_file.replace('.json', '')}-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "kaggle_run.py --api", ",".join(sorted({cfg['models'][g[0][1]]['repo'] for g in groups})), "puzzle grid (40 diagnostic cells)", "see raw files", spend.d['total'], str(out / 'raw'), "RESULTS.md / data/claude_puzzle_report.md")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()        # never fail the kernel: partial results are already on disk
    sys.exit(0)
