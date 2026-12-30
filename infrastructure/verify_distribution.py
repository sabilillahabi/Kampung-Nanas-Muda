#!/usr/bin/env python3
"""Verify versioned role/master ZIPs against source, manifest, and fresh rebuild.

Byte hashes identify the committed archives; rebuilt ZIPs are compared by uncompressed
member data because compression output can vary across Python/zlib versions.
"""
import argparse
import hashlib
import json
import re
import stat
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
MAX_MEMBERS = 2000
MAX_MEMBER_BYTES = 16 * 1024 * 1024
MAX_TOTAL_BYTES = 64 * 1024 * 1024

def sha(data):
    return hashlib.sha256(data).hexdigest()

def safe_entries(path):
    """Read regular canonical members without extracting, refusing unsafe ZIP paths."""
    out = {}
    with zipfile.ZipFile(path) as z:
        infos = z.infolist()
        if len(infos) > MAX_MEMBERS:
            raise ValueError(f"{path.name}: too many ZIP members")
        total = 0
        for info in infos:
            name = info.filename
            posix = PurePosixPath(name)
            mode = (info.external_attr >> 16) & 0xffff
            kind = stat.S_IFMT(mode)
            if (not name or info.is_dir() or "\\" in name or posix.is_absolute() or
                any(part in {".",".."} for part in name.split("/")) or
                name != posix.as_posix() or ":" in name or name in out or
                kind not in (0, stat.S_IFREG) or info.flag_bits & 1):
                raise ValueError(f"{path.name}: unsafe/duplicate member: {name!r}")
            if info.file_size > MAX_MEMBER_BYTES:
                raise ValueError(f"{path.name}: member exceeds local audit bound: {name}")
            total += info.file_size
            if total > MAX_TOTAL_BYTES:
                raise ValueError(f"{path.name}: expanded ZIP exceeds local audit bound")
            # ZipFile.read checks CRC. Never extract.
            out[name] = z.read(info)
            if len(out[name]) != info.file_size:
                raise ValueError(f"{path.name}: member size mismatch")
    return out

def source_files(directory):
    for p in sorted(directory.rglob("*")):
        if p.is_symlink():
            raise ValueError(f"unexpected source symlink: {p}")
        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc":
            yield p

def compare_contents(actual, expected, name, findings):
    for key in sorted(actual.keys() ^ expected.keys()):
        findings.append(f"{name}: {'unexpected' if key in actual else 'missing'} member {key}")
    for key in sorted(actual.keys() & expected.keys()):
        if actual[key] != expected[key]:
            findings.append(f"{name}: content mismatch {key}")

def verify(root=ROOT, distribution=None, rebuilt=None):
    root = Path(root).resolve()
    m = json.loads((root/"manifest.json").read_text(encoding="utf-8"))
    v = m["version"]
    if not isinstance(v,str) or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[a-z0-9.-]+)?",v) or ".." in v:
        raise ValueError("invalid distribution version")
    distribution = Path(distribution) if distribution else root/"distribution"/f"v{v}"
    receipt = json.loads((distribution/f"knm-checksums-{v}.json").read_text(encoding="utf-8"))
    expected_files = {f"knm-{role}-{v}.zip" for role in m["roles"]} | {f"knm-master-{v}.zip"}
    findings = []
    observed = {}
    if receipt.get("version") != v or set(receipt.get("archives",{})) != expected_files:
        findings.append("checksum manifest version/archive inventory mismatch")
    actual_f = {p.name for p in distribution.glob("*.zip")}
    if actual_f != expected_files:
        findings.append(f"unexpected/missing ZIP filenames: {sorted(actual_f^expected_files)}")
    skills = {e["name"]: e for e in m["skills"]}
    # Role packs: exact assigned skill folders + metadata, no cross-role leakage.
    task_packs = {}
    for role, specific in m["roles"].items():
        names = m["shared"] + specific
        expected = {}
        for name in names:
            path = root/skills[name]["path"]
            for p in source_files(path):
                expected[f"{name}/{p.relative_to(path).as_posix()}"] = p.read_bytes()
        expected["PACK-MANIFEST.json"] = (json.dumps({"version":v,"role":role,"skills":names,"status":"draft-not-installed"},indent=2)+"\n").encode()
        task_packs[f"knm-{role}-{v}.zip"] = expected
    master = {}
    # Match original builder's scope; infra is deliberately not part of the legacy skill ZIP.
    for sub in ("shared-core","roles","docs","tools","tests","benchmarks"):
        for p in source_files(root/sub):
            master[p.relative_to(root).as_posix()] = p.read_bytes()
    for filename in (".gitignore","README.md","manifest.json","CHANGELOG.md"):
        master[filename] = (root/filename).read_bytes()
    task_packs[f"knm-master-{v}.zip"] = master
    for name, expected in sorted(task_packs.items()):
        path = distribution/name
        if not path.is_file() or path.is_symlink():
            findings.append(f"{name}: missing or symlink"); continue
        if path.stat().st_size > MAX_TOTAL_BYTES:
            findings.append(f"{name}: exceeds local compressed archive audit bound"); continue
        original = path.read_bytes()
        meta = receipt.get("archives",{}).get(name,{})
        if meta.get("sha256") != sha(original) or meta.get("bytes") != len(original):
            findings.append(f"{name}: committed ZIP size/SHA-256 does not match receipt")
        try:
            actual = safe_entries(path)
            if meta.get("members") != len(actual):
                findings.append(f"{name}: member count does not match receipt")
            compare_contents(actual,expected,name,findings)
            if rebuilt is not None:
                freshly = safe_entries(Path(rebuilt)/name)
                compare_contents(freshly, actual, f"rebuilt {name}", findings)
            observed[name]={"bytes":len(original),"sha256":sha(original),"members":len(actual)}
        except (OSError,ValueError,zipfile.BadZipFile,RuntimeError) as exc:
            findings.append(f"{name}: {exc}")
    return {"version":v,"archives_expected":len(expected_files),"archives_inspected":len(observed),
            "rebuilt_content_compared":rebuilt is not None,"findings":findings,"archives":observed,
            "limits":"Integrity and source parity only; no Muse deployment, provenance or production QC claim."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,default=ROOT)
    parser.add_argument("--distribution",type=Path)
    parser.add_argument("--rebuilt",type=Path)
    parser.add_argument("--summary",action="store_true")
    a = parser.parse_args()
    try:
        r=verify(a.root,a.distribution,a.rebuilt)
        print(json.dumps({k:v for k,v in r.items() if k!="archives"} if a.summary else r,indent=2))
        return 1 if r["findings"] else 0
    except (OSError,ValueError,KeyError,TypeError,zipfile.BadZipFile) as exc:
        print(f"distribution audit error: {exc}");return 2

if __name__=="__main__":
    raise SystemExit(main())
