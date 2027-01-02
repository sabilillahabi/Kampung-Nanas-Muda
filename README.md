# Kampung Nanas Muda — Skill Library

**V0.2.1-draft • for review, not deployed**

A greenfield skill library for an original Three.js animation, simulation and virtual-world studio. The repository contains procedural playbooks, role-specific review methods, portable diagnostic scripts, synthetic fixtures and a pack builder. It is not a production engine, asset library, or authorization to start an episode.

## Governing baseline

Founder-approved Master Operating System V1 r5 plus detached errata and residual notes lives in [operating-system/v1-approved](operating-system/v1-approved). Risk-Based QC is approved; SOP–Skill Alignment is authorized. This v0.2.1-draft candidate is **not installed**. The Phase 01 NOT AUTHORIZED language in the archived Phase 00 baseline is historical, not the current project status. Core Engine A→B-lite remains PROPOSAL; budget Rp0. See the [30-skill alignment trace](docs/SOP_SKILL_ALIGNMENT.md). The immutable v0.1.0-draft and v0.2.0-draft distributions remain archived.

## Current production checkpoint (2027-01-02)

| Phase | Status |
|---|---|
| 00 — Master Operating System | CLOSED; Founder-approved baseline retained |
| 01A — Animation Prototype | CLOSED |
| 01B — Character & Motion Foundation | CLOSED; B2 V3 accepted |
| 01C — Asset Library & Environment | CLOSED; revised warung/library accepted |
| 01D — Integrated Animated Scene | CLOSED; V2 Independent QC PASS WITH NOTES, Founder ACC |
| 02A — First Micro-Story Pilot | Pilot 001 Angin Pagi V3 Founder ACC recorded; further work requires a current directive |

This is a documentation checkpoint, not approval of new work. Three.js only for KNM 3D production; Core Engine PROPOSAL; budget Rp0; publishing HOLD; Skill Library deployment HOLD. The operational production packages and their approved versions remain separate from this repository. The repository is not a substitute for those files, and contains no new production footage or assets from this update.

### Repository reference in each Master Directive

- Aboy and each assigned role must identify this repository, the exact pinned commit or approved archive SHA-256, and the relevant role/playbook paths. Do not rely on a remembered summary or the mutable `main` branch as an exact source.
- Also identify the applicable Founder-approved directive, production artifact baseline/version, and its manifest/checksum. Production authorization comes from the Founder, not repository availability.
- If an existing local clone is available, fetch updates without overwriting production work; verify the requested revision via `git rev-parse HEAD` after checking out the pinned commit in an isolated reference checkout. A missing/inaccessible baseline is BLOCKED, not silently replaced.
- While deployment is HOLD, read only applicable authorized documentation as reference; do not install, activate, bulk import, or modify skills. Skill catalogue entries are draft guidance subordinate to approved briefs.
- On handoff report the resolved commit, paths actually consulted, artifact versions, evidence, deviations, and any unresolved access. Do not claim automatic synchronization, native activation or production parity without evidence.

See [role activation](docs/ROLE_ACTIVATION.md) and [compatibility](docs/COMPATIBILITY.md). Historical approvals and distribution archives remain unchanged.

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

