---
name: knm-model-characters
description: "Use to design and procedurally model original stylized Three.js character meshes from visual briefs, evaluate silhouettes and prepare topology for deformation."
---

# Build the character, not a pile of primitives
1. Read approved style/proportion references; specify age/body type, height, head-to-body ratio, shoulder/hip width, limb lengths, hand/foot size and forbidden features. Keep project identity separate from generic humanoid anatomy.
2. Create orthographic proportion guides and comparable front/side/three-quarter/back silhouettes before detailing. Use a consistent world scale and symmetry coordinates. Compare outline, center of mass, profile forehead/chin and shoulder slope to intended design; ask for visual lock only if required by gate.
3. Block organic volumes with controlled rings/loft, swept curves or smooth connected surfaces. Set deliberate radial/longitudinal sampling; form joints with enough geometry for bends; avoid unintentional ball-and-cylinder segmentation, armor shoulders, pancake face, patch mouth and hair resembling beads. Vary hair clumps with coherent flow, root-to-tip taper and overlap, not repetitive rigid tubes.
4. Build high-risk head/hands/shoulders first. Validate surface continuity in flat-lit and neutral shaded views. Distinguish original sculpt geometry from a licensed external mesh and reference images. Only implement features approved for that project's identity.
5. Generate geometry with consistent winding, valid finite attributes, coherent normals, UV strategy and seams. Record indexed/unindexed geometry and triangles. Where animation needs deformation, plan loops around elbows/knees/neck/shoulder and assign skin weights later; rigid accessories deliberately separate.
6. Export neutral pose, eight-view contact sheet, true turntable, close-up on face/hands/joints, mesh/triangle summary, dimensions and design deviations. Render comparison at same lighting/angle; no polish to hide defects.

## Acceptance
Look at silhouette before mesh metrics; proportion, hand grip, mouth construction and materials must remain readable. No arbitrary universal polycount: benchmark against target workload. Rig-ready is not rig-tested. Use one minimal revision focused on failed volumes, then retest all neighboring shapes.

Apply only the assigned IP identity sheet and rig profile: no default universal humanoid or legacy character reuse. Reference Juned character_id (null if unavailable; unresolved identity blocks work); schema, geometry/texture/bone budgets and tolerances remain PROPOSAL/NOT TESTED. Capture hero/support/background shot class, distance and neutral/posed evidence; Cipet defines silhouette/value contrast/relative scale needs, Belek verifies actual artifact. glTF/GLB candidate must pass spec/KNM contract plus runtime skinning and playback in authorized test. Source: ASSET_DEVELOPMENT_STANDARD §§2–7,11,13; QC_FRAMEWORK §6.
