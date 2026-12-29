#!/usr/bin/env python3
"""Fingerprint a directory (regular files only). Does not prove provenance."""
import argparse, hashlib, json, sys
from pathlib import Path

def fingerprint(root):
    root=Path(root)
    if root.is_symlink() or not root.is_dir():
        raise ValueError("root must be a real directory")
    files={}
    for p in sorted(root.rglob("*")):
        if p.is_symlink():
            raise ValueError(f"symlink not permitted: {p.relative_to(root)}")
        if p.is_file():
            h=hashlib.sha256()
            before=p.stat()
            with p.open("rb") as f:
                for chunk in iter(lambda:f.read(1024*1024),b""):
                    h.update(chunk)
            after=p.stat()
            if (before.st_size,before.st_mtime_ns)!=(after.st_size,after.st_mtime_ns):
                raise ValueError(f"file changed during read: {p}")
            files[p.relative_to(root).as_posix()]={"bytes":after.st_size,"sha256":h.hexdigest()}
        elif not p.is_dir():
            raise ValueError(f"unsupported file: {p}")
    return files

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=("create","verify"))
    p.add_argument("root",type=Path)
    p.add_argument("manifest",type=Path)
    a=p.parse_args()
    try:
        if a.manifest.resolve().is_relative_to(a.root.resolve()):
            raise ValueError("manifest must be outside artifact root")
        files=fingerprint(a.root)
        if a.mode=="create":
            with a.manifest.open("x",encoding="utf8") as f:
                json.dump({"schema":1,"files":files},f,indent=2,sort_keys=True)
                f.write("\n")
            print(json.dumps({"files":len(files),"manifest":str(a.manifest)}))
            return 0
        data=json.loads(a.manifest.read_text())
        if data.get("schema")!=1 or not isinstance(data.get("files"),dict):
            raise ValueError("invalid manifest")
        expected=data["files"]
        result={"missing":sorted(expected.keys()-files.keys()),"extra":sorted(files.keys()-expected.keys()),
                "changed":sorted(k for k in files.keys()&expected.keys() if files[k]!=expected[k])}
        ok=not any(result.values())
        print(json.dumps({"integrity_match":ok,**result},indent=2))
        return 0 if ok else 1
    except (OSError,ValueError,TypeError) as e:
        print(f"error: {e}",file=sys.stderr);return 2

if __name__=="__main__":
    raise SystemExit(main())
