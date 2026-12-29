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
Blocker: no actual usable artifact or cannot verify critical path. Critical: corrupt output, data loss, failed core behavior, serious safety/security issue. Major: visible/functional failure requiring correction. Minor: localized non-blocking flaw. Proposal: untested improvement. Final acceptance authority remains founder.
