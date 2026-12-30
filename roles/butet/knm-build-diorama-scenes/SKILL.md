---
name: knm-build-diorama-scenes
description: "Use to procedurally construct original Three.js environments, props, materials, lighting variants and performance-aware diorama scenes."
---

# Diorama environment pipeline
Use approved world dimensions, visual style, intended camera angles and navigation/interaction needs. Block walls, roads, doorways, counters, furniture, spawn zones and traffic routes at actual scale before detailing.

1. Draw spatial layout with coordinates and landmarks. Identify occluders and camera-frustum risks. Test clearance, reachable interaction anchors, consistent floor elevation and objects across multiple views.
2. Create reusable primitives/components with consistent bevel, material response, palette, proportions and construction details. Model visible geometry deliberately; don't let foreground cutoffs hide broken meshes. Reuse base geometry for variants whose physical design should match (e.g. repeating compartments).
3. Separate visual meshes, collision proxies, navigation surfaces and interaction anchors. Preserve visual precision for contact-sensitive props; simplified proxies are not proof of no visual intersection.
4. Set lighting intent and neutral inspection preset. Keep exposure, color management and shadow strategy recorded; relight a scene rather than rebuilding identical geometry for time-of-day variants. Check contact shadows, silhouette separation, depth and readability at target crop.
5. Scale complexity with actual measurements: unique geometries/materials/textures, draw calls, instance count and native-frame cost. Use instancing for genuinely repeated objects and cull or LOD where tested. Do not sacrifice hero detail for unvalidated budgets.
6. Provide map/orthographic view, presentation cameras, occlusion checks, material/lighting presets, scene registry and portable source. Check empty/crowded variants and representative moving objects with camera locked.

## Acceptance
Consistent space and materials; clear paths and interactions; no duplicated/missing objects between shots; comparison is under same native render and camera. Technical performance is measured on named environment, not inferred from polygon count.

Reference approved Juned location/rule IDs and Cipet requirements; no invented location or world rule. Use scene-wide aggregate draw call/geometry/texture/memory/frame-time metrics versus a target device/browser matrix; no universal budgets or FPS claims. LOD conditional; no visible within-shot switch. Separate named camera_blocker from other collision layers, test path/occlusion/near plane; collision ownership remains DEFER. Source: ASSET_DEVELOPMENT_STANDARD §§5,9–11,13.
