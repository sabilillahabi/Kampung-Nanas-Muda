# SOP–Skill Alignment — v0.2.0-draft

Source authority: Founder approval dated 30 December 2026, Master Operating System V1 r5 (SHA-256 188609cc0703956fe02985e2b0e534a77034f51bfe376fe60d733eff0998fe95), detached IQC005–006 errata and residual notes in the approved OS directory. The original ZIP and reviewer PDF renditions are preserved, not regenerated. The receipt in r5 is canonical for 45 files; detached QC PDFs are not byte-identical to original Markdown reports. Historical status labels inside r5 are not current approval authority. Risk-Based QC (§11) is ACC, but Core Engine A→B-lite remains PROPOSAL and C deferred. Phase 01 NOT AUTHORIZED, Skill deployment HOLD, Rp0. Four IP concepts inactive. No code/asset production, benchmark execution on real scenes, or Muse install.

## 30-skill traceability matrix

These are authored SOP-aligned instructions, not evidence of live agent compliance. Sections refer to files inside the preserved ZIP.

| Skill | Source section | Alignment change |
|---|---|---|
| knm-work-contract | QC_FRAMEWORK §§1–11; COLLABORATION_PROTOCOL §0; Founder ACC | claim labels, scope, six verdicts and three approved risk tracks |
| knm-muse-relay | COLLABORATION_PROTOCOL §§1–4; CAPABILITY_ASSESSMENT; r5 targeted reports | actual receiver verification, stage/receipt distinction, isolated topology |
| knm-evidence-versioning | KNOWLEDGE_MANAGEMENT §§2–4; QC_FRAMEWORK §§4–8; BENCHMARK_TRACEABILITY_MATRIX; errata | detached receipt, immutable versions, source and defect trace |
| knm-resource-governance | KNOWLEDGE_MANAGEMENT §6; TECHNICAL_STANDARDS §6 | lifecycle, no inferred quota, rights register |
| knm-orchestrate-production | ORGANIZATION_AND_JOBDESK; QC_FRAMEWORK §11; COLLABORATION_PROTOCOL §§3–4 | track assignment, single cross-review register, adjudication |
| knm-architect-threejs | CORE_ENGINE_FEASIBILITY §§4–7; TECHNICAL_STANDARDS §§2–7 | A/B-lite/C proposals and first-asset contracts, extraction rule |
| knm-integrate-release | KNOWLEDGE_MANAGEMENT §§2–4; QC_FRAMEWORK §§5,8,11 | immutable candidate, delta review and canonical receipt |
| knm-model-characters | ASSET_DEVELOPMENT_STANDARD §§2–7,11,13; QC_FRAMEWORK §6 | identity, rig profile, readability and no locked budget |
| knm-build-modular-assets | ASSET_DEVELOPMENT_STANDARD §§2,4–10,13 | profile/body class, shot/LOD/wardrobe tests |
| knm-rig-animate-threejs | ASSET_DEVELOPMENT_STANDARD §§7–11,13 | versioned profile, runtime/asset scope, contact/shot tests |
| knm-build-diorama-scenes | ASSET_DEVELOPMENT_STANDARD §§5,9–11,13 | aggregate budget, camera blockers and ID references |
| knm-design-world-canon | CREATIVE_STANDARDS §§3–5; PRODUCTION_PIPELINE §§3,7–8 | single ID authority, dialogue identity, continuity ledger |
| knm-specify-npc-behavior | CREATIVE_STANDARDS §3; PRODUCTION_PIPELINE §§3,7–8 | behavior IDs, ledger and presentation boundary |
| knm-design-story-concepts | CREATIVE_STANDARDS §§3–4 | auditable IP card, canonical hook, concept gate proposal |
| knm-write-screenplays | PRODUCTION_PIPELINE §§3,5,7–8 | A1–A5, brief dependency, visual proof and unresolved Major |
| knm-plan-cinematic-shots | PRODUCTION_PIPELINE §§3,5–8 | A6/A7, SC/SH/requirements, safe area and world truth |
| knm-design-audiovisual-timing | PRODUCTION_PIPELINE §§3,7–8 | A8/A9, cue world truth, caption and continuity |
| knm-research-technical-feasibility | CORE_ENGINE_FEASIBILITY §§4–7; TECHNICAL_STANDARDS §§4–7 | evidence-triggered extraction, bounded tooling/rights |
| knm-research-geometry-rigging | ASSET_DEVELOPMENT_STANDARD §§2,7–11; CORE_ENGINE_FEASIBILITY §§4–7 | contract before validation, profile/no universal skeleton |
| knm-research-simulation-rendering | TECHNICAL_STANDARDS §§4–5; ASSET_DEVELOPMENT_STANDARD §5 | target matrix, fixed settings, repeated runs and renderer caveat |
| knm-research-visual-references | CREATIVE_STANDARDS §§3,7–8 | rights registry and direct/anti-reference |
| knm-research-audience-market | CREATIVE_STANDARDS §§3–4; PRODUCTION_PIPELINE §3 A1 | auditable assumptions, comparable measures, no market forecast |
| knm-benchmark-creative-hooks | CREATIVE_STANDARDS §§3–4,7 | canonical hook/variants, failure metric, no partial score as gate |
| knm-audit-code-regressions | QC_FRAMEWORK §§1–5,8,11; TECHNICAL_STANDARDS §5 | canonical severity, risk track, changed-candidate retest |
| knm-audit-mesh-skin | TECHNICAL_STANDARDS §5; ASSET_DEVELOPMENT_STANDARD §§5,7,11 | arrays vs actual deformation and runtime evidence |
| knm-audit-motion-collision | ASSET_DEVELOPMENT_STANDARD §§8–9; QC_FRAMEWORK §§2–8 | profile/shot linkage, broad vs narrow phase, coverage |
| knm-profile-performance | TECHNICAL_STANDARDS §5; ASSET_DEVELOPMENT_STANDARD §5; BENCHMARK_TRACEABILITY_MATRIX | fixed settings, aggregate workload, proposal threshold |
| knm-review-visual-design | QC_FRAMEWORK §§3,6–7; ASSET_DEVELOPMENT_STANDARD §13 | independent actual silhouette/value/scale acceptance |
| knm-review-motion-continuity | CREATIVE_STANDARDS §9; QC_FRAMEWORK §§2–3,7–8 | actual playback, ledger and explicit severity |
| knm-review-story-experience | PRODUCTION_PIPELINE §§3,5–8; QC_FRAMEWORK §§2–8,11 | A1/A2/A9, silent retell and actual listening |

## Diagnostic dispositions

All six pre-existing Python tools remain unchanged and diagnostic only; no external dependencies or runtime engine changes. Existing tests plus additional boundary regressions cover them. See DIAGNOSTIC_CONTRACTS.md for exact inputs/exit codes.

| Tool | Disposition and boundary |
|---|---|
| manifest.py | Retained; detects byte drift, outside-root manifest; not provenance or authorization. |
| validate_plan.py | Retained; DAG, dependency and self-review rejection; no actual intake/evidence/track authority validation. |
| audit_mesh.py | Retained; triangle and supplied skin arrays; absent skin is NOT TESTED; not normals/UV/deformation. Defaults are diagnostic tolerances, not KNM thresholds. |
| audit_motion.py | Retained; stance per supplied labels and max gaps; missing samples not zero drift or continuous coverage. |
| aabb_candidates.py | Retained; overlap candidates only, not collision acceptance. |
| profile_frames.py | Retained; reductions of supplied samples after warmup; no GPU profiler or target-device claim. |

## v0.2.1-draft focused extension

The v0.2.0-draft table is retained as the underlying approved-OS trace. Three playbooks have targeted candidate guardrails: character numeric bounds/topology (ASSET_DEVELOPMENT_STANDARD §§2–7,11,13), shot prop/ownership/continuity (PRODUCTION_PIPELINE §§3,5–8), technical research and immutable package evidence (CORE_ENGINE_FEASIBILITY §§4–7; TECHNICAL_STANDARDS §§4–7; QC_FRAMEWORK and evidence/versioning). No other role instructions or approved OS artifacts change. Three new diagnostics cover only supplied geometry/ledger/bundle bytes; see DIAGNOSTIC_CONTRACTS.md. Native testing of this revision is NOT TESTED.

## Acceptance boundaries

Local structural, synthetic test and archive parity evidence is for this repository only. The 13 OS benchmark traceability rows remain NOT TESTED: no asset/rig/IK/collision, real renderer/performance, validator runtime, market, storage threshold or generalized file compatibility test has been run. See the future activation cases, NOT TESTED. Legacy 52-skill inventory absent; Muse import, resource execution, precedence/overlap and rollback not verified. Do not install until a separate founder authorization after candidate QC. Independent operator should grade actual Muse task artifacts. No approval inferred from passing CI.

The OS binary exception applies only to four exact path, size, SHA-256 combinations already authorized by Founder; this does not authorize other binary files, secrets, media or unrelated private data. No additional original reviewer files have been reconstructed from transcripts. The public archive remains untouched; errata is separate.
