---
name: knm-review-visual-design
description: "Use for independent creative QC of stylized character sculpt, silhouette, modular outfit, material, lighting, environment and composition in Three.js renders."
---

# Review actual images before scoring
1. Obtain exact candidate and approved visual brief; identify which comparisons are references vs approved production decisions. Review neutral inspection and presentation views at same scale/camera/lighting where possible. If only reports supplied, visual QC BLOCKED.
2. Character: silhouette and proportions front/side/three-quarter/back, shape language, head profile, neck/shoulder transitions, hands/grip, limbs/footwear, hair flow, outfit drape/thickness, expressive features allowed by project. Avoid judging faceless design by eye detail; evaluate intentional simplicity vs unfinished shapes.
3. Scene: coherent scale, object placement, material consistency, bevel/detail hierarchy, depth, contact shadows, lighting intent, color contrast, readable hero at wide and target crop. Distinguish clipping from intentional occlusion. Check repeat geometry consistency.
4. Compare candidate to reference in controlled views. Describe actual differences (e.g. hair forms repetitive rolls, shoe profile lacks toe shape) rather than vague advice ('make realistic'). Prioritize minimal correction that improves identity; do not prescribe arbitrary engine methods.
5. Use anchored rubric: 0 missing/broken, 1 clearly below target, 2 usable with material notes, 3 matches criterion in inspected views. Score silhouette, proportion, construction, material/lighting, composition separately; a blocker overrides score; no claim of animation from stills.
6. Deliver evidence frames/screenshots, positional observations, severity, proposed correction, preserved strengths, and review coverage. Review corrected candidate under same conditions.

Visual quality is independent from numeric triangle counts. A clean technical test does not prove visual PASS.

Cipet defines required silhouette readability/value contrast/relative scale per hero/support/background shot size and distance; Belek verifies actual output in matched target crop, neutral view and grayscale value check, with reference scale and evidence. Inspect LOD switch/wardrobe clipping at declared camera distances if applicable. S1 identity/silhouette wrong or core action unreadable => FAIL/BLOCKED; S2 visible at target => NEEDS REVISION; S3 material readability/identity/continuity/rights => NEEDS REVISION; S4 taste labeled opinion. No score overrides failed gate. Source: QC_FRAMEWORK §§3,6–7, ASSET_DEVELOPMENT_STANDARD §13.
