#!/usr/bin/env python3
"""Enforce immutable prior distribution version directories against an explicit base commit."""
import argparse
import json
import os
import re
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PACK_ROOT_FILES={".gitignore","README.md","manifest.json","CHANGELOG.md"}
PACK_ROOT_DIRS={"shared-core","roles","docs","tools","tests","benchmarks"}

def git(root,*args):
    return subprocess.run(["git","-C",str(root),*args],capture_output=True,check=True).stdout
def valid_ref(value):
    if not isinstance(value,str) or not re.fullmatch(r"[a-fA-F0-9]{40}|[a-fA-F0-9]{64}",value):
        raise ValueError("base must be an exact full commit SHA")
    return value
def check(root,base):
    root=Path(root).resolve()
    base=valid_ref(base)
    git(root,"cat-file","-e",f"{base}^{{commit}}")
    previous=json.loads(git(root,"show",f"{base}:manifest.json"))
    current=json.loads(git(root,"show","HEAD:manifest.json"))
    paths=[x.decode("utf-8") for x in git(root,"diff","--name-only","--no-renames","-z",base,"HEAD","--").split(b"\0") if x]
    # All archived version directories that already existed at base are immutable.
    old_files=[x.decode("utf-8") for x in git(root,"ls-tree","-r","--name-only","-z",base,"--","distribution/").split(b"\0") if x]
    existing_dirs={p.split("/")[1] for p in old_files if len(p.split("/"))>=3}
    findings=[]
    for path in paths:
        elements=path.split("/")
        if len(elements)>=3 and elements[0]=="distribution" and elements[1] in existing_dirs:
            findings.append(f"prior distribution directory is immutable: {path}")
    packaged=[p for p in paths if p in PACK_ROOT_FILES or p.split("/")[0] in PACK_ROOT_DIRS]
    previous_v=previous["version"];current_v=current["version"]
    if packaged and current_v==previous_v:
        findings.append("packaged source changed without a distinct manifest version")
    if current_v!=previous_v and f"v{current_v}" in existing_dirs:
        findings.append("new manifest version reuses a historical distribution directory")
    return {"base":base,"previous_version":previous_v,"current_version":current_v,
            "changed_packaged_paths":packaged,"protected_distribution_versions":sorted(existing_dirs),
            "findings":findings,"status":"FAIL" if findings else "PASS",
            "limitation":"compares committed HEAD against designated base; uncommitted working-tree changes and full semantic compatibility are not covered"}

def base_from_event(event_path,event_name):
    data=json.loads(Path(event_path).read_text())
    if event_name=="pull_request":
        return data["pull_request"]["base"]["sha"]
    if event_name=="push":
        return data.get("before")
    return None
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,default=ROOT)
    parser.add_argument("--base",help="full comparison-base SHA (e.g. approved baseline)")
    a=parser.parse_args()
    try:
        base=a.base
        if not base and os.environ.get("GITHUB_EVENT_PATH"):
            base=base_from_event(os.environ["GITHUB_EVENT_PATH"],os.environ.get("GITHUB_EVENT_NAME",""))
        if not base or set(base)=={"0"}:
            print(json.dumps({"status":"NOT TESTED","reason":"no explicit comparison base (e.g. first branch push or manual/local run)"}))
            return 0
        result=check(a.root,base)
        print(json.dumps(result,indent=2))
        return 1 if result["findings"] else 0
    except (OSError,ValueError,KeyError,TypeError,subprocess.CalledProcessError) as exc:
        print(f"history audit error: {exc}")
        return 2

if __name__=="__main__":
    raise SystemExit(main())
