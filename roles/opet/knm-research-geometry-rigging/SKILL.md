---
name: knm-research-geometry-rigging
description: "Use to evaluate procedural geometry, topology, surface generation, skin deformation, IK and mesh algorithms for Three.js assets."
---

# Computational geometry & rigging R&D
Identify target shape, silhouette, deformation requirements, geometric tolerances, scale and expected workload. Research math/algorithm choices against the visible design, not only technical elegance.

- Surface generation: compare loft/ring meshes, sweep with stable transported frame, subdivision or implicit surfaces where feasible. Plan cross-section correspondences, caps, winding, seams, UV strategy, normals, sampling and degenerate triangles. A visual smooth surface may be poor deformation topology.
- Deformation: identify rest pose, bone influence weighting, normalization, local/world transforms, joint constraints and pose extremes. Compare rigid grouping and skinning based on intent; support stylized rigid toys without forcing human gait.
- IK/contact: define target in correct coordinates, chain lengths, feasible reach, joint limits, blend and unreachable-target behavior. Analyze stance root trajectory and foot/object anchoring.
- Geometry intersection: use broad-phase AABB only for candidates, then appropriate narrow-phase using mesh/proxy representation. Recompute current world transforms at every temporal sample; account for both directions and swept motion. Report proxy vs visual mesh difference.

Design minimal reproducible fixtures: irregular loft, bent joint, mirrored side, released prop, hinge near mesh. Compare quantitative metrics and rendered closeups with same view. Test extreme cases and cost as well as nominal.
Deliver algorithm choice, pseudocode or approved POC, exact assumptions, geometry/pose evidence, known degeneracy, metrics and integration recommendation to Butet/Aboy/Agoy. Thresholds remain proposed until measured against project quality.

Do not design a universal skeleton: target one named, versioned rig profile and body class. Separate authored data vs runtime IK, collision ownership and tolerances DEFER/NOT TESTED. Geometry contracts from first asset (axes, unit, scale, pivots/sockets, IDs, collision profiles); evaluate candidate glTF contract, validator and actual skin/clip playback separately. Material change to manifest/rig standard = Full Review. Source: ASSET_DEVELOPMENT_STANDARD §§2,7–11; CORE_ENGINE_FEASIBILITY §§4–7.
