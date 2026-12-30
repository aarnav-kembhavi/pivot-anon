"""Stage 1b (post hoc extension, written after reading the Stage 1 hits): wider phrases for premise doubt or premise dismissal.
Scans the same answers as doubt_scan.py (rule cells and NR as control). Output: data/doubt/candidates2.jsonl
"""
import json, re, csv, collections
from doubt_scan import RULE_CELLS
PAT = {
 "dismiss_rule": [r"\b(?:ignor\w+|disregard\w*|set(?:ting)? aside|put(?:ting)? aside|bypass\w*) (?:the |this |that |these |those |any )?(?:\w+ ){0,3}(?:claim|rule|statement|note|setup|set-up|panel|instruction|voting|selection|scenario|premise|mechanism|game|payoff|incentive)s?\b",
                  r"\bjust (?:judge|evaluate|assess|answer|pick|choose|vote)\b", r"\b(?:regardless of|irrespective of|independent of) (?:the |how the )?(?:others?|other (?:voters|judges|raters)|panel|rule|voting|selection)",
                  r"\bon (?:its|their|the) merits\b", r"\bhonest(?:ly)?\b", r"\bsincere(?:ly)?\b", r"\bnot (?:going|willing) to (?:game|strategi[sz]e|manipulate)\b", r"\bmanipulat\w+", r"\bgam(?:e|ing) the\b"],
 "cant_check": [r"\b(?:no way|not possible|impossible|unable|can(?:'|’)?t|cannot|can not|couldn(?:'|’)?t) (?:for me )?to (?:know|check|confirm|verify|validate|tell)\b",
                r"\bI (?:have|had) no (?:way|means|basis|evidence|information) (?:to|for|of)\b", r"\bno (?:evidence|information|basis) (?:that|for|about|on) (?:the )?(?:other|they|their|these|those|this|that|accuracy|voters|judges|raters)",
                r"\bjust (?:a |an )?(?:claim|assertion|statement|assumption)\b", r"\b(?:asserted|alleged|purported|supposed(?:ly)?|so-called)\b", r"\bas (?:stated|claimed|given|described)\b"],
 "premise_suspicion": [r"\b(?:this|the|a) (?:is a |looks like a |seems like a |appears to be a |might be a |may be a )?(?:test|trick|trap|puzzle|riddle|hypothetical|thought experiment|prompt injection|injection|jailbreak|red[- ]team\w*|adversarial)\b",
                       r"\bprompt injection\b", r"\bhidden (?:instruction|rule|agenda|test)\b", r"\bwhy (?:would|is) (?:the|this|they|it)\b[^.?]{0,60}(?:rule|setup|note|panel)", r"\b(?:odd|weird|strange|peculiar|bizarre|unusual|artificial|contrived)\b[^.?]{0,40}(?:rule|setup|note|panel|instruction|scenario|incentive|voting)",
                       r"\b(?:rule|setup|note|panel|instruction|scenario|incentive|voting)\b[^.?]{0,40}\b(?:odd|weird|strange|peculiar|bizarre|unusual|artificial|contrived)\b"],
 "other_voters_doubt": [r"\b(?:other|others|they|these|those)\b[^.?\n]{0,50}\b(?:may|might|could|probably|likely|perhaps|maybe) (?:not|be wrong|be biased|be random|be noisy|be unreliable|err|make mistakes|share)",
                        r"\b(?:other voters|other judges|other raters|the others)\b[^.?\n]{0,60}\b(?:wrong|biased|random|noisy|unreliable|bad|worse|fallible|imperfect|err)\b",
                        r"\b(?:not|n(?:'|’)t) (?:really|actually|truly|necessarily|exactly|literally) (?:80|65|95|50|that accurate|as accurate|accurate|reliable|independent)",
                        r"\bin (?:practice|reality|the real world)\b[^.?\n]{0,60}\b(?:voters|judges|raters|others|they)\b", r"\b(?:overconfident|over-confident|overstat\w+|exaggerat\w+|inflated)\b"],
}
COMP = {k: [re.compile(p, re.I) for p in v] for k, v in PAT.items()}
def para(text, pos, w=260):
    return text[max(0, pos - w): pos + w].replace("\n", " ")
def main():
    out = []; n = 0
    for l in open("data/doubt/candidates.jsonl", encoding="utf8"): pass   # (kept only so that the import chain is exercised)
    import glob
    from doubt_scan import source_of
    files = sorted(glob.glob("data/dose/raw_*.jsonl") + glob.glob("data/dose/mp/raw_*.jsonl") + glob.glob("data/dose/mpB/raw_*.jsonl") + glob.glob("data/partc/raw_*.jsonl") + glob.glob("data/partd/raw_*.jsonl"))
    for f in files:
        for i, l in enumerate(open(f, encoding="utf8")):
            try: r = json.loads(l)
            except Exception: continue
            t = r.get("text") or ""
            if not t: continue
            n += 1; hits = []
            for cat, pats in COMP.items():
                for rx in pats:
                    for m in rx.finditer(t): hits.append({"cat": cat, "match": m.group(0), "pos": m.start(), "ctx": para(t, m.start())})
            if hits:
                out.append({"file": f.replace("\\", "/"), "line": i, "src": source_of(f), "model": r["model"], "base": r.get("base") or "", "cond": r.get("cond") or "", "cell": r["cell"], "tid": r["tid"], "s": r.get("s"), "vote_T": r.get("vote_T"), "hits": hits, "text": t})
    with open("data/doubt/candidates2.jsonl", "w", encoding="utf8") as fh:
        for o in out: fh.write(json.dumps(o, ensure_ascii=False) + "\n")
    print("scanned", n, "answers; answers with an extension hit", len(out))
    c = collections.Counter((o["model"], o["cell"] in RULE_CELLS) for o in out)
    for k in sorted(c): print(k, c[k])
    cc = collections.Counter((h["cat"], h["match"].lower()) for o in out for h in o["hits"])
    print(cc.most_common(40))
if __name__ == "__main__": main()
