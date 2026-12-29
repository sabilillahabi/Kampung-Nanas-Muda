#!/usr/bin/env python3
"""Summarize supplied frame-time samples after an explicit warmup (milliseconds)."""
import argparse,json,math,statistics,sys
def percentile(xs,p):
    a=sorted(xs);i=(len(a)-1)*p;k=int(i);return a[k]+(a[min(k+1,len(a)-1)]-a[k])*(i-k)
def summarize(d):
    xs=d["frame_ms"];w=d.get("warmup_count",0)
    if not isinstance(xs,list) or any(type(x) not in (float,int) or not math.isfinite(x) or x<=0 for x in xs):raise ValueError("positive finite frame_ms required")
    if type(w)!=int or not 0<=w<len(xs):raise ValueError("invalid warmup_count")
    ys=xs[w:];out={"sample_count":len(ys),"warmup_count":w,"mean_ms":statistics.mean(ys),"median_ms":statistics.median(ys),"p90_ms":percentile(ys,.9),"p95_ms":percentile(ys,.95),"max_ms":max(ys),"aggregate_rate_fps":1000/statistics.mean(ys),"limitation":"provided timing samples only; not encoded FPS, GPU profiler or uniqueness test"}
    if "target_fps" in d:
        fps=d["target_fps"]
        if type(fps) not in (int,float) or not math.isfinite(fps) or fps<=0:raise ValueError("invalid target_fps")
        limit=1000/fps;out.update({"target_fps":fps,"budget_ms":limit,"over_budget_count":sum(x>limit for x in ys)})
    return out
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("input");a=p.parse_args()
    try:
        with open(a.input) as f:print(json.dumps(summarize(json.load(f)),indent=2))
    except (OSError,ValueError,TypeError,KeyError,OverflowError) as e:print(str(e),file=sys.stderr);sys.exit(2)
