---
name: knm-audit-motion-collision
description: "Use for independent animation trajectory, foot sliding, object-state ownership, contact and collision audit with time-sampled Three.js data."
---

# Audit motion in world space
1. Define intended motion states, stance/contact windows, object ownership and tolerance/units from project contract. Use actual candidate and source. Sample dense around contacts, rapid motion, release, turns and hinges in addition to regular samples.
2. At every sample evaluate animation/simulation at time and update world matrices (e.g. appropriate scene/root updateMatrixWorld(true) after transforms). Export world positions for feet/anchors/props; sample actual deformed geometry or appropriate collision implementation where needed.
3. Measure stance drift only during consecutive samples in the same planted interval; record path length, endpoint displacement, median/p90 step speed and time windows. Treat missing intervals, sparse sample and gaps explicitly. Check intended toe/heel roll vs planted contact. Review normal-speed actual footage.
4. Object ownership: compare object transform relative to intended parent before/after contact/release; measure drift in STOWED state relative to container and check anchor/grip alignment. Verify reparenting preserves intended world transform and state transitions; inspect both ends of action.
5. Collision: use world AABB broad-phase to find candidate overlaps, not to prove mesh penetration/no collision; apply narrow-phase actual mesh/proxy tests as appropriate including deformed surfaces, both directions when sampling vertices, swept or dense temporal coverage. Inspect worst intervals visually. Distinguish proxy from visible mesh.
6. Run `python scripts/audit_motion.py trace.json` and `python scripts/aabb_candidates.py boxes.json` for diagnostics using example schemas. These do not infer stance, validate underlying exports, or certify collision-free continuous motion.
7. Report units, exact intervals/frames, sampling rate, max gaps, threshold, worst evidence, test type, limitations and verdict. A zero result in samples cannot prove all frames. Retest repair with same trace settings.

Historical lesson: stale transforms, bag handles, shell boundaries and short collision windows can escape coarse checks. Don't accept a single endpoint, average or visual screenshot as conclusive.

Tie evidence to clip rig_profile, shot/blocking marks, event timing and world transform samples, explicitly declared collision layer and proxy coverage. Ownership and tolerances DEFER/NOT TESTED; no implicit solver/collision approval. Unsampled or inaccessible intervals are NOT TESTED. Use canonical severity and risk track; actual playback reviewed separately by Belek. Source: ASSET_DEVELOPMENT_STANDARD §§8–9, QC_FRAMEWORK §§2–8.
