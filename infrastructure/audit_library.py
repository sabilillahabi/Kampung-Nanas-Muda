#!/usr/bin/env python3
"""Audit portable skill metadata, resources, imports and trigger overlap.

Static evidence only. Does not execute skill scripts or prove Muse compatibility.
"""
import argparse
import ast
import itertools
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STOP = set("use when to for as an a the of and or in on from with by at this that knm skill three js".split())

def audit(root: Path) -> dict:
    root = root.resolve()
    data = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    errors, warnings, records = [], [], []
    descriptions = {}
    script_count = 0
    for skill in data["skills"]:
        name = skill["name"]
        rel = Path(skill["path"])
        directory = root / rel
        if rel.is_absolute() or ".." in rel.parts or not directory.resolve().is_relative_to(root):
            errors.append(f"{name}: invalid skill path")
            continue
        md = directory / "SKILL.md"
        if md.is_symlink() or not md.is_file():
            errors.append(f"{name}: missing/nonregular SKILL.md")
            continue
        text = md.read_text(encoding="utf-8")
        desc = re.search(r'^description: "([^"\n]+)"$', text, flags=re.M)
        if not desc:
            errors.append(f"{name}: missing quoted trigger description")
            continue
        normalized = " ".join(desc.group(1).lower().split())
        descriptions[name] = normalized
        scripts = sorted((directory / "scripts").rglob("*.py"))
        assets = sorted((directory / "assets").rglob("*")) if (directory / "assets").exists() else []
        imports = set()
        for s in scripts:
            script_count += 1
            if s.is_symlink():
                errors.append(f"{name}: script symlink {s.name}")
                continue
            try:
                tree = ast.parse(s.read_text(encoding="utf-8"), filename=s.name)
                compile(tree, s.name, "exec")
            except (SyntaxError, ValueError) as e:
                errors.append(f"{name}: invalid Python in {s.name}, line {getattr(e,'lineno',None)}")
                continue
            # This catches static imports only, not dynamic imports or runtime/tool permissions.
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    imports.update(alias.name.split(".")[0] for alias in node.names)
                elif isinstance(node, ast.ImportFrom):
                    if node.level:
                        errors.append(f"{name}: relative import needs explicit portability review in {s.name}")
                    elif node.module:
                        imports.add(node.module.split(".")[0])
        local_modules = {s.stem for s in scripts}
        external = sorted(imports - sys.stdlib_module_names - local_modules)
        if external:
            errors.append(f"{name}: external/unresolved static imports: {', '.join(external)}")
        # File-shaped script/asset references must be portable and live inside the skill.
        # Avoid interpreting prose such as 'missing assets/errors' as a path.
        for resource in re.findall(r'\b(?:scripts|assets)/(?:[a-zA-Z0-9_-]+/)*[a-zA-Z0-9_-]+(?:\.[a-zA-Z0-9_-]+)+', text):
            resource = resource.rstrip(".,")
            path = directory / resource
            if ".." in Path(resource).parts or not path.resolve().is_relative_to(directory.resolve()) or not path.exists():
                errors.append(f"{name}: unresolved resource {resource}")
        records.append({"name": name, "role": skill["role"], "lines": len(text.splitlines()),
                        "words": len(text.split()), "scripts": len(scripts),
                        "assets": sum(p.is_file() for p in assets), "static_imports": sorted(imports),
                        "external_imports": external})
    overlap = []
    for (a, desc_a), (b, desc_b) in itertools.combinations(descriptions.items(), 2):
        if desc_a == desc_b:
            errors.append(f"duplicate trigger descriptions: {a}, {b}")
            continue
        aa = set(re.findall(r"[a-z0-9]+", desc_a)) - STOP
        bb = set(re.findall(r"[a-z0-9]+", desc_b)) - STOP
        similarity = len(aa & bb) / len(aa | bb) if aa | bb else 0
        if similarity >= 0.45:
            overlap.append({"skills": [a, b], "jaccard": round(similarity, 3)})
    if overlap:
        warnings.append("Lexical overlap candidates require human trigger review; similarity is not a conflict verdict.")
    return {"skills_audited": len(records), "python_scripts": script_count, "records": records,
            "potential_trigger_overlap": overlap, "errors": errors, "warnings": warnings,
            "not_tested": ["Muse import and activation", "old 52-skill inventory conflicts",
                           "semantic instruction conflicts and permission compatibility",
                           "runtime dynamic dependencies", "production asset quality"]}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()
    try:
        result = audit(args.root)
        output = {k:v for k,v in result.items() if k!="records"} if args.summary else result
        print(json.dumps(output, indent=2))
        return bool(result["errors"])
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"catalog audit error: {exc}", file=sys.stderr); return 2

if __name__ == "__main__":
    raise SystemExit(main())
