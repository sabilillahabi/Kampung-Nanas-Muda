#!/usr/bin/env python3
"""Summarize world-space planted-contact motion from explicit sampled intervals."""
import argparse,json,math,statistics,sys

def finite(x):return type(x) in (int,float) and math.isfinite(x)
def percentile(xs,p):
    if not xs:return None
    a=sorted(xs);i=(len(a)-1)*p;k=int(i);return a[k]+(a[min(k+1,len(a)-1)]-a[k])*(i-k)
def audit(d):
    units=d.get("units")
    if not isinstance(units,str) or not units.strip():raise ValueError("units required")
    samples=d["samples"];contacts=d["contacts"]
    if len(samples)<2 or not contacts or len(set(contacts))!=len(contacts):raise ValueError("need at least 2 samples and unique contacts")
    times=[s["t"] for s in samples]
    if any(not finite(t) for t in times) or any(b<=a for a,b in zip(times,times[1:])):raise ValueError("timestamps must be finite, strictly increasing seconds")
    max_gap=d.get("max_gap_s")
    if not finite(max_gap) or max_gap<=0:raise ValueError("positive max_gap_s required")
    result={}
    for name in contacts:
        data=[]
        for s in samples:
            c=s["contacts"][name]
            if type(c["planted"])!=bool or not isinstance(c["position"],list) or len(c["position"])!=3 or any(not finite(x) for x in c["position"]):raise ValueError(f"invalid contact {name}")
            if c["planted"] and (not isinstance(c.get("interval"),str) or not c["interval"]):raise ValueError(f"planted contact needs interval ID: {name}")
            data.append(c)
        speeds=[];windows=[];gaps=0;start=None;end=None;path=0.0
        def finish():
            nonlocal start,end,path
            if start is not None:
                windows.append({"interval":data[start]["interval"],"start_s":times[start],"end_s":times[end],"pair_count":end-start,"path_length":path,
                                "endpoint_displacement":math.dist(data[start]["position"],data[end]["position"])})
            start=end=None;path=0.0
        for i,(a,b) in enumerate(zip(data,data[1:])):
            dt=times[i+1]-times[i]
            if a["planted"] and b["planted"] and a["interval"]==b["interval"]:
                if dt>max_gap:gaps+=1;finish();continue
                delta=math.dist(a["position"],b["position"])
                if not math.isfinite(delta/dt):raise ValueError("nonfinite speed")
                if start is None:start=i
                end=i+1;path+=delta;speeds.append(delta/dt)
            else:finish()
        finish()
        result[name]={"eligible_pairs":len(speeds),"excluded_large_gaps":gaps,"median_speed":statistics.median(speeds) if speeds else None,"p90_speed":percentile(speeds,.9),"max_speed":max(speeds) if speeds else None,"windows":windows}
    return {"distance_units":units,"speed_units":units+"/s","sample_count":len(samples),"actual_max_gap_s":max(b-a for a,b in zip(times,times[1:])),"declared_max_gap_s":max_gap,"contacts":result,"limitations":["explicit planted/interval labels required","pair displacement not continuous swept motion","not an acceptance verdict"]}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("input");a=p.parse_args()
    try:
        with open(a.input) as f:print(json.dumps(audit(json.load(f)),indent=2))
    except (OSError,ValueError,TypeError,KeyError,OverflowError) as e:print(str(e),file=sys.stderr);sys.exit(2)
