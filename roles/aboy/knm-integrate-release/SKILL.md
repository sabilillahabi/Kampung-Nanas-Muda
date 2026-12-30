---
name: knm-integrate-release
description: "Use when integrating independently made Three.js modules, packaging a reproducible deliverable, running acceptance gates and handing off a final candidate."
---

# Integrate reproducibly
1. Inventory received module and asset versions; verify all hashes; isolate incoming staging from master. Do not merge draft assets silently. Resolve naming, units, pivot and dependency contracts before import.
2. Use a non-destructive candidate branch/folder. Lock tested dependency versions and record installation/start commands; verify no personal paths, tokens, unavailable assets or nonportable runtime assumptions. Never claim a clean-room build without actually running it.
3. Run smoke: clean checkout/install or available equivalent, boot scene, first/mid/last frame, reset/replay, missing assets/errors. Test module interfaces before rendering full output.
4. Integrate one change at a time where feasible; compare baseline using same camera, time, seed and settings. Inspect actual render AND source/test logs; review output at delivery scale. Distinguish native render from upscaled delivery and unique frames from duplicates.
5. Ask technical and creative reviewers to inspect exact candidate. Maintain defect ledger, correction owner and retest record. Do not mark complete with missing required review.
6. Package source + dependency lock + asset/provenance manifest + run instructions + outputs + evidence + known limitations. Validate archive can be opened and expected paths exist; calculate hash. Be mindful of total storage and approval-by-transfer.
7. Submit candidate, not automatic publication. Explicitly report which tests were run on actual environment and which remain NOT TESTED.

## Release checklist
Scope/gate, version, clean run, exact render settings, hashes, code review, creative review, known defects, license status, rollback source, final decision owner.

Use shared risk-based QC and detached receipt: all release candidate claims name/version/hash; review actual candidate after material change, record adjacent retest and unresolved notes. Stage only authorized artifacts; contribution and version manifests refer to one canonical receipt, no recursive self-hash. Keep historical packages immutable. OS r5 + errata and alignment authorization are distinct from installing skills, merging later production work or phase activation; stop at candidate submission. Source: KNOWLEDGE_MANAGEMENT §§2–4, QC_FRAMEWORK §§5,8,11.
