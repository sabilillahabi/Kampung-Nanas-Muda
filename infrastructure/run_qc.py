#!/usr/bin/env python3
"""One read-only QC entry point for local review and GitHub Actions."""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def run(name,args):
    print(f"\n=== {name} ===",flush=True)
    subprocess.run([sys.executable,*args],cwd=ROOT,check=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base",help="full comparison-base commit SHA for local historical review")
    opts=parser.parse_args()
    if sys.version_info < (3,10):
        print("Python 3.10+ required",file=sys.stderr);return 2
    try:
        run("Baseline structure",["tools/validate_library.py"])
        run("Baseline tests",["-m","unittest","discover","-s","tests","-v"])
        run("Skill portability and trigger audit",["infrastructure/audit_library.py","--summary"])
        run("Public repository hygiene",["infrastructure/public_guard.py"])
        run("Version history guard",["infrastructure/check_history.py"]+(["--base",opts.base] if opts.base else []))
        run("Infrastructure regression tests",["-m","unittest","discover","-s","infrastructure/tests","-v"])
        with tempfile.TemporaryDirectory(prefix="knm-qc-") as output:
            run("Fresh packaging",["tools/build_packs.py","--output",str(Path(output)/"rebuilt")])
            run("Committed archive integrity and rebuilt parity",["infrastructure/verify_distribution.py","--rebuilt",str(Path(output)/"rebuilt"),"--summary"])
        print("\nQC pipeline completed: local checks passed. Muse installation and production approvals remain separate.",flush=True)
        return 0
    except subprocess.CalledProcessError as exc:
        print(f"QC stopped: subprocess failed ({exc.returncode}). No release or deployment performed.",file=sys.stderr)
        return 1

if __name__=="__main__":
    raise SystemExit(main())
