---
name: knm-research-technical-feasibility
description: "Use to investigate Three.js tooling and approaches, compare candidate methods, verify documentation and design minimal proof-of-concept experiments."
---

# Technical research that produces a decision
1. Start from a specific failure or requirement, exact environment, source version, desired observable behavior and resource ceiling. Identify unknowns, not just favorite technology.
2. Search official documentation, source repositories or credible papers for the pinned version. Inspect exact methods and licenses. Separate documented behavior, tested observation, reasoned inference and unverified claim. If no access, say so.
3. Compare 2–3 feasible approaches against quality, integration, complexity, portability, runtime/storage, failure modes and fit with Three.js-only production. Avoid replacing the engine to solve a component problem.
4. Define smallest experiment with representative fixture, competing baseline, one changed variable, required metrics, seed/conditions, expected failing condition and stopping threshold. Test before claiming feasibility; no expensive full render until narrow evidence.
5. Record reproducible commands, dependency versions, outputs, measured values/units and limitations. Negative results are useful; isolate causes and do not rerun unchanged method.
6. Recommend a next decision with adoption criteria, downside, fallback and estimated resource cost clearly labeled. If Phase is research-only, present test plan without unauthorized implementation.

## Research card
Question | exact source links/version/access date | alternatives | experiment | actual results | uncertainty | license | recommendation | validation required. Source a claim at the point of use; never invent citations.

A shared-asset library with separate runtimes → B-lite optional candidate at two real needs, evaluate only at three independent needs; C deferred. All PROPOSAL, no implementation authority. Specify first-asset contracts and schema before validator, provenance/license/version/date, renderer capability and fallback, spec validation + KNM authoring + actual runtime test. Evaluate migration/lock-in, maintenance, no paid dependency. Map claim to BENCHMARK_TRACEABILITY_MATRIX method/phase/owner/reviewer; all 13 current benchmark rows NOT TESTED. Source: CORE_ENGINE_FEASIBILITY §§4–7, TECHNICAL_STANDARDS §§4–7.
