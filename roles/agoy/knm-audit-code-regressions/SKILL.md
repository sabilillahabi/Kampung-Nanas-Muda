---
name: knm-audit-code-regressions
description: "Use for independent Three.js code review, contracts, dependency audit, reproducibility and regression testing of an exact maker candidate."
---

# Independent code audit
1. Obtain actual file/commit and expected baseline. Verify hash and environment. Read brief and acceptance criteria; review changed files and dependent interfaces, not just maker summary. Separate code inspection from executed test.
2. Check dependency versions/lock, startup and asset paths; clean-run where possible. Scan for secrets, destructive behavior, unapproved network/network dependencies, unhandled errors and hardcoded local paths. Do not silently execute untrusted scripts.
3. Trace scene graph ownership, local/world transforms, matrix refresh order, resource disposal, shared material mutation, event listeners, reset/replay, clock and random seed. Check asynchronous loading and repeated start/stop.
4. Build small failing fixtures from defect hypotheses (null asset, empty scene, reset, incompatible version, transform/reparent). Test nominal and edge cases. Compare same baseline inputs; reproduce independently when safe.
5. Report defect with severity, exact file/line or function, steps/expected/actual, evidence, root-cause confidence, user impact, minimum correction and retest. Never edit maker code without scope.
6. Test candidate after correction; inspect unchanged adjacent behavior; do not downgrade severity because a render looks good. Block verdict if required artifact absent.

## Severity
Use canonical S1 blocker (crash/data corruption/directive violation), S2 major (main function wrong), S3 minor (support function/degradation; behavior/performance/portability issues require NEEDS REVISION), S4 note. Missing critical evidence is BLOCKED/NOT TESTED; preserve review Major/Medium/Minor labels. No unresolved Major in affected gate; final decisions remain Jepeng/Bil.

Classify track with maker/Commander per shared work-contract; same artifact name/version/hash + diff, actual observed results, not a maker self-verdict. Review glTF spec layer, KNM contract and actual runtime separately. Change to architecture, manifest/registry/rig/renderer, rights or standards requires Full Review. Use defect ID, exact location, severity, impact, owner, retest criterion and adjacent regression. Source: QC_FRAMEWORK §§1–5,8,11; TECHNICAL_STANDARDS §5.
