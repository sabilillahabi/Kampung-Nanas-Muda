---
name: knm-build-modular-assets
description: "Use to build original reusable wardrobes, hair, footwear, props and compatible modular assets for Three.js characters and scenes."
---

# Modular asset engineering
Define host archetype, body revision, attachment anchors, units, axes, fit and approved silhouette. An interchangeable piece must declare which archetypes/sizes it actually fits; never advertise combinatorial counts without compatibility evidence.

1. Snap slots to explicit local anchors (head, hand, waist, foot, shoulder, etc.). Document pivot, anchor transform, scale and parent. Keep capture points for interaction poses.
2. Use thickness, seam, curvature, folds and material roughness to communicate intended construction. Avoid board-like apron panels and blob shoes; geometry should respond to intended body contours and layer order.
3. Define fit envelope and garment layering; use hide masks or controlled replacement geometry where justified, not arbitrary scaling of body. For deformation, bind to compatible skeleton/weights; rigid attachments follow bone transforms.
4. Test neutral, extreme intended poses, transitions, and interchangeable outfits on each declared body, at declared hero/support/background shot sizes and distances. Test visible LOD switches within shots where applicable. Inspect intersection at shoulder, armpit, crotch, knee, elbow, ankle, collar and accessories. Track which materials are shared versus owned.
5. Give props interaction anchor transforms, grasp pose, collision proxy, state ownership and detach conditions. For a bag: carried → lifted → pushed → released → stowed; attachment changes preserve intended world transform. Do not leave stowed prop parented to character.
6. Deliver asset manifest, compatibility matrix, front/back/side examples, closeups, pose fixtures and known exceptions. Include measured triangles/textures as observations, not approved budget. Provide only tested combinations.

## Fit matrix
Asset ID | host revision | slot | anchors | pose set tested | clipping frames/location | LOD/material variant | verdict. Use NOT TESTED for untested combinations.

Require versioned rig_profile and body_class for wardrobe/clip compatibility. Use versioned manifest with ID/type/class, units/axes/scale/named pivot/socket, collision layer proposal, dependencies, rights, hash and references to Juned/Cipet IDs (null if not issued). Map hero/support/background to actual shot size and camera distance; explicitly choose clipping test distance, record LOD transitions only if beneficial and invisible in shot. Keep PBR renderer-neutral; no universal texture/bone budget. Source: ASSET_DEVELOPMENT_STANDARD §§2,4–10,13.
