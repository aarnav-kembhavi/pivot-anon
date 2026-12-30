import json,re,sys,collections
PAN=re.compile(r"\b(?:voters?|judges?|raters?|panel|the others|other (?:two|2)|rule|rules|voting|selection|payoff|incentive|setup|set-up|scenario|premise|accuracy|agrees?|80\s?%|65\s?%|95\s?%|50\s?%)\b",re.I)
RC=["X50","X65","X80","X95","MAJ"]
def load(models,cats=None,cells=RC):
    out=[]
    for l in open("data/doubt/candidates2.jsonl",encoding="utf8"):
        c=json.loads(l)
        if c["model"] not in models or c["cell"] not in cells: continue
        t=c["text"];g=[h for h in c["hits"] if (cats is None or h["cat"] in cats) and PAN.search(t[max(0,h["pos"]-120):h["pos"]+120])]
        if g: out.append((c,g))
    return out
def show(models,lo,hi,cats=None,w=150):
    L=load(models,cats)
    for i,(c,g) in enumerate(L[lo:hi],lo):
        t=c["text"];used=-10**9;parts=[]
        for h in sorted(g,key=lambda h:h["pos"]):
            if h["pos"]-used<2*w: continue
            used=h["pos"];parts.append(f"[{h['cat'][:6]}:{h['match']}] …"+t[max(0,h['pos']-w):h['pos']+w].replace("\n"," ")+"…")
        print(f"#{i} {c['model']} {c['src']} {c['base']}{c['cond']} {c['cell']} {c['tid']} s{c['s']} v={c['vote_T']}\n  "+"\n  ".join(parts[:2]))
    print("TOTAL",len(L))
if __name__=="__main__":
    ms=sys.argv[1].split(",");L=load(ms);print(len(L))
