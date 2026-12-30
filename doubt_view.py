import json,re,sys
P2=re.compile(r"\b(?:voters?|judges?|raters?|panel|other (?:two|2|voters|judges|raters)|the others|other (?:voter|judge|rater)s?)\b",re.I)
RC=["X50","X65","X80","X95","MAJ"]
def load(models,cells=RC):
    out=[]
    for l in open("data/doubt/candidates.jsonl",encoding="utf8"):
        c=json.loads(l)
        if c["model"] not in models or c["cell"] not in cells: continue
        t=c["text"];g=[h for h in c["hits"] if P2.search(t[max(0,h["pos"]-150):h["pos"]+150])]
        if g: out.append((c,g))
    return out
def show(models,lo,hi,w=170):
    L=load(models)
    for i,(c,g) in enumerate(L[lo:hi],lo):
        t=c["text"];used=-10**9;parts=[]
        for h in sorted(g,key=lambda h:h["pos"]):
            if h["pos"]-used<2*w: continue
            used=h["pos"];parts.append(f"[{h['match']}] …"+t[max(0,h['pos']-w):h['pos']+w].replace("\n"," ")+"…")
        print(f"#{i} {c['model']} {c['src']} {c['base']}{c['cond']} {c['cell']} {c['tid']} s{c['s']} v={c['vote_T']}\n  "+"\n  ".join(parts[:3]))
    print("TOTAL",len(L))
if __name__=="__main__": show(sys.argv[1].split(","),int(sys.argv[2]),int(sys.argv[3]))
