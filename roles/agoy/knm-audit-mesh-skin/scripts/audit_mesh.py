#!/usr/bin/env python3
"""Inspect JSON triangle positions, indices and optional skin arrays. Diagnostic only."""
import argparse,json,math,sys

def finite(x): return isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x)
def vec(v,n): return isinstance(v,list) and len(v)==n and all(finite(x) for x in v)
def audit(d):
    pos=d["positions"]
    if not isinstance(pos,list) or not pos or any(not vec(v,3) for v in pos): raise ValueError("positions must be nonempty finite xyz triples")
    tol=d.get("area_tolerance",1e-12)
    wt=d.get("weight_tolerance",1e-5)
    if not finite(tol) or tol<0 or not finite(wt) or wt<0:raise ValueError("invalid tolerance")
    idx=d.get("indices",list(range(len(pos))))
    if not isinstance(idx,list) or len(idx)%3:raise ValueError("indices must have length divisible by three")
    invalid=[i for i,x in enumerate(idx) if type(x)!=int or not 0<=x<len(pos)]
    deg=[]
    if not invalid:
        for k in range(0,len(idx),3):
            a,b,c=(pos[idx[k+i]] for i in range(3))
            u=[b[i]-a[i] for i in range(3)];v=[c[i]-a[i] for i in range(3)]
            cross=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]
            area=math.hypot(*cross)/2
            if not math.isfinite(area):raise ValueError("nonfinite triangle area")
            if area<=tol:deg.append(k//3)
    box={"min":[min(v[i] for v in pos) for i in range(3)],"max":[max(v[i] for v in pos) for i in range(3)]}
    skin={"status":"NOT TESTED"}
    if "skin" in d:
        s=d["skin"];n=s["bone_count"];js=s["joints"];ws=s["weights"]
        if type(n)!=int or n<1 or len(js)!=len(pos) or len(ws)!=len(pos): raise ValueError("invalid skin array count or bone count")
        bad=[]
        for i,(j,w) in enumerate(zip(js,ws)):
            if not isinstance(j,list) or not isinstance(w,list) or len(j)!=len(w) or not w or any(type(k)!=int or not 0<=k<n for k in j) or any(not finite(x) or x<0 for x in w) or abs(sum(w)-1)>wt:bad.append(i)
        skin={"status":"FINDINGS" if bad else "no findings in provided arrays","invalid_vertices":bad,"weight_tolerance":wt}
    return {"vertices":len(pos),"triangle_slots":len(idx)//3,"invalid_index_slots":invalid,"degenerate_triangle_indices":deg if not invalid else None,"area_tolerance":tol,"bounds":box,"skin":skin,
            "limitations":["provided arrays only","no normal, UV, manifold, pose or visual quality audit"]}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("input");a=p.parse_args()
    try:
        with open(a.input) as f:r=audit(json.load(f))
        print(json.dumps(r,indent=2));sys.exit(1 if r["invalid_index_slots"] or r["degenerate_triangle_indices"] or r["skin"].get("invalid_vertices") else 0)
    except (OSError,ValueError,TypeError,KeyError,OverflowError) as e:print(str(e),file=sys.stderr);sys.exit(2)
