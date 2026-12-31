# Kampung Nanas Muda — Skill Library

**V0.2.1-draft • for review, not deployed**

A greenfield skill library for an original Three.js animation, simulation and virtual-world studio. The repository contains procedural playbooks, role-specific review methods, portable diagnostic scripts, synthetic fixtures and a pack builder. It is not a production engine, asset library, or authorization to start an episode.

## Governing baseline

Founder-approved Master Operating System V1 r5 plus detached errata and residual notes lives in [operating-system/v1-approved](operating-system/v1-approved). Risk-Based QC is approved; SOP–Skill Alignment is authorized. This v0.2.1-draft candidate is **not installed**. Phase 01 NOT AUTHORIZED, Core Engine A→B-lite PROPOSAL, budget Rp0. See the [30-skill alignment trace](docs/SOP_SKILL_ALIGNMENT.md). The immutable v0.1.0-draft and v0.2.0-draft distributions remain archived.

## Skill catalog

Each skill is an independent directory with a `SKILL.md` and, where useful, scripts and fixtures. Install **only the shared core plus the matching role** after approved Muse compatibility tests.

| Pack | Skills | Primary function |
|---|---:|---|
| Shared core | 4 | Scope/gates, Muse coordination, evidence/versioning, storage & rights |
| Aboy | 3 | Commander, architecture, integration/release |
| Butet | 4 | Characters, modular assets, rig/animation, diorama environments |
| Juned | 3 | Canon, NPC behavior, story concepts |
| Cipet | 3 | Screenplay, cinematography, audiovisual timing |
| Opet | 3 | Feasibility, geometry/rigging research, simulation/rendering research |
| Alek | 3 | Visual research, audience/market research, hook benchmarking |
| Agoy | 4 | Code, mesh/skin, motion/collision, performance QA |
| Belek | 3 | Visual design, motion/continuity, creative story QA |
| **Total unique** | **30** | 4 shared + 26 specialist |

See [the catalog](manifest.json) for exact paths and [role activation](docs/ROLE_ACTIVATION.md) to select skills. Shared plus specialist skills are complementary, not automatic authority to change scope or project decisions.

## Quick start

Requirements for local tools: Python 3.10+ (standard library only). No packages, API credentials or paid services required.

```bash
python3 tools/validate_library.py
python3 -m unittest discover -s tests -v
python3 tools/build_packs.py --output dist
```

Prebuilt draft role archives are in [distribution/v0.2.1-draft](distribution/v0.2.1-draft). Verify each checksum against the distribution manifest before testing.

The pack builder makes eight role ZIPs (each contains the four shared skills plus matching specialist skills), a master source ZIP, and a SHA-256 release manifest. ZIPs are distribution artifacts; source and history remain here. They are **drafts**, not proof of Muse installation compatibility.

### Validation scope

- Structural validator: frontmatter, folder-name match, manifest coverage/role assignments, declared relative scripts/assets existence and draft metadata.
- Test suite: synthetic success/failure fixtures for helper scripts, structural checks and packaging.
- Not tested for this candidate: actual Muse import/trigger/resource execution, coexistence with the older 52 skills, real Three.js production assets or effects on agent quality. Prior single-skill tests do not establish compatibility of this revision.

Start with [Muse compatibility and rollout](docs/COMPATIBILITY.md) and [benchmark cases](benchmarks/ACCEPTANCE_CASES.md). Review [diagnostic contracts](docs/DIAGNOSTIC_CONTRACTS.md) before interpreting outputs. All metrics are limited to supplied samples; tool output is not an automatic QC or production approval.

## Studio principles

Three.js only for 3D production, original creative direction, greenfield assets, Rp0 until approved otherwise. Foundation and original asset quality precede content. Maker QC, separate reviewer QC, and independent/founder approval have distinct meanings. Preserve actual evidence, version history and known defects. Never infer a shared filesystem or a successful file receipt from group chat.

## Contributing

See [development and rollout](docs/DEVELOPMENT.md). Propose changes against actual benchmark failures, create small reviewable revisions, and keep legacy production archives separate. Do not commit credentials, private conversation transcripts, unapproved internal deliverables, datasets with personal information, render caches or unlicensed assets to this public repository.

