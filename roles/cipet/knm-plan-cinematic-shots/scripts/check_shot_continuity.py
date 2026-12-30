#!/usr/bin/env python3
"""Plan-level check for contiguous shot frames, prop boundary states and hand events.

Use a single-holder-per-prop ledger with one prop per hand; more complex contact
patterns require a separate review. Screen direction is an endpoint projection
on the supplied fixed screen-right basis, not a moving-camera render test.
"""
import argparse
import json
import math
from pathlib import Path
import sys


def integer(value, label):
    if type(value) is not int:
        raise ValueError(f"{label}: integer required")
    return value


def number(value, label):
    if isinstance(value, bool) or not isinstance(value, (int,float)) or not math.isfinite(value):
        raise ValueError(f"{label}: finite number required")
    return float(value)


def vector(value, label):
    if not isinstance(value,list) or len(value)!=3:
        raise ValueError(f"{label}: xyz required")
    return tuple(number(v,label) for v in value)


def ids(values,label):
    if not isinstance(values,list) or not values or any(not isinstance(v,str) or not v.strip() for v in values):
        raise ValueError(f"{label}: nonempty IDs required")
    if len(values)!=len(set(values)):
        raise ValueError(f"{label}: duplicate IDs")
    return set(values)


def holder(value,actors):
    if value is None:
        return None
    if not isinstance(value,dict) or set(value)!={"actor","hand"} or value["actor"] not in actors or value["hand"] not in {"L","R"}:
        raise ValueError("holder must be null or a known actor with L/R hand")
    return (value["actor"],value["hand"])


def states(values, props, actors):
    if not isinstance(values,dict) or set(values)!=props:
        raise ValueError("shot states must cover the same exact prop inventory")
    result={}
    for key,state in values.items():
        result[key] = (vector(state["position"],key),holder(state["holder"],actors))
    return result


def occupied(holders):
    present=[h for h in holders if h is not None]
    return len(present)!=len(set(present))


def check(data):
    fps=integer(data["fps"],"fps")
    total=integer(data["total_frames"],"total_frames")
    tol=number(data["position_tolerance"],"position_tolerance")
    if fps<=0 or total<=0 or tol<0:
        raise ValueError("invalid fps/frame count/tolerance")
    actors,props=ids(data["actors"],"actors"),ids(data["props"],"props")
    shots=data["shots"]
    if not isinstance(shots,list) or not shots:
        raise ValueError("shots required")
    ids([s["id"] for s in shots],"shots")
    findings,unchecked=[],[]
    expected_start=0
    previous=None
    directions=0
    for shot in shots:
        sid=shot["id"]
        start=integer(shot["start_frame"],"start_frame")
        end=integer(shot["end_frame"],"end_frame")
        if start<0 or end<=start:
            raise ValueError(f"{sid}: use positive half-open frame range")
        if start!=expected_start:
            findings.append(f"{sid}: shot gap or overlap (expected {expected_start}, got {start})")
        expected_start=end
        before=states(shot["before"],props,actors)
        after=states(shot["after"],props,actors)
        if previous is not None:
            for prop in sorted(props):
                bp,bh=before[prop]
                pp,ph=previous[prop]
                if math.dist(bp,pp)>tol or bh!=ph:
                    findings.append(f"{sid}/{prop}: cut state mismatch")
        previous=after
        current={p:v[1] for p,v in before.items()}
        if occupied(current.values()):
            findings.append(f"{sid}: incompatible simultaneous hand ownership at start")
        events=shot["events"]
        if not isinstance(events,list):
            raise ValueError(f"{sid}: events list required")
        last_frame=start
        seen=set()
        for event in events:
            prop=event["prop"]
            frame=integer(event["frame"],"event frame")
            if prop not in props or frame<start or frame>=end or frame<last_frame or (prop,frame) in seen:
                raise ValueError(f"{sid}: unknown prop, unordered, repeated or out-of-range event")
            seen.add((prop,frame))
            last_frame=frame
            old,new=holder(event["from"],actors),holder(event["to"],actors)
            if current[prop]!=old:
                findings.append(f"{sid}/{prop}@{frame}: hand event starts from wrong holder")
            if old==new:
                findings.append(f"{sid}/{prop}@{frame}: no ownership transition")
            current[prop]=new
            if occupied(current.values()):
                findings.append(f"{sid}@{frame}: incompatible simultaneous hand ownership")
        for prop in sorted(props):
            if current[prop]!=after[prop][1]:
                findings.append(f"{sid}/{prop}: ownership changed without a matching event")
        motion=shot["screen_motion"]
        if not isinstance(motion,dict) or set(motion)!=props:
            raise ValueError(f"{sid}: explicit screen_motion required for all props")
        right=shot["screen_right_world"]
        if right is not None:
            right=vector(right,"screen_right_world")
            if not math.isclose(math.hypot(*right),1,rel_tol=1e-6,abs_tol=1e-6):
                raise ValueError(f"{sid}: screen right must be a unit vector")
        for prop in sorted(props):
            claimed=motion[prop]
            if claimed=="NOT TESTED":
                unchecked.append(f"{sid}/{prop}: direction not tested")
                continue
            if claimed not in {"left","right","still"} or right is None:
                raise ValueError(f"{sid}/{prop}: claimed direction requires a fixed basis")
            a,b=before[prop][0],after[prop][0]
            projected=sum((b[i]-a[i])*right[i] for i in range(3))
            if not math.isfinite(projected):
                raise ValueError("nonfinite projection")
            observed="right" if projected>tol else "left" if projected<-tol else "still"
            directions+=1
            if observed!=claimed:
                findings.append(f"{sid}/{prop}: projected endpoint direction {observed}, claimed {claimed}")
    if expected_start!=total:
        findings.append(f"shot range ends at {expected_start}, declared total {total}")
    return {"status":"FINDINGS" if findings else "CHECKS_MATCH_WITH_UNTESTED" if unchecked else "CHECKS_MATCH",
            "fps":fps,"duration_frames":total,"shots":len(shots),"direction_checks":directions,
            "findings":findings,"unchecked_direction":unchecked,
            "not_tested":["source/world-truth authenticity","reach/grip geometry and actor movement",
                          "camera motion, axis/occlusion, playback and readability","unchecked fallback variants","production acceptance"]}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input",type=Path)
    args=parser.parse_args()
    try:
        result=check(json.loads(args.input.read_text(encoding="utf-8")))
        print(json.dumps(result,indent=2,allow_nan=False))
        return 1 if result["findings"] else 0
    except (ValueError,TypeError,KeyError,OSError,OverflowError) as exc:
        print(json.dumps({"error":str(exc)}),file=sys.stderr)
        return 2


if __name__=="__main__":
    raise SystemExit(main())
