#!/usr/bin/env python3
"""Check declared world bounds and indexed topology of supplied character parts.

The caller supplies evaluated world-space vertices, not local positions, and a
deliberately welded index topology for any part requiring a closed shell.
This does not evaluate Three.js, render, skinning or deformation.
"""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import sys


def number(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{label}: expected finite number")
    return float(value)


def vec(value, label):
    if not isinstance(value, list) or len(value) != 3:
        raise ValueError(f"{label}: expected xyz list")
    return tuple(number(v, label) for v in value)


def bounds(points):
    return tuple(min(p[i] for p in points) for i in range(3)), tuple(max(p[i] for p in points) for i in range(3))


def check(data):
    if data["source_kind"] not in {"synthetic_fixture", "analytic_sketch", "exported_world_mesh"}:
        raise ValueError("unknown source_kind")
    for key in ("units", "evidence_ref"):
        if not isinstance(data[key], str) or not data[key].strip():
            raise ValueError(f"{key}: required")
    tol = number(data["position_tolerance"], "position_tolerance")
    area_tol = number(data["double_area_tolerance"], "double_area_tolerance")
    height = number(data["expected_height"], "expected_height")
    ground = number(data["ground_y"], "ground_y")
    if tol < 0 or area_tol < 0 or height <= 0:
        raise ValueError("invalid tolerance or expected height")
    if not isinstance(data["parts"], list) or not data["parts"]:
        raise ValueError("parts required")
    findings, records, all_points, seen = [], [], [], set()
    for part in data["parts"]:
        name = part["id"]
        if not isinstance(name, str) or not name.strip() or name in seen:
            raise ValueError("part ID must be stable and unique")
        seen.add(name)
        closure = part["closure"]
        if closure not in {"closed", "open"}:
            raise ValueError(f"{name}: specify closed or deliberately open")
        if not isinstance(part["positions"], list) or len(part["positions"]) < 3:
            raise ValueError(f"{name}: positions required")
        positions = [vec(v, name) for v in part["positions"]]
        all_points.extend(positions)
        mn, mx = bounds(positions)
        expected_min = vec(part["expected_min"], f"{name} expected_min")
        expected_max = vec(part["expected_max"], f"{name} expected_max")
        if any(a > b for a, b in zip(expected_min, expected_max)):
            raise ValueError(f"{name}: inverted expected bounds")
        if any(abs(a-b) > tol for a,b in zip(mn + mx, expected_min + expected_max)):
            findings.append(f"{name}: part bounds differ from specification")
        triangles = part["triangles"]
        if not isinstance(triangles, list) or not triangles:
            raise ValueError(f"{name}: indexed triangles required")
        edge_counts, directed = Counter(), Counter()
        used = set()
        degenerate = 0
        for tri in triangles:
            if (not isinstance(tri, list) or len(tri) != 3 or any(type(i) is not int or i < 0 or i >= len(positions) for i in tri)):
                raise ValueError(f"{name}: invalid triangle index")
            i,j,k = tri
            used.update(tri)
            a,b,c = (positions[t] for t in tri)
            u = [b[n]-a[n] for n in range(3)]
            v = [c[n]-a[n] for n in range(3)]
            cross = [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]]
            area2 = math.hypot(*cross)
            if not math.isfinite(area2):
                raise ValueError(f"{name}: nonfinite triangle area")
            if len(set(tri)) != 3 or area2 <= area_tol:
                degenerate += 1
            for x,y in ((i,j),(j,k),(k,i)):
                edge_counts[tuple(sorted((x,y)))] += 1
                directed[(x,y)] += 1
        boundary = sum(n == 1 for n in edge_counts.values())
        nonmanifold = sum(n > 2 for n in edge_counts.values())
        winding = sum(n == 2 and directed[(x,y)] != 1 for (x,y),n in edge_counts.items())
        if degenerate:
            findings.append(f"{name}: {degenerate} degenerate triangles")
        if len(used) != len(positions):
            findings.append(f"{name}: unused vertices distort or weaken bounds evidence")
        if nonmanifold or winding:
            findings.append(f"{name}: nonmanifold edges or inconsistent adjacent winding")
        if closure == "closed" and boundary:
            findings.append(f"{name}: required closed shell has {boundary} boundary edges")
        records.append({"id":name,"min":mn,"max":mx,"boundary_edges":boundary,
                        "nonmanifold_edges":nonmanifold,"inconsistent_winding_edges":winding,
                        "degenerate_triangles":degenerate,"closure":closure})
    mn, mx = bounds(all_points)
    if abs(mn[1] - ground) > tol:
        findings.append("character ground mismatch")
    if abs(mx[1] - mn[1] - height) > tol:
        findings.append("character height mismatch")
    return {"status":"FINDINGS" if findings else "CHECKS_MATCH",
            "source_kind":data["source_kind"],"evidence_ref":data["evidence_ref"],
            "units":data["units"],"min":mn,"max":mx,"height":mx[1]-mn[1],
            "parts":records,"findings":findings,
            "not_tested":["source authenticity/world-transform freshness","flat sole/support area",
                          "vertex-manifoldness/self-intersection/normal/UV/seam geometry","rig/socket/deformation",
                          "render, silhouette and production acceptance"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.input.read_text(encoding="utf-8")))
        print(json.dumps(result, indent=2, allow_nan=False))
        return 1 if result["findings"] else 0
    except (ValueError, TypeError, KeyError, OSError, OverflowError) as exc:
        print(json.dumps({"error":str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
