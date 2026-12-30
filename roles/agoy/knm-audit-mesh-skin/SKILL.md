---
name: knm-audit-mesh-skin
description: "Use for independent mesh geometry, normals, triangle/index integrity, skin weights, rig readiness and asset-statistics audit in Three.js."
---

# Mesh and skin audit
1. Verify exact asset revision and inspect actual geometry, material and skeleton; use front/side/back and posed views. Count per mesh and unique/shared geometry separately. Record indexed/non-indexed triangle counts, dimensions, draw groups and textures where measured.
2. Inspect finite positions, valid indices, degenerate triangles (area below declared tolerance), normal directions, winding/seams, UV and vertex counts; distinguish intentional seams from accidental holes. Nonmanifold findings depend on intended topology and welding policy.
3. For skinned meshes inspect per-vertex joint indices, nonnegative finite weights, sum near 1, valid bone count, bind/rest pose, local transform and skin influence coverage. Evaluate symmetry where required and test intended extremes visually for collapse or clipping.
4. Use `python scripts/audit_mesh.py mesh.json` with the schema in assets/mesh-example.json. Export actual positions, indices and optional skin arrays from evaluated asset. Tool only checks encoded topology/weights—not normals, manifold topology, UVs or deformation quality. It must not be sole acceptance evidence.
5. Compare project-proposed budget to measured fixture and profile target scene. No universal polygon limits. Mark absent data NOT TESTED.
6. Deliver metrics with thresholds/units, mesh IDs, flagged triangle/vertex examples, screenshots and actual test coverage. Report cause and retest exact candidate after repair.

## Visual regression
Match baseline camera, scale, light and native resolution. Inspect shoulder, jaw, wrists, knees, shoes, hair and material transitions; refer aesthetic judgments to Belek. A clean numeric report does not mean aesthetically acceptable.

For a skinned candidate require named/versioned rig_profile, body class compatibility and actual runtime skin/animation playback; static encoded weights cannot establish deformation, UV, normals or topology manifold. Verify glTF spec, KNM contract and runtime separately. Record budget as observed vs PROPOSAL, actual scene aggregate if measured; no unresolved Major, no PASS without required actual evidence. Source: TECHNICAL_STANDARDS §5, ASSET_DEVELOPMENT_STANDARD §§5,7,11.
