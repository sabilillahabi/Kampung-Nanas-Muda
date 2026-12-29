---
name: knm-evidence-versioning
description: "Use for artifact verification, reproducible evidence, version manifests, regression baselines and reviewer handoffs."
---

# Evidence, versions and integrity
1. Freeze an input baseline and record immutable version/commit, file bytes and SHA-256. New version only for a material change; preserve previous versions and meaningful failures. Hash identifies bytes, not quality, ownership or approval.
2. Define reproducible test protocol: environment/version, runtime settings, inputs, seed, units, tolerance, sample coverage and expected result before running. Keep raw reports, commands, and traceable artifact IDs.
3. Distinguish observed raw evidence, computed metric, author report, inference, and hypothesis. Report NOT TESTED rather than inventing a result. A sampled zero is not proof outside samples.
4. Compare candidate and baseline under matching camera, scene, resolution, duration, timing and test settings. If settings differ, flag confounding rather than claiming improvement.
5. Send compact evidence manifest and defect ledger. A reviewer opens the artifact independently; screenshots do not prove motion; code does not establish final visual quality.

## Deterministic integrity tool
From this skill directory: `python scripts/manifest.py create <artifact-root> <manifest-outside-root.json>` followed by `python scripts/manifest.py verify <artifact-root> <manifest.json>`. The tool recursively fingerprints regular files, excludes symlinks by rejecting them, and reports missing/changed/extra files. It cannot establish provenance, correctness, or authenticity of the expected manifest. Keep expected manifest and artifacts in separate trusted handoffs.

## Evidence record
Artifact / version / hash / exact command / input / environment / seed / measured result and units / threshold / observed coverage / intended coverage / evidence path / verdict / limitation / retest.
