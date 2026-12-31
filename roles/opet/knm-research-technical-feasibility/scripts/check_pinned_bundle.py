#!/usr/bin/env python3
"""Compare a single skill's regular files to an independently trusted receipt.

Run this checker from a trusted copy outside the candidate. A matching receipt
does not authenticate its claimed commit or prove native discovery or execution.
"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys


def check(root, receipt, expected_commit):
    root=Path(root)
    if not re.fullmatch(r"[0-9a-f]{40}",expected_commit):
        raise ValueError("expected_commit must be a full lowercase commit SHA")
    if receipt["commit"]!=expected_commit:
        raise ValueError("receipt commit does not match the approved pin")
    if root.is_symlink() or not root.is_dir():
        raise ValueError("candidate must be a regular directory")
    expected=receipt["files"]
    if not isinstance(expected,dict) or "SKILL.md" not in expected:
        raise ValueError("receipt must bind SKILL.md and all resource files")
    for name, meta in expected.items():
        path=PurePosixPath(name)
        if (not name or path.is_absolute() or any(p in {"", ".", ".."} for p in name.split("/"))
                or path.as_posix()!=name or "\\" in name or ":" in name):
            raise ValueError("unsafe receipt path")
        if (type(meta["bytes"]) is not int or meta["bytes"]<0 or
                not re.fullmatch(r"[0-9a-f]{64}",meta["sha256"])):
            raise ValueError("invalid receipt size or SHA-256")
    observed={}
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root).as_posix()
        if p.is_symlink():
            raise ValueError(f"symlink not permitted: {rel}")
        if p.is_dir():
            continue
        if not p.is_file():
            raise ValueError(f"nonregular file: {rel}")
        digest=hashlib.sha256()
        size=0
        with p.open("rb") as f:
            for block in iter(lambda:f.read(65536),b""):
                size+=len(block)
                digest.update(block)
        observed[rel]={"bytes":size,"sha256":digest.hexdigest()}
    extra=sorted(observed.keys()-expected.keys())
    missing=sorted(expected.keys()-observed.keys())
    changed=sorted(k for k in observed.keys()&expected.keys() if observed[k]!=expected[k])
    return {"integrity_match":not(extra or missing or changed),"expected_commit":expected_commit,
            "files":len(observed),"extra":extra,"missing":missing,"changed":changed,
            "not_tested":["receipt authenticity and actual commit provenance","descriptor compatibility",
                          "native discovery/trigger/rollback","skill effectiveness and production"]}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate",type=Path)
    parser.add_argument("receipt",type=Path)
    parser.add_argument("expected_commit")
    args=parser.parse_args()
    try:
        if args.receipt.resolve().is_relative_to(args.candidate.resolve()):
            raise ValueError("receipt must remain outside candidate directory")
        result=check(args.candidate,json.loads(args.receipt.read_text(encoding="utf-8")),args.expected_commit)
        print(json.dumps(result,indent=2))
        return 0 if result["integrity_match"] else 1
    except (ValueError,TypeError,KeyError,OSError) as exc:
        print(json.dumps({"error":str(exc)}),file=sys.stderr)
        return 2


if __name__=="__main__":
    raise SystemExit(main())
