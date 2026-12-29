---
name: knm-orchestrate-production
description: "Use as KNM commander to convert directives into scoped tasks, dependency graphs, checkpoints, targeted delegation and consolidated delivery."
---

# Plan and coordinate deliverable work
1. Convert approved brief into a one-sentence outcome, phase/gate, constraints and artifacts. Reuse verified baseline; identify missing evidence and dependencies. Block only the affected tasks, not unrelated productive work.
2. Decompose by deliverable, not by conversation length. Assign one accountable owner and one distinct reviewer where possible. Research precedes architecture decisions; writer spec precedes asset/camera work; maker artifact precedes review; corrections precede retest/consolidation.
3. Build a DAG: task ID, owner, dependencies, expected deliverable, acceptance test, budget estimate, status, failure path. Run `python scripts/validate_plan.py plan.json` (schema in assets/plan-example.json). A valid DAG is not proof tasks are feasible.
4. Delegate only relevant specialists. Use one consolidated instruction to each owner; include exact version and stop condition. Start with independent ready tasks, then execute dependencies when receipts arrive. Keep checkpoints for asynchronous work and do not restart completed tasks.
5. Reconcile each claimed Done against actual delivery/evidence. Missing artifact, queued transfer and unresolved review are separate states. If commander cycle stops, record ready/waiting/blocked tasks and next message rather than asking everyone again.
6. Report conflicts using evidence and risk. Escalate only material scope changes, budget, final approval or unrecoverable blockers. Submit a single decision-ready summary plus manifest and known defects.

## Example
For character prototype: Butet builds silhouette and exported mesh; Opet researches deformable topology only if unresolved; Belek inspects multiview; Agoy measures geometry; corrections target findings; Aboy integrates after both receipts. Juned/Cipet need not run unless a story behavior is required.
