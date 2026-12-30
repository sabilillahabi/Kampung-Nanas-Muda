#!/usr/bin/env python3
"""Limited public-repository hygiene check; never print matched credential text.

Checks tracked files if a Git checkout is available. Otherwise scans the supplied
development copy. It is not a substitute for human privacy review or secret scanning.
"""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANNED_SUFFIXES = {".pem",".key",".p12",".pfx",".mp4",".mov",".blend",".glb",".fbx",".wav",".mp3"}
BANNED_DIRS = {".ssh","private","secrets","render-cache","credentials"}
MAX_TEXT_BYTES = 2 * 1024 * 1024
# Exact Founder-authorized public Phase 00 documents. Not a directory-wide exemption.
APPROVED_OS = {
    "operating-system/v1-approved/KNM_MASTER_OPERATING_SYSTEM_V1_r5.zip": (260883, "188609cc0703956fe02985e2b0e534a77034f51bfe376fe60d733eff0998fe95"),
    "operating-system/v1-approved/KNM-P00-AGOY-DELTA-QC-R5-v1.pdf": (85384, "7e6c758dbea9c692f98badab26314aa17a7854e0deef77472cfe9a334ef9c4d9"),
    "operating-system/v1-approved/KNM-P00-BELEK-TARGETED-DELTA-QC-R5-v1.pdf": (128943, "a3546c6d209f0acbd362074b856fa827344cccada06fbab4abc9bfa5dcbcf930"),
    "operating-system/v1-approved/KNM-P00-ERRATA-IQC005-006-R5-v1.pdf": (80426, "2acc004f7a047756c55778f099da635965dd17fde10d1a8297491040a02fa1c0"),
}
PATTERNS = {
    "github token shape": re.compile(rb"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})\b"),
    "private key header": re.compile(rb"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----"),
    "AWS access key shape": re.compile(rb"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"),
}
def file_paths(root):
    try:
        r=subprocess.run(["git","-C",str(root),"ls-files","-z"],check=True,capture_output=True)
        return [root/p.decode("utf-8") for p in r.stdout.split(b"\0") if p],"git-tracked"
    except (OSError,subprocess.CalledProcessError):
        return [p for p in root.rglob("*") if (p.is_file() or p.is_symlink()) and
                not any(x in {".git","__pycache__","dist",".pytest_cache"} for x in p.relative_to(root).parts)],"local-tree"
def scan(root=ROOT):
    root=Path(root).resolve()
    paths,mode=file_paths(root);issues=[];text_files=0
    for p in paths:
        rel=p.relative_to(root)
        name=rel.as_posix()
        if p.is_symlink() or not p.is_file() or not p.resolve().is_relative_to(root):
            issues.append({"path":name,"rule":"non-regular file or symlink"});continue
        lower=p.name.lower()
        # This repo is a public skill repository, not a store for internal assets.
        if (lower in {".env","id_rsa","id_ed25519","credentials.json","secrets.json"} or
            (lower.startswith(".env.") and lower!=".env.example") or p.suffix.lower() in BANNED_SUFFIXES or
            any(x.lower() in BANNED_DIRS for x in rel.parts[:-1])):
            issues.append({"path":name,"rule":"private/generated asset path or credential filename"});continue
        if name in APPROVED_OS:
            size,digest=APPROVED_OS[name]
            if p.stat().st_size != size or hashlib.sha256(p.read_bytes()).hexdigest() != digest:
                issues.append({"path":name,"rule":"approved OS artifact size/hash mismatch"})
            continue
        if p.suffix.lower()==".zip":
            if len(rel.parts)!=3 or rel.parts[0]!="distribution" or not rel.parts[1].startswith("v"):
                issues.append({"path":name,"rule":"archive outside versioned distribution"})
            # ZIP contents are separately verified against source by verify_distribution.py.
            continue
        if p.stat().st_size>MAX_TEXT_BYTES:
            issues.append({"path":name,"rule":"file exceeds public review text-size bound"});continue
        data=p.read_bytes()
        try:data.decode("utf-8")
        except UnicodeDecodeError:
            issues.append({"path":name,"rule":"non-UTF8 binary outside distribution"});continue
        text_files+=1
        for label,pattern in PATTERNS.items():
            for hit in pattern.finditer(data):
                line=data.count(b"\n",0,hit.start())+1
                issues.append({"path":name,"line":line,"rule":label})
    return {"scope":mode,"files_checked":len(paths),"text_files_checked":text_files,"findings":issues,
            "limitations":["pattern checks cannot detect every secret, PII, confidential document or encoded credential",
                           "human public-content/rights review required; no access to private Muse files"]}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--root",type=Path,default=ROOT)
    r=scan(p.parse_args().root);print(json.dumps(r,indent=2));raise SystemExit(1 if r["findings"] else 0)
