#!/usr/bin/env python3
"""Validate assignment dependency graph and list ready tasks. Does not run tasks."""
import argparse,json,sys
from collections import deque

STATES={"PENDING","READY","IN_PROGRESS","BLOCKED","SUBMITTED","VERIFIED","COMPLETE"}
def validate(data):
    tasks=data.get("tasks")
    if not isinstance(tasks,list) or not tasks:
        raise ValueError("tasks must be a nonempty list")
    by={}
    for t in tasks:
        for k in ("id","owner","deliverable","acceptance"):
            if not isinstance(t.get(k),str) or not t[k].strip():
                raise ValueError(f"missing {k}: {t}")
        if t["id"] in by: raise ValueError(f"duplicate task: {t['id']}")
        if t.get("status","PENDING") not in STATES: raise ValueError(f"invalid status: {t['id']}")
        deps=t.get("depends_on",[])
        if not isinstance(deps,list) or any(not isinstance(d,str) for d in deps) or len(deps)!=len(set(deps)):
            raise ValueError(f"invalid depends_on: {t['id']}")
        if t.get("reviewer")==t["owner"]: raise ValueError(f"self-review: {t['id']}")
        by[t["id"]]=t
    indegree={k:len(v.get("depends_on",[])) for k,v in by.items()}
    followers={k:[] for k in by}
    for k,t in by.items():
        for d in t.get("depends_on",[]):
            if d not in by: raise ValueError(f"missing dependency {d} for {k}")
            followers[d].append(k)
    q=deque(k for k,d in indegree.items() if d==0)
    order=[]
    while q:
        k=q.popleft();order.append(k)
        for child in followers[k]:
            indegree[child]-=1
            if indegree[child]==0:q.append(child)
    if len(order)!=len(by): raise ValueError("dependency cycle")
    done={"VERIFIED","COMPLETE"}
    ready=[];waiting=[];inconsistent=[]
    for k in order:
        t=by[k];s=t.get("status","PENDING")
        unresolved=[d for d in t.get("depends_on",[]) if by[d].get("status","PENDING") not in done]
        if s in {"PENDING","READY"}:
            (waiting if unresolved else ready).append({"id":k,"unresolved":unresolved})
        if unresolved and s in {"READY","IN_PROGRESS","SUBMITTED","VERIFIED","COMPLETE"}:
            inconsistent.append({"id":k,"status":s,"unresolved":unresolved})
    return {"topological_order":order,"ready":ready,"waiting":waiting,"inconsistent_status":inconsistent}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("plan");a=p.parse_args()
    try:
        with open(a.plan) as f:result=validate(json.load(f))
        print(json.dumps(result,indent=2));sys.exit(1 if result["inconsistent_status"] else 0)
    except (OSError,ValueError,TypeError,AttributeError) as e: print(str(e),file=sys.stderr);sys.exit(2)
