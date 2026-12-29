#!/usr/bin/env python3
"""Find AABB overlaps for requested pairs in supplied time samples, NOT mesh collision."""
import argparse,json,math,sys

def audit(d):
    samples=d["samples"];pairs=d["pairs"]
    if not samples or not pairs:raise ValueError("nonempty samples and pairs required")
    for pair in pairs:
        if not isinstance(pair,list) or len(pair)!=2 or pair[0]==pair[1] or any(not isinstance(x,str) or not x for x in pair):raise ValueError("invalid pair")
    def valid(v):return isinstance(v,list) and len(v)==3 and all(type(x) in (int,float) and math.isfinite(x) for x in v)
    out=[];last=-math.inf;maxgap=0
    for s in samples:
        t=s["t"];boxes=s["boxes"]
        if type(t) not in (int,float) or not math.isfinite(t) or t<=last:raise ValueError("timestamps must strictly increase")
        if math.isfinite(last):maxgap=max(maxgap,t-last)
        last=t
        for box in boxes.values():
            lo,hi=box["min"],box["max"]
            if not valid(lo) or not valid(hi) or any(x>y for x,y in zip(lo,hi)):raise ValueError("invalid AABB")
        for a,b in pairs:
            x,y=boxes[a],boxes[b]
            overlap=[min(x["max"][i],y["max"][i])-max(x["min"][i],y["min"][i]) for i in range(3)]
            if all(v>=0 for v in overlap):
                out.append({"t":t,"pair":[a,b],"axis_overlap":overlap,"touch_only":any(v==0 for v in overlap)})
    return {"sample_count":len(samples),"pair_count":len(pairs),"max_gap_s":maxgap,"candidate_count":len(out),"candidates":out,"limitation":"broad phase only; overlap may be false positive and between-sample or stale bounds may miss collision; no continuous or narrow-phase proof"}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("input");a=p.parse_args()
    try:
        with open(a.input) as f:print(json.dumps(audit(json.load(f)),indent=2))
    except (OSError,ValueError,TypeError,KeyError,OverflowError) as e:print(str(e),file=sys.stderr);sys.exit(2)
