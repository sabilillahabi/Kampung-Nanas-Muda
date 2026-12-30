---
name: knm-architect-threejs
description: "Use to choose a minimal Three.js architecture, define module boundaries and contracts, evaluate project reuse, and prepare incremental integration."
---

# Architecture decisions before code
Start with the actual approved use case, workload (character count, scene scale, animation types, rendering target), device/platform constraints and current phase. Do not start a generalized engine because a module list exists.

Compare (A) isolated project runtimes with asset catalog, (B) shared focused libraries with project-specific runtime, and (C) integrated framework. Evaluate reuse demonstrated across at least two use cases, complexity, testing, coupling, runtime overhead, storage, portability and maintenance. Mark unknowns. Prefer the least elaborate option that can satisfy current needs.

## Interface contracts
- Asset descriptors: stable ID, revision, units, up/forward axes, pivot, bounding box, anchors, materials, license source and resource ownership.
- Simulation: deterministic clock/seed and fixed timestep; separate simulation updates from rendering and camera. Define reset/replay.
- Animation: local/world transform ownership, clip naming, root motion policy, event markers, contact semantics, transition constraints.
- Renderer: scene/camera/lighting setup; native resolution vs output, frame clock and reproducible preview settings; dispose owned textures/materials/geometries only after references release.
- Integration: pinned compatible tool versions, clear resource URLs, no developer-specific absolute paths, no embedded secrets, testable public interfaces.

Prototype one narrow vertical slice only after authorization. Keep fixture data and contract tests. Two real needs make an extraction candidate; three independent needs trigger evaluation, not implementation approval. Extract only after evaluated evidence and phase approval. Avoid global mutable state, rendering in simulation rules, coordinate convention drift and incompatible duplicate dependencies.

## ADR output
Context, target, constraints, alternatives, evidence, selected/proposed option, rejected alternatives, trade-offs, validation gate, migration/reversal plan. Preserve unresolved estimates as PROPOSAL.

## A → B-lite remains PROPOSAL
A = shared asset library + separate project runtimes; B-lite = focused shared libraries only on demonstrated recurring need; C integrated engine deferred. Do not treat A as the approved engine architecture or write code under HOLD. Agree artifact contract before validator: units/axes/scale, IDs, named pivot/socket, one versioned rig profile per compatible asset, collision-layer schema (ownership DEFER), material and provenance, dependencies/checksum. Contracts are needed from first asset, not after three consumers. glTF/GLB and WebGL are candidate tooling; renderer-neutral PBR contract, WebGPU/TSL only conditional on target capability/fallback test. Require specification validator, KNM authoring contract checks, and actual Three.js runtime load/skinning/animation playback; neither validator alone proves runtime. Pin versions/sources/licenses; actual workload/device/browser matrix and ≥3 comparable runs before locking thresholds. Source: CORE_ENGINE_FEASIBILITY §§4–7, TECHNICAL_STANDARDS §§2–7, ASSET_DEVELOPMENT_STANDARD §§2,10–11.
