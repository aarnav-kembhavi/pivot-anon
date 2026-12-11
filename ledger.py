"""Appends one row to RESULTS_LEDGER.md. Called at the end of every script run that spends money (never raises, never prints a key)."""
import datetime, subprocess
from pathlib import Path

LEDGER = Path(__file__).parent / "RESULTS_LEDGER.md"


def commit():
    try:
        h = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=LEDGER.parent, timeout=20).stdout.strip() or "no commit"
        dirty = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True, cwd=LEDGER.parent, timeout=20).stdout.strip()
        return h + (" (uncommitted changes)" if dirty else "")
    except Exception:
        return "git unavailable"


def add(id, script, models, item_set, n_items, spend_usd, raw_path, report_path="", headline="", status="in progress", plan_hash="none", date=None, git=None):
    try:
        cell = lambda x: str(x).replace("|", "/").replace("\n", " ")
        row = [id, date or datetime.date.today().isoformat(), f"{script} @ {git or commit()}", models, item_set, plan_hash, n_items,
               f"{spend_usd:.2f}" if isinstance(spend_usd, (int, float)) else spend_usd, raw_path, report_path, headline, status]
        with open(LEDGER, "a", encoding="utf8") as f:
            f.write("| " + " | ".join(cell(x) for x in row) + " |\n")
    except Exception as e:                                     # a ledger problem must never stop or hide a run
        print(f"[ledger] could not append: {type(e).__name__}", flush=True)
