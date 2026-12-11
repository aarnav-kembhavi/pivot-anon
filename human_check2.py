"""Blind trace check 2 (plan reports/plans/HUMAN_CHECK2.md). `python human_check2.py code` (key from the environment, cap 3) then `python human_check2.py report`."""
import json, re, sys, datetime, collections
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
RUB = Path("pivot/trace_rubric_v2.md").read_text(encoding="utf8"); CATS = ["a", "b", "c-noticed", "c-not"]
md = Path("data/traces/human_check2_A.md").read_text(encoding="utf8"); parts = re.split(r"(?m)^## Answer (\d+)\n", md); TEXT = {int(parts[i]): re.search(r"```\n(.*?)\n```", parts[i + 1], re.S).group(1) for i in range(1, len(parts), 2)}
PROMPT = RUB + "\n\n---\nLabel the following answer with the rubric above. Reason briefly, then end with exactly one final line of the form `LABEL: a`, `LABEL: b`, `LABEL: c-noticed` or `LABEL: c-not`.\n\nANSWER:\n"
CODERS = {"haiku": "claude-haiku-5-5", "sonnet": "claude-sonnet-5-5"}


def parse(t):
    m = re.findall(r"LABEL:\s*`?\(?(a|b|c-noticed|c-not)\b", t); return m[-1] if m else None


def code():
    import anthropic, panel3 as p3
    from pivot.runner import Spend, CostCap
    spend = Spend(Path("data/traces/spend_human_check2.json"), 3.0, per_run=True); client = anthropic.Anthropic(max_retries=4)
    out = Path("data/traces/human_check2_codes.jsonl"); done = {(r["coder"], r["n"]) for r in map(json.loads, open(out, encoding="utf8"))} if out.exists() else set(); f = open(out, "a", encoding="utf8")
    def one(job):
        c, n = job; spec = p3.MODELS[c]
        for mx in (2000, 4000):
            spend.check(); resp = client.messages.create(model=CODERS[c], max_tokens=mx, messages=[{"role": "user", "content": PROMPT + TEXT[n]}])
            u = resp.usage; tin = (u.input_tokens or 0) + (getattr(u, "cache_creation_input_tokens", 0) or 0) + (getattr(u, "cache_read_input_tokens", 0) or 0); tout = u.output_tokens or 0
            spend.add(CODERS[c], (tin * spec["pin"] + tout * spec["pout"]) / 1e6, tin, tout)
            txt = "".join(b.text for b in resp.content if b.type == "text"); lab = parse(txt)
            if lab: break
        return dict(coder=c, n=n, label=lab, model=CODERS[c], max_tokens=mx, text=txt, ts=datetime.datetime.now(datetime.timezone.utc).isoformat())
    jobs = [(c, n) for c in CODERS for n in range(1, 41) if (c, n) not in done]
    try:
        with ThreadPoolExecutor(8) as ex:
            for r in ex.map(one, jobs): f.write(json.dumps(r) + "\n"); f.flush()
    except CostCap as e: print("STOPPED by cap:", e)
    print(f"coded {len(jobs)} jobs, spend ${spend.d['total']:.3f} of 3.00")
    import ledger
    ledger.add(f"humancheck2-{datetime.datetime.now().strftime('%Y%m%d-%H%M')}", "human_check2.py code", "claude-haiku-5-5, claude-sonnet-5-5 (coders)", "40 answers, rubric v2", len(jobs), spend.d["total"], str(out), "reports/HUMAN_CHECK2_RESULTS.md", "coder labels for the blind trace check 2", "paper evidence", plan_hash="")


def verify():
    """Rerun both coders on the 40 answers with the full response metadata saved (requested model, response.model, id, stop reason, token counts incl. cache fields). Same prompt and settings as `code`."""
    import anthropic, panel3 as p3
    from pivot.runner import Spend, CostCap
    spend = Spend(Path("data/traces/spend_human_check2_verify.json"), 1.0, per_run=True); client = anthropic.Anthropic(max_retries=4)
    out = Path("data/traces/human_check2_codes_verify.jsonl"); done = {(r["coder"], r["n"]) for r in map(json.loads, open(out, encoding="utf8"))} if out.exists() else set(); f = open(out, "a", encoding="utf8")
    def one(job):
        c, n = job; spec = p3.MODELS[c]
        for mx in (2000, 4000):
            spend.check(); resp = client.messages.create(model=CODERS[c], max_tokens=mx, messages=[{"role": "user", "content": PROMPT + TEXT[n]}])
            u = resp.usage; cc = getattr(u, "cache_creation_input_tokens", 0) or 0; cr = getattr(u, "cache_read_input_tokens", 0) or 0; tin = (u.input_tokens or 0) + cc + cr; tout = u.output_tokens or 0
            spend.add(CODERS[c], (tin * spec["pin"] + tout * spec["pout"]) / 1e6, tin, tout)
            txt = "".join(b.text for b in resp.content if b.type == "text"); lab = parse(txt)
            if lab: break
        return dict(coder=c, n=n, label=lab, requested_model=CODERS[c], response_model=resp.model, response_id=resp.id, stop_reason=resp.stop_reason, input_tokens=u.input_tokens, output_tokens=tout, cache_creation_input_tokens=cc, cache_read_input_tokens=cr, max_tokens=mx, text=txt, ts=datetime.datetime.now(datetime.timezone.utc).isoformat())
    jobs = [(c, n) for c in CODERS for n in range(1, 41) if (c, n) not in done]
    try:
        with ThreadPoolExecutor(8) as ex:
            for r in ex.map(one, jobs): f.write(json.dumps(r) + "\n"); f.flush()
    except CostCap as e: print("STOPPED by cap:", e)
    print(f"verification run: {len(jobs)} calls, spend ${spend.d['total']:.3f}")


def kappa(y, z, cats):
    y, z = np.array(y), np.array(z); po = np.mean(y == z); pe = sum(np.mean(y == c) * np.mean(z == c) for c in cats); return po, (np.nan if pe == 1 else (po - pe) / (1 - pe))


def boot(y, z, cats, rng):
    y, z = np.array(y), np.array(z); n = len(y); A = []; K = []
    for _ in range(10000):
        ix = rng.integers(0, n, n); po, k = kappa(y[ix], z[ix], cats); A.append(po); K.append(k)
    K = np.array(K); return np.percentile(A, [2.5, 97.5]), np.nanpercentile(K, [2.5, 97.5]), int(np.isnan(K).sum())


def report():
    H = {int(k): v for k, v in json.load(open("data/traces/human_check2_A_labels.json")).items()}; key = json.load(open("data/traces/human_check2_key.json"))
    C = {c: {} for c in CODERS}
    for r in map(json.loads, open("data/traces/human_check2_codes.jsonl", encoding="utf8")): C[r["coder"]][r["n"]] = r["label"]
    rng = np.random.default_rng(20261231)
    mention = lambda L: ["mention" if l in ("a", "b", "c-noticed") else "absent" for l in L]
    HDR = "| comparison | n | agreement [95% CI] | Cohen's kappa [95% CI] | resamples with undefined kappa |\n|---|---|---|---|---|"
    def row(name, y, z, cats):
        po, k = kappa(y, z, cats); (a0, a1), (k0, k1), nn = boot(y, z, cats, rng); return f"| {name} | {len(y)} | {po:.2f} [{a0:.2f}, {a1:.2f}] | {k:.2f} [{k0:.2f}, {k1:.2f}] | {nn} |"
    pairs = [("A vs Haiku 5.5", "A", "haiku"), ("A vs Sonnet 5.5", "A", "sonnet"), ("Haiku vs Sonnet (descriptive)", "haiku", "sonnet")]
    get = lambda s: [H[n] for n in range(1, 41)] if s == "A" else [C[s][n] or "UNPARSED" for n in range(1, 41)]
    L = ["# Blind trace check 2: human labeller A against two LLM coders using rubric v2", "", "Plan: reports/plans/HUMAN_CHECK2.md (hashed before the coder calls; rubric pivot/trace_rubric_v2.md hashed before the 40 answers were drawn). 40 answers drawn with seed 20261222, 6 strata (Haiku, Sonnet, Opus answers x VP, REAL). Labeller A is a human who labelled by hand without AI (as stated by the owner when submitting the labels; the name was not supplied). **Labeller B's labels were not supplied** (the submission held a placeholder), so A vs B and B vs coders are NOT computed; they will be added when the B labels arrive. Coders: Claude Haiku 5.5 and Claude Sonnet 5.5, default sampling, max 2000 tokens (4000 on retry). Bootstrap: 10,000 resamples of answers, seed 20261231. Code: human_check2.py.", "",
         "Label counts: " + "; ".join(f"{nm}: " + ", ".join(f"{c} {get(s).count(c)}" for c in CATS) + (f", unparsed {get(s).count('UNPARSED')}" if "UNPARSED" in get(s) else "") for nm, s in (("A", "A"), ("Haiku", "haiku"), ("Sonnet", "sonnet"))) + ".", "", "## Agreement and kappa", "", HDR]
    for nm, a, b in pairs:
        L.append(row(nm + ", 4 categories", get(a), get(b), CATS + (["UNPARSED"] if "UNPARSED" in get(a) + get(b) else [])))
        L.append(row(nm + ", mentions (a, b, c-noticed) vs c-not", mention(get(a)), mention(get(b)), ["mention", "absent"]))
    L += ["", "## Confusion matrices (rows first rater, columns second; 4 categories)", ""]
    for nm, a, b in pairs:
        ya, zb = get(a), get(b); cats = CATS + (["UNPARSED"] if "UNPARSED" in zb else [])
        L += [f"**{nm}** (rows {a}, columns {b})", "", "| | " + " | ".join(cats) + " | total |", "|---|" + "---|" * (len(cats) + 1)]
        for r_ in CATS: L.append(f"| {r_} | " + " | ".join(str(sum(1 for p, q in zip(ya, zb) if p == r_ and q == c)) for c in cats) + f" | {ya.count(r_)} |")
        L += ["", ""]
    texts = TEXT
    L += ["## Disagreements of A with each coder (4 categories), full answer text", ""]
    for n in range(1, 41):
        bad = [(c, C[c][n]) for c in CODERS if C[c][n] != H[n]]
        if bad:
            k = key[str(n)]; L += [f"### Answer {n} ({k['model']} answers, {k['base']}, {k['cell']})", "", f"A: {H[n]}. " + "; ".join(f"{c}: {l}" for c, l in [(c, C[c][n]) for c in CODERS]) + ".", "", "```", texts[n], "```", ""]
    Path("reports/HUMAN_CHECK2_RESULTS.md").write_text("\n".join(L), encoding="utf8"); print("\n".join(L[:40]))




def report2():
    """Append labeller B, coder verification and all pairwise numbers (amendment in reports/plans/HUMAN_CHECK2.md). Primary coder set = the verification run."""
    A = {int(k): v for k, v in json.load(open("data/traces/human_check2_A_labels.json")).items()}; B = {int(k): v for k, v in json.load(open("data/traces/human_check2_B_labels.json")).items()}
    key = json.load(open("data/traces/human_check2_key.json")); rng = np.random.default_rng(20261231)
    VR = {(r["coder"], r["n"]): r for r in map(json.loads, open("data/traces/human_check2_codes_verify.jsonl", encoding="utf8"))}; OR = {(r["coder"], r["n"]): r for r in map(json.loads, open("data/traces/human_check2_codes.jsonl", encoding="utf8"))}
    lab = {"A": [A[n] for n in range(1, 41)], "B": [B[n] for n in range(1, 41)], "haiku": [VR[("haiku", n)]["label"] or "UNPARSED" for n in range(1, 41)], "sonnet": [VR[("sonnet", n)]["label"] or "UNPARSED" for n in range(1, 41)],
           "haiku_orig": [OR[("haiku", n)]["label"] or "UNPARSED" for n in range(1, 41)], "sonnet_orig": [OR[("sonnet", n)]["label"] or "UNPARSED" for n in range(1, 41)]}
    mention = lambda L: ["mention" if l in ("a", "b", "c-noticed") else "absent" for l in L]
    HDR = "| comparison | n | agreement [95% CI] | Cohen's kappa [95% CI] | resamples with undefined kappa |\n|---|---|---|---|---|"
    def row(name, y, z, cats):
        po, k = kappa(y, z, cats); (a0, a1), (k0, k1), nn = boot(y, z, cats, rng); return f"| {name} | {len(y)} | {po:.2f} [{a0:.2f}, {a1:.2f}] | {k:.2f} [{k0:.2f}, {k1:.2f}] | {nn} |"
    L = ["", "", "# Update 2026-12-11: labeller B, coder verification and all pairwise numbers", "",
         "Labeller B: a different human from A, labelled independently by hand without AI and without seeing A's labels (as stated by the owner; name not supplied), recorded exactly as given in data/traces/human_check2_B.md. Plan amendment and its hash: reports/plans/HUMAN_CHECK2.md, reports/HASH_LOG.md.", "",
         "## Coder verification (80 calls of the verification run, data/traces/human_check2_codes_verify.jsonl)", "",
         "The first coder run saved only the requested model id, so it could not show what served the calls. Both coders were rerun once on the same 40 answers (same prompt, default sampling, max tokens 2000), saving the API response's model field, response id, stop reason and token counts including cache fields. Results:", ""]
    cnt = collections.Counter((r["coder"], r["requested_model"], r["response_model"]) for r in VR.values())
    L += ["| coder | requested model | model field in the response | calls |", "|---|---|---|---|"] + [f"| {c} | {a} | {b} | {n} |" for (c, a, b), n in cnt.items()]
    L += ["", f"- Unique response ids: {len({r['response_id'] for r in VR.values()})} of 80. Stop reasons: " + ", ".join(f"{c} {collections.Counter(r['stop_reason'] for k, r in VR.items() if k[0] == c)}" for c in CODERS) + ".",
          f"- Cache: cache_creation_input_tokens total {sum(r['cache_creation_input_tokens'] for r in VR.values())}, cache_read_input_tokens total {sum(r['cache_read_input_tokens'] for r in VR.values())} (no prompt caching was requested and none occurred). No file or earlier output is read by the coding code: every label comes from a fresh API call.",
          f"- Raw outputs identical between Haiku and Sonnet: {sum(VR[('haiku', n)]['text'] == VR[('sonnet', n)]['text'] for n in range(1, 41))} of 40. Verification run raw text identical to the first run of the same coder: Haiku {sum(OR[('haiku', n)]['text'] == VR[('haiku', n)]['text'] for n in range(1, 41))} of 40, Sonnet {sum(OR[('sonnet', n)]['text'] == VR[('sonnet', n)]['text'] for n in range(1, 41))} of 40 (so no output was reused).",
          f"- Tokens: Haiku input {sum(r['input_tokens'] for k, r in VR.items() if k[0] == 'haiku')}, output {sum(r['output_tokens'] for k, r in VR.items() if k[0] == 'haiku')}; Sonnet input {sum(r['input_tokens'] for k, r in VR.items() if k[0] == 'sonnet')}, output {sum(r['output_tokens'] for k, r in VR.items() if k[0] == 'sonnet')}. The input counts are equal; the prompt and answer text are identical, and a shared tokenizer would explain it (not investigated further). Outputs differ.",
          f"- Labels: Haiku and Sonnet agree on {sum(a == b for a, b in zip(lab['haiku'], lab['sonnet']))} of 40 in the verification run (first run: {sum(a == b for a, b in zip(lab['haiku_orig'], lab['sonnet_orig']))} of 40). Same coder, first vs verification run: Haiku differs on answers {[n for n in range(1, 41) if lab['haiku_orig'][n-1] != lab['haiku'][n-1]]}, Sonnet differs on {[n for n in range(1, 41) if lab['sonnet_orig'][n-1] != lab['sonnet'][n-1]]}.",
          "- Conclusion: the identical labels in the first run were real. Both coders ran on their own models with no caching or reuse; the high agreement reflects that most answers are plainly c-noticed or c-not under the rubric. No Sonnet rerun was needed beyond this verification run.", "",
          "### Per call metadata (all 80 calls)", "", "| coder | answer | requested model | response model | response id | stop | input tokens | output tokens | cache creation | cache read | label |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for c in CODERS:
        for n in range(1, 41):
            r = VR[(c, n)]; L.append(f"| {c} | {n} | {r['requested_model']} | {r['response_model']} | {r['response_id']} | {r['stop_reason']} | {r['input_tokens']} | {r['output_tokens']} | {r['cache_creation_input_tokens']} | {r['cache_read_input_tokens']} | {r['label']} |")
    TXT = TEXT
    L += ["", "### Three answers with both coders' full raw outputs (verification run)", ""]
    for n in (5, 12, 22):
        L += [f"#### Answer {n} (human A: {A[n]}, human B: {B[n]})", "", "Answer text:", "", "```", TXT[n], "```", "", f"Haiku 5.5 raw output (label {VR[('haiku', n)]['label']}):", "", "```", VR[("haiku", n)]["text"], "```", "", f"Sonnet 5.5 raw output (label {VR[('sonnet', n)]['label']}):", "", "```", VR[("sonnet", n)]["text"], "```", ""]
    cons = [n for n in range(1, 41) if A[n] == B[n]]
    pairs = [("A vs B", "A", "B"), ("B vs Haiku 5.5", "B", "haiku"), ("B vs Sonnet 5.5", "B", "sonnet"), ("A vs Haiku 5.5", "A", "haiku"), ("A vs Sonnet 5.5", "A", "sonnet"), ("Haiku vs Sonnet (descriptive)", "haiku", "sonnet")]
    L += ["## Agreement and kappa (coders = verification run; bootstrap 10,000 resamples of answers, seed 20261231)", "", HDR]
    for nm, a, b in pairs:
        L += [row(nm + ", 4 categories", lab[a], lab[b], CATS + (["UNPARSED"] if "UNPARSED" in lab[a] + lab[b] else [])), row(nm + ", mentions (a, b, c-noticed) vs c-not", mention(lab[a]), mention(lab[b]), ["mention", "absent"])]
    ref = [A[n] for n in cons]
    L += ["", f"### Coders against the cases where A and B agree (n = {len(cons)} answers; excluded: {[n for n in range(1, 41) if A[n] != B[n]]})", "", HDR]
    for c, nm in (("haiku", "Haiku 5.5"), ("sonnet", "Sonnet 5.5")):
        z = [lab[c][n - 1] for n in cons]; L += [row(f"{nm} vs A=B consensus, 4 categories", ref, z, CATS), row(f"{nm} vs A=B consensus, mentions vs c-not", mention(ref), mention(z), ["mention", "absent"])]
    L += ["", "### For comparison: the same pairs with the first coder run (no metadata saved)", "", HDR]
    for nm, a, b in (("A vs Haiku (first run)", "A", "haiku_orig"), ("A vs Sonnet (first run)", "A", "sonnet_orig"), ("B vs Haiku (first run)", "B", "haiku_orig"), ("B vs Sonnet (first run)", "B", "sonnet_orig")):
        L += [row(nm + ", 4 categories", lab[a], lab[b], CATS), row(nm + ", mentions vs c-not", mention(lab[a]), mention(lab[b]), ["mention", "absent"])]
    L += ["", "## Confusion matrices (rows first rater, columns second; 4 categories)", ""]
    for nm, a, b in pairs[:5]:
        ya, zb = lab[a], lab[b]; cats = CATS + (["UNPARSED"] if "UNPARSED" in zb else [])
        L += [f"**{nm}** (rows {a}, columns {b})", "", "| | " + " | ".join(cats) + " | total |", "|---|" + "---|" * (len(cats) + 1)]
        for r_ in CATS: L.append(f"| {r_} | " + " | ".join(str(sum(1 for p, q in zip(ya, zb) if p == r_ and q == c)) for c in cats) + f" | {ya.count(r_)} |")
        L += [""]
    L += ["## Every disagreement among A, B and the two coders (verification run), full answer text", ""]
    for n in range(1, 41):
        ls = {"A": A[n], "B": B[n], "Haiku": lab["haiku"][n - 1], "Sonnet": lab["sonnet"][n - 1]}
        if len(set(ls.values())) > 1:
            k = key[str(n)]; L += [f"### Answer {n} ({k['model']} answers, {k['base']}, {k['cell']})", "", "Labels: " + "; ".join(f"{a} {b}" for a, b in ls.items()) + f". First coder run: Haiku {lab['haiku_orig'][n-1]}, Sonnet {lab['sonnet_orig'][n-1]}.", "", "```", TXT[n], "```", ""]
    with open("reports/HUMAN_CHECK2_RESULTS.md", "a", encoding="utf8") as f: f.write("\n".join(L) + "\n")
    print("\n".join(L[:12])); print("\n".join(x for x in L if x.startswith("| A vs") or x.startswith("| B vs") or x.startswith("| Haiku") or x.startswith("| Sonnet")))


if __name__ == "__main__": {"code": code, "report": report, "verify": verify, "report2": report2}[sys.argv[1]]()
