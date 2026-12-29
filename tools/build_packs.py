#!/usr/bin/env python3
"""Build reproducible draft role ZIPs and master source ZIP; no deployment."""
import argparse,hashlib,json,sys,zipfile
from pathlib import Path
from validate_library import ROOT,validate

def add(z,arc,content):
    i=zipfile.ZipInfo(arc,(2020,1,1,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED;i.external_attr=0o100644<<16
    z.writestr(i,content)
def files_below(p):
    for f in sorted(p.rglob("*")):
        if f.is_symlink():raise ValueError(f"symlink not permitted: {f}")
        if f.is_file() and "__pycache__" not in f.parts and f.suffix!=".pyc":yield f
def make(output,root=ROOT):
    root=Path(root).resolve();output=Path(output).resolve()
    check=validate(root)
    if check["errors"]:raise ValueError(check["errors"])
    m=json.loads((root/"manifest.json").read_text())
    if output==root or any(output.is_relative_to(root/d) for d in ("roles","shared-core","tools","docs","tests","benchmarks")):
        raise ValueError("choose a separate output directory")
    output.mkdir(parents=True,exist_ok=True);v=m["version"];entries={e["name"]:e for e in m["skills"]}
    targets=[output/f"knm-{r}-{v}.zip" for r in m["roles"]]+[output/f"knm-master-{v}.zip",output/f"knm-checksums-{v}.json"]
    if any(p.exists() for p in targets):raise ValueError("refusing to overwrite existing distribution; choose fresh output")
    reports=[]
    for role,specific in sorted(m["roles"].items()):
        path=output/f"knm-{role}-{v}.zip"
        with zipfile.ZipFile(path,"x") as z:
            names=m["shared"]+specific
            for n in sorted(names):
                src=root/entries[n]["path"]
                for f in files_below(src):add(z,f"{n}/{f.relative_to(src).as_posix()}",f.read_bytes())
            meta={"version":v,"role":role,"skills":names,"status":"draft-not-installed"}
            add(z,"PACK-MANIFEST.json",(json.dumps(meta,indent=2)+"\n").encode())
        reports.append(path)
    master=output/f"knm-master-{v}.zip"
    with zipfile.ZipFile(master,"x") as z:
        for d in ("shared-core","roles","docs","tools","tests","benchmarks"):
            for f in files_below(root/d):add(z,f.relative_to(root).as_posix(),f.read_bytes())
        for name in (".gitignore","README.md","manifest.json","CHANGELOG.md"):add(z,name,(root/name).read_bytes())
    reports.append(master)
    summary={}
    for p in reports:
        with zipfile.ZipFile(p) as z:
            if z.testzip() is not None:raise ValueError(f"invalid archive: {p}")
            members=len(z.namelist())
        summary[p.name]={"bytes":p.stat().st_size,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"members":members}
    with targets[-1].open("x") as f:json.dump({"version":v,"archives":summary},f,indent=2);f.write("\n")
    return summary

if __name__=="__main__":
    a=argparse.ArgumentParser(description=__doc__);a.add_argument("--output",required=True,type=Path)
    try:print(json.dumps(make(a.parse_args().output),indent=2))
    except (OSError,ValueError,TypeError,KeyError) as e:print(str(e),file=sys.stderr);sys.exit(2)
