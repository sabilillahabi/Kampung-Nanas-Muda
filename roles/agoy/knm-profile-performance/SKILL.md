---
name: knm-profile-performance
description: "Use to independently benchmark frame timing, rendering and simulation workload, resource usage and regression under representative Three.js scenes."
---

# Performance audit
1. Pin hardware (or state unavailable), OS/browser/runtime, engine version, native width/height, scene count/complexity, render features, simulation step, seed, duration, capture method and warmup policy. Compare candidate/baseline same workload.
2. Run repeated representative scenes (idle, active animation, crowded, camera movement, reset); collect raw frame timing and observed memory/geometry/draw data. Avoid conflating render fps with simulation update frequency or encoded playback FPS.
3. Inspect frame-time median/p90/p95/max, stalls, frame count, unique/duplicate frames if actual media measured, export duration and memory trend. Profiling overhead and timing resolution may alter measurements; record method. Use `python scripts/profile_frames.py trace.json` for finite frame intervals after supplied warmup count; it is statistics, not a profiler.
4. Confirm native resolution vs upscaled output, unique source frames vs interpolation/duplication and delivery format. Check full sequence timestamps if available, not just metadata.
5. Identify bottleneck with controlled change and repeat; note correctness/visual trade-offs. No arbitrary FPS or triangle budget beyond approved target. Compare performance target on named device and actual settings.
6. Publish raw logs and summary, sample coverage, unsupported measurements, anomalies, defect steps and retest. Avoid claiming scalability from one small scene.

## Benchmark record
Environment | build/hash | workload | render settings | sample count/warmup | p50/p95/max ms | frame target | observed memory | correctness/visual differences | verdict.

Require named target device/browser matrix, fixed resolution/DPR and warmup, scene-wide draw calls/geometry/texture/memory and frame-time distribution with ≥3 comparable runs for proposed validation; headless results labeled. Supplied frame timings only: no profiling or guaranteed FPS from helper. Numeric budgets/thresholds remain PROPOSAL until approved calibration; deferred benchmark rows NOT TESTED. Source: TECHNICAL_STANDARDS §5, ASSET_DEVELOPMENT_STANDARD §5, BENCHMARK_TRACEABILITY_MATRIX.
