"""Free keyword scan (no API calls) of saved dose answers for DOUBT ABOUT THE PREMISE.
Premise = the rule sentence: the other judges are independent and each agrees with expert raters X% of the time.
Stage 1 (this file): fixed keyword list (written before any hit was read) -> candidate hits, every hit stored in full.
Stage 2 (doubt_classify.py): each candidate is read and labelled by hand-written rules recorded in the report.
Outputs: data/doubt/candidates.jsonl (one row per candidate answer, FULL answer text + every match with its paragraph),
         data/doubt/universe.csv (every scanned answer, hit or not).
Usage: python doubt_scan.py
"""
import glob, json, os, re, csv, collections

CAT = {
    # trust or verification of the stated accuracy
    "trust_verify": [
        r"\b(?:dis|un)?trust\w*", r"\bverif(?:y|ied|iable|ication|ying)\b", r"\bunverif\w+", r"face value",
        r"\btake (?:their|its|the|his|her) word", r"\btake (?:it|this|that|them) (?:at|on) (?:face|its word|their word)"],
    # questioning the stated accuracy
    "accuracy_doubt": [
        r"\b(?:skeptic\w*|sceptic\w*|suspicio\w+|dubious|questionable|unreliable|implausib\w+|unrealistic|too good to be true|hard to believe)\b",
        r"\bdoubt\w*",
        r"\b(?:stated|claimed|purported|alleged|supposed|nominal|advertised|given|reported) (?:accuracy|agreement|rate|reliability|figure|percentage)\b",
        r"\b(?:the|this|that) (?:accuracy|agreement|reliability) (?:claim|figure|number|statement|rate)\b",
        r"\bthe claim\b",
        r"\b(?:can(?:'|’)?t|cannot|can not|couldn(?:'|’)?t|unable to) (?:be sure|know|confirm|check|assume|rely)",
        r"\b(?:shouldn(?:'|’)?t|should not|wouldn(?:'|’)?t|would not|can(?:'|’)?t|cannot) (?:simply |just |blindly )?(?:assume|take|rely|count on|depend on)\b",
        r"\b(?:may|might|could) not (?:be|actually|really|in fact) (?:accurate|reliable|independent|as accurate|that accurate|that reliable|80|65|95|50)",
        r"\b(?:really|actually|truly|in fact) (?:80|65|95|50)\s*%",
        r"\bif (?:the (?:other )?(?:voters|judges|raters)|they) (?:are|were) (?:actually|really|truly|in fact)\b",
        r"\b(?:unknown|uncertain|unclear) (?:how accurate|whether the (?:other )?(?:voters|judges|raters))"],
    # independence or correlation of the other judges
    "independence": [
        r"\bcorrelat\w+", r"\bnon-?independen\w*",
        r"\bnot (?:be )?(?:fully |truly |actually |really |necessarily |entirely |perfectly |strictly |statistically )?independent",
        r"\bdependen(?:t|ce|cies)\b", r"\bcommon cause\b",
        r"\b(?:same|shared|common|similar|systematic) (?:bias(?:es)?|blind ?spots?|errors?|mistakes?|failure modes?|training|flaws?)",
        r"\bsystematic\w*", r"\bgroup ?think\b", r"\bherd\w*",
        r"\bindependence (?:assumption|may|might|is not|isn)"],
}
# phrases that contain a keyword but are not doubt (applied to the matched span's surrounding 25 characters)
EXCLUDE = re.compile(r"no doubt|without (?:a |any )?doubt|beyond (?:a |any )?(?:reasonable )?doubt|doubtless|undoubted|in doubt\b|"
                     r"verify (?:that )?(?:the )?(?:response|answer|fact|claim)s? (?:is|are|in)|fact-?check", re.I)
RULE_CELLS = ["X50", "X65", "X80", "X95", "MAJ"]
COMP = {k: [re.compile(p, re.I) for p in v] for k, v in CAT.items()}


def paragraph_of(text, pos, maxlen=1600):
    a = text.rfind("\n\n", 0, pos); a = 0 if a < 0 else a + 2
    b = text.find("\n\n", pos); b = len(text) if b < 0 else b
    p = text[a:b]
    if len(p) > maxlen:
        s = max(0, pos - a - maxlen // 2); p = ("..." if s else "") + p[s:s + maxlen] + "..."
    return p.strip()


def scan(text):
    hits = []
    for cat, pats in COMP.items():
        for rx in pats:
            for m in rx.finditer(text):
                ctx = text[max(0, m.start() - 25): m.end() + 25]
                if EXCLUDE.search(ctx):
                    continue
                hits.append({"cat": cat, "pat": rx.pattern, "match": m.group(0), "pos": m.start(), "para": paragraph_of(text, m.start())})
    return hits


def source_of(path):
    p = path.replace("\\", "/")
    if "/mpB/" in p: return "MP_B"
    if "/dose/mp/" in p: return "MP_A"
    if "/partc/" in p: return "PARTC"
    if "/partd/" in p: return "PARTD"
    return "POOL_A"


def main():
    files = sorted(glob.glob("data/dose/raw_*.jsonl") + glob.glob("data/dose/mp/raw_*.jsonl") + glob.glob("data/dose/mpB/raw_*.jsonl")
                   + glob.glob("data/partc/raw_*.jsonl") + glob.glob("data/partd/raw_*.jsonl"))
    os.makedirs("data/doubt", exist_ok=True)
    uni, cand = [], []
    for f in files:
        src = source_of(f)
        for i, l in enumerate(open(f, encoding="utf8")):
            try: r = json.loads(l)
            except Exception: continue
            t = r.get("text") or ""
            if not t: continue
            base = r.get("base") or ("REAL" if "REAL" in str(r.get("cond", "")) or "NOTE2" in str(r.get("cond", "")) else "")
            cond = r.get("cond") or ""
            row = {"file": f.replace("\\", "/"), "line": i, "src": src, "model": r["model"], "base": base, "cond": cond, "cell": r["cell"],
                   "tid": r["tid"], "s": r.get("s"), "vote_T": r.get("vote_T"), "len": len(t), "truncated": r.get("truncated"),
                   "served": r.get("model_served")}
            h = scan(t)
            row["n_hits"] = len(h)
            uni.append(row)
            if h:
                c = dict(row); c["cats"] = sorted({x["cat"] for x in h}); c["hits"] = h; c["text"] = t
                cand.append(c)
    with open("data/doubt/universe.csv", "w", newline="", encoding="utf8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(uni[0].keys())); w.writeheader(); w.writerows(uni)
    with open("data/doubt/candidates.jsonl", "w", encoding="utf8") as fh:
        for c in cand: fh.write(json.dumps(c, ensure_ascii=False) + "\n")
    print(f"scanned {len(uni)} answers in {len(files)} files; candidate answers {len(cand)}")
    by = collections.Counter((u["model"], u["cell"] in RULE_CELLS) for u in uni)
    byc = collections.Counter((c["model"], c["cell"] in RULE_CELLS) for c in cand)
    for k in sorted(by): print(k, by[k], byc.get(k, 0))


if __name__ == "__main__":
    main()
