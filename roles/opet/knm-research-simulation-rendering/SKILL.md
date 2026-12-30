---
name: knm-research-simulation-rendering
description: "Use to design fair deterministic simulation experiments, investigate animation/render performance and recommend measured optimization in Three.js."
---

# Simulation and rendering experiments
1. Select measurable question and isolate model variables. For traffic/queue comparison use same arrival schedule, seed, participant count, stopping rule and demand; only change intervention. Do not alter blockage probabilities or unrelated rules to manufacture an advantage.
2. Separate simulation clock from render frame clock. Specify units, fixed step, interpolation, acceleration/collision approximations, event scheduling and deterministic reset. Test timestep/seed sensitivity; log conditions before comparing.
3. Define metrics such as completion time, throughput, queue size, wait distribution, min gap and conservation. Distinguish model result from real-world factual conclusion; note simplifying assumptions and stochastic uncertainty.
4. For rendering, profile representative workload at named native resolution, scene complexity, hardware/browser, lighting, shadow/post-processing and sampling. Record warmup, frame time distribution, dropped/duplicate frames, memory/draw calls where observable, and artifact export cost. Keep native vs upscale separate.
5. Compare one optimization at a time (instancing repeated geometry, reducing unnecessary allocations, texture/resolution choices, spatial indexing, culling/LOD); verify visual quality and correctness under the same test.
6. Deliver raw CSV/JSON, setup, seed, command, plots or table, baseline/candidate difference and limitations. Never extrapolate one tiny fixture to unlimited worlds or guaranteed FPS.

## Failure strategy
If evidence is unavailable, prepare reproducible test design rather than inventing a benchmark. If optimization changes visual output or simulation behavior, flag trade-off; have reviewer independently reproduce.

Before any authorized prototype specify target matrix, renderer capability/fallback, headless vs device distinction, scene aggregate draw calls/geometry/texture/memory and frame-time distribution (p50/p95/max); pin native resolution/DPR, settings, warmup and ≥3 comparable runs. WebGPU/TSL conditional, PBR renderer-neutral first; WebGL/glTF candidate not adoption. Numeric targets remain PROPOSAL/NOT TESTED, no claims of benchmark closure. Source: TECHNICAL_STANDARDS §§4–5, ASSET_DEVELOPMENT_STANDARD §5.
