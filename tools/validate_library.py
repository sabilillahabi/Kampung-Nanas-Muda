#!/usr/bin/env python3
"""Check portable draft library structure without installing skills."""
import json, re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ROLES={"aboy","butet","juned","cipet","opet","alek","agoy","belek"}

def validate(root=ROOT):
    root=Path(root);m=json.loads((root/"manifest.json").read_text())
    errors=[];entries=m["skills"];seen=set();paths=set()
    if set(m["roles"])!=ROLES:errors.append("role set mismatch")
    if m.get("status")!="draft-not-installed":errors.append("manifest status must identify draft")
    expected_map={"shared":m["shared"],**m["roles"]}
    for e in entries:
        name=e["name"];role=e["role"];path=e["path"]
        if name in seen:errors.append(f"duplicate name: {name}")
        seen.add(name)
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",name) or len(name)>64:errors.append(f"invalid name: {name}")
        expected=f"{'shared-core' if role=='shared' else f'roles/{role}'}/{name}"
        if path!=expected or role not in expected_map:errors.append(f"unexpected path/role: {name}");continue
        if e["version"]!=m["version"] or e["status"]!="draft":errors.append(f"version/status mismatch: {name}")
        p=root/path/"SKILL.md";paths.add(p.relative_to(root).as_posix())
        if not p.is_file():errors.append(f"missing {p}");continue
        txt=p.read_text()
        mt=re.match(r'^---\nname: ([a-z0-9-]+)\ndescription: "([^"\n]+)"\n---\n(.*)$',txt,re.S)
        if not mt or mt.group(1)!=name or not mt.group(3).strip() or len(mt.group(2))>1024:errors.append(f"invalid frontmatter/body: {name}")
        if len(txt.splitlines())>500:errors.append(f"too many lines: {name}")
        for rr in re.findall(r'\b(?:scripts|assets)/[a-zA-Z0-9_-]+(?:\.[a-zA-Z0-9_-]+)+',txt):
            if not (p.parent/rr).is_file():errors.append(f"missing resource: {name}/{rr}")
        for child in p.parent.rglob("*"):
            if child.is_symlink():errors.append(f"symlink: {child}")
    actual={p.relative_to(root).as_posix() for p in root.rglob("SKILL.md")}
    if actual!=paths:errors.append(f"unregistered/missing skill paths: {sorted(actual^paths)}")
    for role,names in expected_map.items():
        if not names or len(names)!=len(set(names)) or set(names)!={e["name"] for e in entries if e["role"]==role}: errors.append(f"assignment mismatch: {role}")
    return {"skills":len(entries),"shared":len(m["shared"]),"roles":{k:len(v) for k,v in m["roles"].items()},"errors":errors}
if __name__=="__main__":
    try:
        r=validate();print(json.dumps(r,indent=2));sys.exit(1 if r["errors"] else 0)
    except (OSError,ValueError,TypeError,KeyError) as e:print(str(e),file=sys.stderr);sys.exit(2)
