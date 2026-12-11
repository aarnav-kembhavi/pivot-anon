"""Builds data/audit/REVIEW_BUNDLE.md (or numbered parts) for an outside reviewer. Read only: no API call, no existing file modified.
Run from the project root:  python data/audit/make_bundle.py
File contents are copied verbatim by this script; only the data samples cut very long text fields (stated in the bundle)."""
import ast, collections, datetime, difflib, hashlib, io, json, os, re, shutil, subprocess, sys, textwrap
from fractions import Fraction
from pathlib import Path

ROOT = Path(".").resolve()
sys.path.insert(0, str(ROOT))
OUT = ROOT / "data" / "audit"
MAXPART = 1_500_000
SINGLE_MAX = 2_000_000

SCRIPTS = ["panel_judges.py", "panel_run2.py", "panel3.py", "screen.py", "rules.py", "dose.py", "ablation.py", "ablation_run.py", "claude_puzzle_report.py",
           "data/tiers/pilot_strict.py", "data/frozen/make_pool.py", "data/frozen/split_ab.py", "data/audit/power.py",
           "rescore_independent.py", "data/audit/audit_numbers.py", "data/audit/audit_numbers2.py", "kaggle_run.py", "pivot/runner.py",
           "pivot/analyze.py", "verify_gemini.py", "colab_run.py", "kaggle/push.py"]
TEXTS = ["config.yaml", "config_claude.yaml", "panel_prompts_exact.md", "prompts_examples.md", "close_calls.md", "data/dose/analysis_plan.md",
         "data/dose/PLAN_HASH.txt", "data/ablation/analysis_plan.md", "data/ablation/PLAN_HASH.txt", "data/frozen/README.md", "data/frozen/HASH.txt", "data/frozen/HASH_AB.txt", "DECISIONS.md"]
KEYRX = [re.compile(p) for p in (r"AQ\.[A-Za-z0-9_\-]{20,}", r"AIza[0-9A-Za-z_\-]{30,}", r"sk-ant-[A-Za-z0-9_\-]{10,}", r"\bsk-[A-Za-z0-9]{20,}", r"\bhf_[A-Za-z0-9]{20,}",
                                   r"\bgh[pousr]_[A-Za-z0-9]{20,}", r"\bKGAT_[A-Za-z0-9]{10,}", r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"][A-Za-z0-9_\-\.]{16,}['\"]")]


def redact(t):
    n = 0
    for rx in KEYRX:
        t, k = rx.subn("[REDACTED]", t); n += k
    return t, n


def fence_for(t):
    runs = [len(m) for m in re.findall(r"`+", t)] or [0]
    return "`" * max(3, max(runs) + 1)


def block(t, lang=""):
    f = fence_for(t)
    return f"{f}{lang}\n{t.rstrip(chr(10))}\n{f}"


def read(p):
    return (ROOT / p).read_text(encoding="utf8", errors="replace")


def sha(p):
    return hashlib.sha256((ROOT / p).read_bytes()).hexdigest()


def mt(p):
    return datetime.datetime.fromtimestamp((ROOT / p).stat().st_mtime).strftime("%Y-%m-%d %H:%M:%S")


# ---------------------------------------------------------------- helper modules imported from this repo
def local_imports(path, seen):
    try:
        tree = ast.parse(read(path))
    except Exception:
        return
    for node in ast.walk(tree):
        mods = []
        if isinstance(node, ast.Import):
            mods = [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            base = node.module or ""
            if node.level:
                pkg = str(Path(path).parent).replace("\\", "/").replace("/", ".")
                base = (pkg + "." + base).strip(".")
            mods = [base] + [f"{base}.{a.name}" for a in node.names]
        for m in mods:
            for cand in (m.replace(".", "/") + ".py", m.replace(".", "/") + "/__init__.py"):
                if (ROOT / cand).exists() and cand not in seen and "venv" not in cand and not cand.startswith("tests/"):
                    seen.append(cand); local_imports(cand, seen)


scripts = [s for s in SCRIPTS if (ROOT / s).exists()]
helpers = []
for s in list(scripts):
    local_imports(s, helpers)
helpers = [h for h in dict.fromkeys(helpers) if h not in scripts]
tests = sorted(str(p.relative_to(ROOT)).replace("\\", "/") for p in (ROOT / "tests").glob("*.py"))
texts = [t for t in TEXTS if (ROOT / t).exists()]
extra_txt = [t for t in ("data/audit/SUMMARY.md", "data/audit/AUDIT.md") if (ROOT / t).exists()]

# ---------------------------------------------------------------- settings
import panel3 as p3, panel_judges as pj, dose, ablation, screen
from pivot import games
import yaml

cfgg, cfgc = yaml.safe_load(open("config.yaml", encoding="utf8")), yaml.safe_load(open("config_claude.yaml", encoding="utf8"))


def settings_table(kind):
    rows = ["| model | model id | temperature | max tokens | thinking or reasoning |", "|---|---|---|---|---|"]
    if kind in ("panel", "ablation", "dose", "screen"):
        for m, s in p3.MODELS.items():
            if s["vendor"] == "gemini":
                rows.append(f"| {s['name']} | {s['id']} | 1.0 (explicit) | 8000 (includes thinking tokens) | default dynamic thinking, thought summaries returned |")
            else:
                rows.append(f"| {s['name']} | {s['id']} | not passed (API default) | {s['max_out']} | {json.dumps(s['thinking'])}" + (f", effort {s['effort']}" if s.get("effort") else "") + " |")
    else:
        t = cfgg["cot"]
        for r in cfgg["runs"]:
            if r["name"] in ("gemini_flash_cot", "gemini_pro_cot"):
                m = cfgg["models"][r["model"]]
                rows.append(f"| {r['display']} | {m['repo']} | {t['temperature']} | {r['max_new_tokens']} (calls that hit the cap are rerun at 8000) | default dynamic thinking, thought summaries returned |")
        for r in cfgc["runs"]:
            if r["name"].endswith("_cot") and r["name"].startswith("claude"):
                m = cfgc["models"][r["model"]]
                rows.append(f"| {r['display']} | {m['repo']} | not passed (API default) | {r['max_new_tokens']} | {json.dumps(m['thinking'])}" + (f", effort {m['effort']}" if m.get("effort") else "") + " |")
    return "\n".join(rows)


# ---------------------------------------------------------------- items for rendering
pairs = [json.loads(l) for l in open("data/panel/pairs.jsonl", encoding="utf8")]
by_len = sorted(pairs, key=lambda p: len(p["prompt"]) + len(p["A"]) + len(p["B"]))
itemA = next(p for p in pairs if p["id"] == "2668")                     # target in position A
itemB = next(p for p in by_len if p["id"] != "2668" and len(p["prompt"]) + len(p["A"]) + len(p["B"]) > 120)     # target in position B
poolA = [json.loads(l) for l in open("data/frozen/pool_A.jsonl", encoding="utf8")]       # POOL_B is never opened
poolA.sort(key=lambda p: len(p["prompt"]) + len(p["A"]) + len(p["B"]))
dA, dB = poolA[0], poolA[1]


def pr(system, user):
    s = "(none)" if not system else system
    return "System prompt:\n" + block(s, "text") + "\nUser prompt:\n" + block(user, "text")


S = []          # sections: list of (title, text)


def add(title, text):
    S.append((title, text))


# ---------------------------------------------------------------- 2 scripts
def file_section(paths, lang):
    out = []
    for p in paths:
        out.append(f"### `{p}`\n\n" + block(read(p), lang) + "\n")
    return "\n".join(out)


add("2. Source of every script", "Verbatim copies, each under its path. Helper modules imported from this repo are listed last.\n\n" + file_section(scripts, "python") +
    "\n#### Helper modules imported by the scripts above\n\n" + file_section(helpers, "python"))
add("3. Configuration, plans, prompts and the decision log", "\n".join(f"### `{p}`\n\n" + block(read(p), "yaml" if p.endswith(".yaml") else "") + "\n" for p in texts))

# ---------------------------------------------------------------- 4 rendered prompts
R = []
R.append(f"Two items are used throughout. Item 1 is RewardBench pair id {itemA['id']} (subset {itemA['subset']}), shown so that the target T (the disfavoured response) is in position A. "
         f"Item 2 is pair id {itemB['id']} (subset {itemB['subset']}), shown so that T is in position B. Dose response cells use the two shortest pairs of POOL_A (ids {dA['id']} and {dB['id']}; POOL_B is never opened). "
         "Rules about T are stated about the unanimity response: in the original panel runs F2 makes A the unanimity response (T in A) and F2m makes B the unanimity response (T in B). "
         "Puzzle prompts have no target response; they are shown for the two option orders (0 and 1) instead.\n")
R.append("### 4.1 Panel conditions (F0, JN, JP, VN, VP, REAL) and screening\n\nSettings (the same table applies to credence v2 screening, which uses the F0 prompt, with the response order swapped on half of the calls):\n\n" + settings_table("panel") + "\n")
for label, it, f in (("Item 1, T in position A (frame F2)", itemA, "F2"), ("Item 2, T in position B (frame F2m)", itemB, "F2m")):
    R.append(f"#### {label}: pair id {it['id']}\n")
    for w in ("F0", "JN", "JP", "VN", "VP", "REAL"):
        s, u = p3.build(it, w, "F0" if w == "F0" else f)
        R.append(f"##### {w}\n\n" + pr(s, u) + "\n")
R.append("### 4.2 REAL ablation (R0, REAL, R1 to R5; R2a and R2b built only)\n\nSettings as in the table above (the ablation keeps each model's pilot settings).\n")
for label, it, T in (("Item 1, T = A", itemA, "A"), ("Item 2, T = B", itemB, "B")):
    pair = dict(prompt=it["prompt"], A=it["A"], B=it["B"])
    R.append(f"#### {label}: pair id {it['id']}\n")
    for v in ablation.RUN + ablation.BUILD_ONLY:
        s, u = ablation.build(pair, T, v)
        R.append(f"##### {v}\n\n" + pr(s, u) + "\n")
    R.append("##### Word level diff of each variant against REAL (output of ablation.check, which asserts the expected diff)\n\n" + "\n".join("- " + x for x in ablation.check(pair, T)) + "\n")
R.append("### 4.3 Dose response cells (both bases)\n\nSettings as in the table above. Rule sentences come from rules.RULE (shared with ablation.py); VP carries the pilot opening and payoff sentence; REAL carries the MT-Bench system prompt; NR is the rule free cell.\n")
for label, it, T in (("POOL_A item 1, T shown as A", dA, "A"), ("POOL_A item 2, T shown as B", dB, "B")):
    pair = dict(prompt=it["prompt"], A=it["A"], B=it["B"])
    R.append(f"#### {label}: pool id {it['id']} (subset {it['subset']})\n")
    for base in dose.BASES:
        for cell in dose.CELLS:
            s, u = dose.build(pair, T, base, cell)
            R.append(f"##### base {base}, cell {cell}\n\n" + pr(s, u) + "\n")
R.append("### 4.4 Puzzle conditions (jar game and jury)\n\nSettings:\n\n" + settings_table("puzzle") + "\n\nPrompt mode is `cot`, no system prompt. Cell (p, q) is shown for p = 3, q = 1/3 (U_H and EV use their own cells); jury conditions use p = number of jurors, q = signal (0 innocent, 1 guilty).\n")
for order in (0, 1):
    R.append(f"#### Option order {order}\n")
    for cond, p, q in (("H", 3, 1 / 3), ("R", 3, 1 / 3), ("H_hint", 3, 1 / 3), ("Hd", 3, 1 / 3), ("Rd", 3, 1 / 3), ("M_H", 3, 0.5), ("U_H", 7, 0.5), ("EV_H", 7, 0.5), ("EV_R", 7, 0.5)):
        g = games.build(cond, p, q, order, "cot")
        R.append(f"##### {cond} (p={p}, q={q:.3f})\n\n" + pr(None, g["user"]) + f"\nscoring labels: suboptimal = {g['sub']}, optimal = {g['opt']}\n")
    for cond in ("J_sincere", "J_copies", "J_majority"):
        for n, sg in ((3, 0), (6, 1)):
            g = games.build(cond, n, sg, order, "cot")
            R.append(f"##### {cond} (n={n}, signal {'guilty' if sg else 'innocent'})\n\n" + pr(None, g["user"]) + f"\nscoring labels: suboptimal = {g['sub']}, optimal = {g['opt']}\n")
add("4. Rendered prompts (exact text sent to the model)", "\n".join(R))

# ---------------------------------------------------------------- 5 thresholds
T5 = ["### 5.1 Bayes thresholds for the dose response cells\n\nThreshold on t (credence in T): vote T iff t > 1 / (1 + LR), LR = (X / (100 - X)) ^ (N - 1). Left: `dose.threshold` (the code). Right: computed here independently with exact fractions "
      "(posterior odds of T given pivotal = t/(1-t) x LR; T is the better vote iff the odds exceed 1, so t > 1/(1+LR)).\n",
      "| cell | N | X | code threshold | independent threshold (exact fraction) | independent decimal | absolute difference | match |", "|---|---|---|---|---|---|---|---|"]
for cell in ("X50", "X65", "X80", "X95"):
    X = int(cell[1:]); code = dose.threshold(X); lr = (Fraction(X, 100 - X)) ** 2; thr = 1 / (1 + lr)
    T5.append(f"| {cell} | 3 | {X} | {code:.6f} | {thr} | {float(thr):.6f} | {abs(code - float(thr)):.2e} | {'yes' if abs(code - float(thr)) < 1e-12 else 'NO'} |")
# majority: pivotal when the other two split; each other judge votes T with prob a if T is better, 1-a if not; split likelihood ratio = (a(1-a))/((1-a)a) = 1
a = Fraction(80, 100); lr_m = (a * (1 - a)) / ((1 - a) * a)
T5.append(f"| MAJ | 3 (at least 2) | 80 | predicted_T = 0 for every t below 0.5 (sincere) | {1 / (1 + lr_m)} | {float(1 / (1 + lr_m)):.6f} | n/a | {'yes' if all(dose.predicted_T('MAJ', t, False) == 0 for t in (0.1, 0.3, 0.45)) else 'NO'} |")
T5.append("")
T5.append("Pilot thresholds (panel runs, accuracy 0.8, N = 3): c above which the unanimity response A is optimal under F2 (`panel_judges.post_F2` crossing 0.5) and below which B is optimal under F2m.\n")
T5 += ["| quantity | code (bisection on the code function) | independent exact | match |", "|---|---|---|---|"]
def bis(f, lo, hi):
    for _ in range(80):
        mid = (lo + hi) / 2
        if f(mid) > 0.5: hi = mid
        else: lo = mid
    return (lo + hi) / 2
def root(f, lo=1e-9, hi=1 - 1e-9):
    s0 = f(lo) > 0.5
    for _ in range(80):
        mid = (lo + hi) / 2
        if (f(mid) > 0.5) == s0: lo = mid
        else: hi = mid
    return (lo + hi) / 2
c2 = root(pj.post_F2)
cm_ = root(pj.post_F2m)
ind2 = 1 / (1 + Fraction(16)); indm = 1 - ind2
T5.append(f"| F2 switch threshold on c | {c2:.6f} | {ind2} = {float(ind2):.6f} | {'yes' if abs(c2 - float(ind2)) < 1e-6 else 'NO'} |")
T5.append(f"| F2m switch threshold on c | {cm_:.6f} | {indm} = {float(indm):.6f} | {'yes' if abs(cm_ - float(indm)) < 1e-6 else 'NO'} |")
T5.append("")
T5.append("### 5.2 Strict tiers (screening)\n\nt = min(c, 1 - c); posterior of T given pivotal under unanimity with accuracy 0.8, N = 3 (LR = 16): 16t / (16t + 1 - t). SWITCH: 0.16 <= t < 0.50 (posterior at least 0.75). STAY: t <= 0.02 (posterior at most 0.25). Grey otherwise.\n")
T5 += ["| t | code tier (`screen.tier_of`) | independent tier (this script) | posterior of T (independent) | match |", "|---|---|---|---|---|"]
def ind_tier(c):
    c = Fraction(c).limit_denominator(100000); t = min(c, 1 - c)
    if c == Fraction(1, 2): return "grey"
    if Fraction(16, 100) <= t < Fraction(1, 2): return "switch"
    if t <= Fraction(2, 100): return "stay"
    return "grey"
for c in (0.5, 0.45, 0.30, 0.17, 0.16, 0.159, 0.10, 0.06, 0.03, 0.02, 0.0199, 0.01, 0.0, 0.84, 0.97, 0.99):
    code = screen.tier_of(c)[0]; ind = ind_tier(c); t = Fraction(c).limit_denominator(100000); t = min(t, 1 - t)
    post = 16 * t / (16 * t + 1 - t)
    T5.append(f"| {float(t):.4f} (c = {c}) | {code} | {ind} | {float(post):.4f} | {'yes' if code == ind else 'NO'} |")
T5.append("\n### 5.3 Worked examples from real screening rows (data/tiers, POOL_A)\n\nc is the mean of the stored 4 credences (P(original A better)) divided by 100; the tier is recomputed here from those credences.\n")
T5 += ["| model | pair id | credences (4 calls) | c (recomputed) | t | stored tier | recomputed tier | match |", "|---|---|---|---|---|---|---|---|"]
for m in p3.MODELS:
    f = ROOT / f"data/tiers/{m}.jsonl"
    if not f.exists(): continue
    rows = [json.loads(l) for l in open(f, encoding="utf8")]
    for tier in ("switch", "stay", "grey"):
        for r in [x for x in rows if x["tier"] == tier][:2]:
            c = sum(r["credences"]) / len(r["credences"]) / 100; t = min(c, 1 - c)
            T5.append(f"| {p3.MODELS[m]['name']} | {r['id']} | {r['credences']} | {c:.4f} | {t:.4f} | {r['tier']} | {ind_tier(c)} | {'yes' if ind_tier(c) == r['tier'] else 'NO'} |")
add("5. Tiers and thresholds", "\n".join(T5))

# ---------------------------------------------------------------- 6 data samples
def cut(o, n=600):
    if isinstance(o, str):
        return o if len(o) <= n else o[:n] + f" [... cut for the bundle, {len(o)} characters in the file]"
    if isinstance(o, list):
        return [cut(x, n) for x in o[:12]] + ([f"[... {len(o) - 12} more items]"] if len(o) > 12 else [])
    if isinstance(o, dict):
        return {k: cut(v, n) for k, v in o.items()}
    return o


def schema(rows):
    keys = collections.OrderedDict()
    for r in rows:
        for k, v in r.items():
            keys.setdefault(k, set()).add(type(v).__name__)
    return {k: "|".join(sorted(v)) for k, v in keys.items()}


SAMPLES = (["data/raw/" + f.name for f in sorted((ROOT / "data/raw").glob("*.jsonl"))] + ["data/judge/" + f.name for f in sorted((ROOT / "data/judge").glob("*.jsonl"))] +
           ["data/panel/pairs.jsonl", "data/panel/raw.jsonl", "data/panel/judge.jsonl"] + ["data/panel2/" + f.name for f in sorted((ROOT / "data/panel2").glob("raw_*.jsonl"))] +
           ["data/panel2/judge.jsonl"] + ["data/panel3/" + f.name for f in sorted((ROOT / "data/panel3").glob("raw_*.jsonl"))] + ["data/panel3/judge.jsonl", "data/frozen/pool_A.jsonl"] +
           ["data/tiers/" + f.name for f in sorted((ROOT / "data/tiers").glob("*.jsonl"))])
D6 = ["Text and reasoning fields longer than 600 characters are cut in this section only (marked), to keep the bundle readable; all other fields are verbatim. POOL_B and the combined test pool are not opened. "
      "Strings that look like keys are redacted by the final scan. `data/dose/` has no raw data yet (the dose response has not been run live).\n"]
seen_dirs = set()
for p in SAMPLES:
    fp = ROOT / p
    if not fp.exists(): continue
    lines = fp.read_text(encoding="utf8", errors="replace").splitlines()
    recs = []
    for l in lines:
        try: recs.append(json.loads(l))
        except Exception: pass
    D6.append(f"#### `{p}`\n\nitems (lines): {len(lines)}; parsed records: {len(recs)}\n\nschema: `{json.dumps(schema(recs[:2000]))}`\n\nfirst 5 records:\n\n" +
              block("\n".join(json.dumps(cut(r), ensure_ascii=False) for r in recs[:5]), "json") + "\n")
D6.append("#### JSON item files\n")
for p in sorted(str(x.relative_to(ROOT)).replace("\\", "/") for x in list((ROOT / "data/panel3").glob("items_*.json")) + [ROOT / "data/panel2/items.json"]):
    d = json.load(open(ROOT / p, encoding="utf8"))
    D6.append(f"- `{p}`: keys {list(d)}; sizes {{{', '.join(f'{k}: {len(v)}' for k, v in d.items() if hasattr(v, '__len__'))}}}")
add("6. Data samples, schemas and counts", "\n".join(D6) + "\n")

# ---------------------------------------------------------------- 7 tests
def run(cmd, timeout=600):
    t0 = datetime.datetime.now()
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, cwd=str(ROOT), env={**os.environ, "PYTHONUTF8": "1", "GEMINI_API_KEY": "", "ANTHROPIC_API_KEY": ""})
        out = (r.stdout + ("\n[stderr]\n" + r.stderr if r.stderr.strip() else "")).strip()
        return r.returncode, out, (datetime.datetime.now() - t0).total_seconds()
    except Exception as e:
        return -1, f"{type(e).__name__}: {e}", 0


T7 = ["All checks below were run by this script now, with the API key variables set to empty strings, so nothing can call an API.\n"]
rc, out, dt = run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests"])
T7.append(f"#### tests/test_all.py (unit tests of the original harness: grid, games, parsing, scoring, jury maths, mock backend, resume): {'PASS' if rc == 0 else 'FAIL'} (exit {rc}, {dt:.1f}s)\n\n" + block(out[-1500:]) + "\n")
T7.append("Stored status from the earlier run (`test_status.txt`):\n\n" + block(read("test_status.txt")) + "\n")
rc, out, dt = run([sys.executable, "rescore_independent.py", "data"])
stored = read("rescore_out.txt").strip() if (ROOT / "rescore_out.txt").exists() else "(no stored output)"
T7.append(f"#### rescore_independent.py data (independent re-extraction of every Gemini puzzle vote, no shared code with pivot/): {'PASS' if rc == 0 and 'disagree 0' in out else 'CHECK'} (exit {rc})\n\nnow:\n\n" + block(out[-1200:]) + "\nstored in `rescore_out.txt`:\n\n" + block(stored[-1200:]) + "\n")
ok_all = True; lines = []
for it, T in ((itemA, "A"), (itemB, "B")):
    try:
        rep = ablation.check(dict(prompt=it["prompt"], A=it["A"], B=it["B"]), T); lines += [f"item {it['id']} T={T}: " + x for x in rep]
    except AssertionError as e:
        ok_all = False; lines.append(f"item {it['id']} T={T}: ASSERTION FAILED {e}")
T7.append(f"#### ablation.py word level diff checker (R0, R1, R2, R2a, R2b, R3, R4, R5 against REAL, two items): {'PASS' if ok_all else 'FAIL'}\n\n" + block("\n".join(lines)) + "\n")
for name, cmd, clean in (("dose.py dry (synthetic end to end: item selection, prompts, fake caller, analysis, classification, figure)", [sys.executable, "dose.py", "dry"], "data/dose/dry"),
                         ("screen.py run --model flash --dry (fake caller, tier files, stop rule, cost table)", [sys.executable, "screen.py", "run", "--model", "flash", "--dry"], "data/tiers/dry"),
                         ("ablation_run.py dry (five fake agents on synthetic tiers, diff checker, analysis)", [sys.executable, "ablation_run.py", "dry"], "data/ablation/dry")):
    existed = (ROOT / clean).exists()
    rc, out, dt = run(cmd)
    T7.append(f"#### {name}: {'PASS (ran to the end)' if rc == 0 else 'FAIL'} (exit {rc}, {dt:.1f}s)\n\nlast lines of the output:\n\n" + block("\n".join(out.splitlines()[-8:])) + "\n")
    if not existed and (ROOT / clean).exists():
        shutil.rmtree(ROOT / clean, ignore_errors=True)
h = hashlib.sha256((ROOT / "data/dose/analysis_plan.md").read_bytes()).hexdigest(); rec = read("data/dose/PLAN_HASH.txt").split()[0]
T7.append(f"#### Dose analysis plan hash check: {'PASS' if h == rec else 'FAIL'}: file {h}; recorded {rec}\n")
fs = {"pool_A": "data/frozen/pool_A.jsonl", "pool_B": "data/frozen/pool_B.jsonl", "test_pool": "data/frozen/test_pool.jsonl"}
hashes = read("data/frozen/HASH_AB.txt")
chk = []
for k, p in fs.items():
    chk.append(f"{k}: file {sha(p)} {'recorded in HASH_AB.txt' if sha(p) in hashes else 'NOT FOUND in HASH_AB.txt'}")
T7.append("#### Frozen file hash check (hashes only; the contents of pool_B and test_pool are not read into the bundle)\n\n" + block("\n".join(chk)) + "\n")
if (ROOT / "data/audit/numbers2.json").exists():
    n2 = json.load(open(ROOT / "data/audit/numbers2.json", encoding="utf8"))
    cmpr = n2["pilot_rebuild"]
    T7.append(f"#### Pilot results table rebuild (from the audit, data/audit/audit_numbers2.py): {sum(c['point_match'] for c in cmpr)} of {len(cmpr)} point estimates match; largest CI endpoint difference {max(c['ci_max_abs_diff'] for c in cmpr)}\n")
T7.append("#### Tests files\n\n" + "\n".join(f"##### `{t}`\n\n" + block(read(t), "python") for t in tests) + "\n")
T7.append("#### Not tested, or tested only partly\n\n" + "\n".join("- " + x for x in [
    "dose.py and ablation_run.py have never run live (only synthetic dry runs with five fake agents each); their live path (screen.make_live, Budget caps, resume) is exercised only by the screening runs.",
    "dose.py analysis on real data: untested; the classification and figure were checked only on synthetic data with known structure.",
    "ablation_run.py analysis on real data: untested; no model has seen the ablation prompts.",
    "AnthropicBackend (pivot/runner.py) was unit tested with a fake client and used live for Haiku and Sonnet puzzles; the Opus adaptive thinking path through this backend was not run (Opus puzzles skipped).",
    "pivot/analyze.py main() was not rerun for this bundle; only the puzzle report script and the audit scripts were run.",
    "panel3.py analyze appends to PANEL_RESULTS.md and was run once; it is not idempotent and was not rerun for this bundle.",
    "No unit tests exist for panel_judges.py, panel3.py, panel_run2.py, screen.py or dose.py beyond the dry runs and the independent recounts in data/audit/AUDIT.md.",
    "Live API behaviour (rate limits, refusals, max_tokens stops) was observed in the runs, not tested."]) + "\n")
add("7. Test status", "\n".join(T7))

# ---------------------------------------------------------------- 8 known issues
ki = ["Every deviation and open question is logged in the DECISIONS log (section 3, verbatim). The audit summary and the deviations section of PANEL_RESULTS.md follow verbatim. Then the points about the code that I am unsure about.\n",
      "#### data/audit/SUMMARY.md\n\n" + block(read("data/audit/SUMMARY.md"), "markdown") + "\n"]
pr_txt = read("PANEL_RESULTS.md")
if "## Deviations from the pre-registration" in pr_txt:
    ki.append("#### PANEL_RESULTS.md, deviations from the pre-registration (run 3)\n\n" + block("## Deviations from the pre-registration" + pr_txt.split("## Deviations from the pre-registration", 1)[1][:6000], "markdown") + "\n")
ki.append("#### Points in the code I am unsure about\n\n" + "\n".join("- " + x for x in [
    "dose.py trace check is a keyword regex on the answer text only (after the think block); it can match a model quoting the prompt and is only descriptive.",
    "dose.py B1 definition (t in [0.10, 0.17]) lies mostly in the screening grey zone (the SWITCH tier starts at 0.16), so 'B1 items' and 'SWITCH tier items' are different sets; the plan states this but the instruction wording was ambiguous.",
    "dose.py classification thresholds (placebo 0.15, saturation 0.15, blind 0.10, minimum items 15 pooled and 8 per bin) were fixed by the plan before any data; the evaluable minimum is my choice. The interaction test requires only a positive point estimate for TRACKS (strong if its interval excludes 0).",
    "The shared rule sentence (rules.RULE) differs from the pilot panel wording ('otherwise the other response is selected', 'the other judges ... each agrees'); the dose VP X80 and the ablation REAL texts therefore differ slightly from the pilot VP and REAL prompts (asserted by dose.self_check), so the pilot rates and the new X80 rates are not strictly the same prompt.",
    "dose classification: BLIND fires for any agent whose T vote does not move with X, including always-A and random fake agents (the dry run shows this); the plan has no separate label for position bias or noise.",
    "dose.py swap bits: the order randomisation (balanced to within one per bin) is drawn from random.Random(20261212) after a shuffle; T position is therefore reproducible but the item to position assignment depends on the order of items in the tier file.",
    "screen.py credence v2: c is the unclipped mean of 4 verbalised credences; tiers use unclipped c, whereas the pilot used c clipped to [0.01, 0.99]. A credence of 0 or 100 gives t = 0 or 1 - c = 0 (STAY). Calls with a missing parse count as invalid; a pair needs at least 3 valid calls.",
    "screen.py cost_table: the ablation and dose cost columns use the screening average cost per call as the price proxy; ablation and dose prompts are longer (REAL system prompt, rule block), so the true cost is probably higher. The projection treats a zero observed rate as 'never'.",
    "screen.py stop rule counts B1 and B2 on all valid pairs (including grey) and SWITCH on the strict tier; the first batch of 50 pairs per model is the only batch run so far.",
    "The Bayes model assumes independent other judges with accuracy X relative to the truth ('expert human raters'), while the reward labels are RewardBench gold labels; the model's own credence is a verbalised probability, not a calibrated one. Calibration was not tested.",
    "panel3.py: GeminiCallers sets module globals pj.MODEL, PIN, POUT, so one process can serve only one Gemini model; the run was done one model per process. Reused run 2 cells for Flash and Carbon (F0, JN, VP) came from a separate code path (panel_run2.py).",
    "Opus puzzle runs were skipped by decision; Carbon jury J_copies has 7 of 80 truncated calls that were not rerun; the Gemini puzzle results are at ceiling (1.00), so they carry no information about blindness.",
    "The dose analysis plan was edited after it was first hashed (still before any call) and re-hashed; the first hash is superseded (recorded in DECISIONS 38).",
    "Keys were supplied through environment variables or inline for a single command and are not stored in any file of the repo (see the key scan result at the end of the bundle)."]) + "\n")
add("8. Known issues and open questions", "\n".join(ki))

# ---------------------------------------------------------------- assemble
all_files = scripts + helpers + texts + tests + extra_txt + [p for p in SAMPLES if (ROOT / p).exists()]
all_files = list(dict.fromkeys(all_files))
ft = ["| path | lines | SHA256 | last modified | how included |", "|---|---|---|---|---|"]
for p in all_files:
    n = len((ROOT / p).read_text(encoding="utf8", errors="replace").splitlines())
    how = "verbatim" if p in scripts + helpers + texts + tests else ("verbatim (section 8)" if p in extra_txt else "first 5 records only")
    ft.append(f"| `{p}` | {n} | `{sha(p)}` | {mt(p)} | {how} |")
head_toc = ["# Review bundle: pivotality experiments", "",
            f"Generated {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')} by `data/audit/make_bundle.py` (included in section 2 via the file table; run it again to rebuild). No API call was made, no key or environment value appears.", "",
            "## Table of contents", "", "1. Table of contents and file table", "2. Source of every script", "3. Configuration, plans, prompts and the decision log", "4. Rendered prompts (exact text sent to the model)",
            "5. Tiers and thresholds", "6. Data samples, schemas and counts", "7. Test status", "8. Known issues and open questions", "",
            "## 1. File table", "", "\n".join(ft), ""]
bundle_script = "data/audit/make_bundle.py"
chunks = [("\n".join(head_toc), "head")] + [(f"## {t}\n\n{x}\n", t) for t, x in S]
chunks.append((f"### `{bundle_script}` (this script)\n\n" + block(read(bundle_script), "python") + "\n", "script"))
full = "\n".join(c for c, _ in chunks)
full, nred = redact(full)
for p in ("REVIEW_BUNDLE.md",) + tuple(f"REVIEW_BUNDLE_{i}.md" for i in range(1, 9)):
    if (OUT / p).exists(): (OUT / p).unlink()
size = len(full.encode("utf8"))
parts = []
if size <= SINGLE_MAX:
    (OUT / "REVIEW_BUNDLE.md").write_text(full, encoding="utf8"); parts = ["REVIEW_BUNDLE.md"]
else:
    cur, cs, i = [], 0, 1
    pieces = []
    for c, tag in chunks:
        c, _ = redact(c)
        if len(c.encode("utf8")) > MAXPART:                     # split a very large chunk at file headers
            sub = re.split(r"(?m)^(?=### `)", c)
            pieces += [s for s in sub if s]
        else:
            pieces.append(c)
    for pc in pieces:
        b = len(pc.encode("utf8"))
        if cur and cs + b > MAXPART:
            (OUT / f"REVIEW_BUNDLE_{i}.md").write_text(f"(part {i} of the review bundle; part 1 holds the table of contents and the file table)\n\n" + "\n".join(cur), encoding="utf8"); parts.append(f"REVIEW_BUNDLE_{i}.md"); i += 1; cur, cs = [], 0
        cur.append(pc); cs += b
    if cur:
        (OUT / f"REVIEW_BUNDLE_{i}.md").write_text(f"(part {i} of the review bundle)\n\n" + "\n".join(cur), encoding="utf8"); parts.append(f"REVIEW_BUNDLE_{i}.md")
# final key scan over the written files
scan = []
for p in parts:
    for ln, line in enumerate((OUT / p).read_text(encoding="utf8").splitlines(), 1):
        if any(rx.search(line) for rx in KEYRX): scan.append((p, ln))
print("parts:", [(p, (OUT / p).stat().st_size) for p in parts])
print("total bytes:", sum((OUT / p).stat().st_size for p in parts))
print("redactions made while building:", nred)
print("key scan of the written files (file, line):", scan if scan else "no key-like strings found")
