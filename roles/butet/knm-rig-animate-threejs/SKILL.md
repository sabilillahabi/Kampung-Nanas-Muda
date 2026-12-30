---
name: knm-rig-animate-threejs
description: "Use for skeletal rigging, skin weights, IK/contact constraints, animation clips, root-motion transitions and Three.js object interaction."
---

# Rig and motion workflow
1. Start with approved mesh scale/pivot/axes. Define skeleton hierarchy, rest pose, bind transform, joint limits, rotation order and root policy; test mirrored side labels. Document exact skeleton revision and rig profile; each humanoid or non-humanoid profile has its own rest-pose lock and compatibility contract. No universal skeleton assumption.
2. Bind skin with normalized nonnegative weights, valid bone indices and no unintended influence across limbs. Inspect bent elbows/knees, shoulder lift, grip and twisting forearm at intended ranges; fix weights/topology rather than hiding with camera.
3. Create pose endpoints, then breakdowns, arcs, anticipation, contact, follow-through and settle. Use consistent simulation time and native sampling. Avoid interpolating Euler angles across wrap; use suitable quaternion interpolation and account for local vs world transforms.
4. For locomotion mark left/right stance intervals, preserve world-space foot placement during stance, solve hips/IK within limits, manage toe roll and swing clearance. Match travel distance to stride and turn speed. No treadmill sliding or robot-like sudden stops.
5. For interaction use explicit states and event markers, attach/detach at contact, preserve intended world transform when reparenting. Verify object stationary when stowed and contact geometry at release. Sample collision densely around fast motion/hinges; AABB is only broad-phase.
6. Add minimal controlled secondary movement (breath, gaze or sway) consistent with the design; avoid eye/blink requirements on faceless characters. Test neutral, cycle, transitions, loop seam, reverse/replay, multiview and close-ups.
7. Deliver rig/clip source, anchor/state documentation, duration/timebase, motion trace and render including contact intervals. Provide exact known defects and playback coverage. Tie socket orientation and event markers to the approved shop/shot blocking marks, eyeline, grip, dialogue/cut timing and camera-visible contact.

## Handoff to Agoy
Export per-sample world positions AFTER updating matrices (feet, contacts, object anchors), stance booleans, timestamp, state, bone/weight summary and relevant mesh-derived geometry. Declare meters or other units explicitly; do not claim threshold passed until the specific fixture is measured and inspected.

A clip declares its target rig_profile (versioned); separate authored asset data (anchors, joint limits, contact/event labels) from runtime IK solver. IK tolerance/solver and collision ownership are DEFER/NOT TESTED until later authorized target tests. Inspect actual glTF spec + KNM asset checks + Three.js skinned playback and clip transitions separately. Root motion against named blocking marks, marker sync against actual dialogue/cut, camera-visible socket orientation and eyeline need actual footage and world transform trace. Source: ASSET_DEVELOPMENT_STANDARD §§7–11,13.
