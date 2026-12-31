# Diagnostic input contracts

These scripts use JSON, Python 3.10+, and no network or dependencies. Supply actual exported data from the exact asset version and preserve it as evidence. Synthetic fixtures test helper behavior only. They do not certify an actual Three.js scene.

| Script | Data contract | Interpretation |
|---|---|---|
| shared-core/knm-evidence-versioning/scripts/manifest.py | Directory plus manifest outside it; regular files, no symlinks | Byte-size/hash match only, not authenticity or quality |
| roles/aboy/knm-orchestrate-production/scripts/validate_plan.py | tasks array with id/owner/deliverable/acceptance, optional depends_on/status/reviewer | DAG and inconsistent state detection; check real prerequisites separately |
| roles/agoy/knm-audit-mesh-skin/scripts/audit_mesh.py | positions: xyz triples; indices: flattened triangles (optional sequential triangles); optional skin joint/weight vectors and bone_count, area_tolerance in squared input units, weight_tolerance | Counts/index/degen/weight findings; NOT manifold/UV/normal/deformation proof |
| roles/agoy/knm-audit-motion-collision/scripts/audit_motion.py | units, max_gap_s, contact names, time-ordered samples with world position, planted boolean, distinct interval ID for each stance | Per-interval displacement/path and step speeds; empty stance = no coverage, not zero drift |
| roles/agoy/knm-audit-motion-collision/scripts/aabb_candidates.py | pairs of box names, time-ordered samples with world-space min/max XYZ | Candidate overlaps (including touch); not narrow-phase or swept collision |
| roles/agoy/knm-profile-performance/scripts/profile_frames.py | frame_ms positive durations, warmup_count, optional target_fps | Frame time summary using linear percentile interpolation; not media uniqueness/GPU attribution |
| roles/butet/knm-model-characters/scripts/check_character_geometry.py | source_kind/evidence_ref, units, bounds/height/ground targets and tolerances, each part's exported world XYZ positions and triangle triples with expected bounds and closure policy | Bounds, indexed edge/winding and degenerate triangle diagnostic; not seam/vertex manifold/rig/pose validation |
| roles/cipet/knm-plan-cinematic-shots/scripts/check_shot_continuity.py | fps, total_frames, tolerance, actor/prop IDs, half-open shots, exact before/after prop states, ownership events, fixed screen-right vector and claimed endpoint direction | Cut and ownership mismatch, frame budget and direction sign; actual reach, camera and playback NOT TESTED |
| roles/opet/knm-research-technical-feasibility/scripts/check_pinned_bundle.py | candidate folder, independently trusted external receipt JSON with commit and exact files keyed by canonical relative name (bytes, sha256), expected full commit SHA | Byte match, no extra/missing/changed/symlink; not commit authenticity, import, discovery or execution |

Example JSON inputs are in each relevant skill's assets folder (the bundle checker requires an independent external receipt). Example commands from repo root:

```bash
python3 roles/agoy/knm-audit-mesh-skin/scripts/audit_mesh.py roles/agoy/knm-audit-mesh-skin/assets/mesh-example.json
python3 roles/agoy/knm-audit-motion-collision/scripts/audit_motion.py roles/agoy/knm-audit-motion-collision/assets/motion-example.json
python3 roles/agoy/knm-audit-motion-collision/scripts/aabb_candidates.py roles/agoy/knm-audit-motion-collision/assets/boxes-example.json
python3 roles/agoy/knm-profile-performance/scripts/profile_frames.py roles/agoy/knm-profile-performance/assets/frames-example.json
```

For actual source, ensure evaluated animation and world matrices are current at each sample, especially reparenting, moving hinge/handles, and deformation. Derive contact labels from explicit action specification or verified trace rather than inferring stance from low speed. Capture dense around contact and report gaps. Pair diagnostics with same-view renders/actual playback and independent review.

Exit codes: integrity, graph and mesh tools use 0 for no flagged findings in covered checks, 1 for findings/mismatch, 2 for malformed inputs or execution error. Motion/AABB/frame-time tools report diagnostics with code 0 on valid input even when motion/overlap/time is undesirable; judge against the project contract. The three new tools use 0 for no flagged findings within supplied checks, 1 for findings or mismatch, and 2 for malformed/inaccessible inputs. An unchecked direction, untrusted export, untested native loader or CHECKS_MATCH is not project acceptance. None grants production approval.
