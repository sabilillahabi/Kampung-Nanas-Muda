# Muse compatibility: launch checklist

**Current candidate v0.2.1-draft: NOT TESTED in Muse.** Prior single-skill experiments on older pinned sources were reported; they do not qualify this revision. The source format intentionally uses a small portable skill-folder convention: lowercase hyphenated name, YAML frontmatter with `name` and `description`, Markdown instructions, and optional local `scripts/` and `assets/`. This is a candidate import format; it does not establish that Muse supports all these resources or that GitHub synchronization exists.

Installation/deployment remains HOLD. These steps are a future, separately authorized compatibility test plan, not instructions to install now.

## Before installation

1. Export/inventory the existing installed skills (exact names, versions, trigger descriptions and files if available). The old 52-skill inventory has not been supplied; duplicate/conflicting instructions are not audited.
2. Compare triggers, scope, version and overlapping high-risk instructions. Keep old state recoverable; don't uninstall, overwrite, or bulk-install for an experiment. Identify a single isolated test agent/session.
3. Confirm the actual Muse import format and file size limits from working example or UI. If only single-skill upload exists, use a single directory package consistent with that format; don't assume the role ZIP is directly installable. Do not change permissions or supply account credentials. A descriptor not present in the pinned source must never be added to a test package ad hoc. If required, stop and propose a new versioned format for separate approval.
4. With approval, install one harmless shared skill (evidence/versioning) in the test environment. Verify discovery, targeted activation vs unrelated prompt, and resource-file accessibility. Run helper with the synthetic fixture; if execution unavailable, the skill's manual procedure remains usable and script execution is NOT TESTED.
5. Validate one specialist per role with [acceptance cases](../benchmarks/ACCEPTANCE_CASES.md), separately from production. Record exact imported revision, input/output, time, failures and rollback. Only then choose which role pack to approve.
6. Keep skill deployment HOLD until distinct Founder approval. Production phases are governed by subsequent scope-specific Founder directives, not the historical Phase 00 snapshot. See the [current production checkpoint](../README.md#current-production-checkpoint-2027-01-02); this library does not itself authorize production or change any operational standard.

## Observations vs assumptions

| Capability | Evidence status |
|---|---|
| Group coordination and small-file Network relay via commander | Reported verified in KNM operational tests |
| Markdown file receipt and cross-review | Verified on Phase 00 reported legs; not all pairs |
| ZIP receipt | Aboy→Agoy/Belek r5 reported in targeted delta QC (260883 bytes); other legs/sizes NOT TESTED |
| Global shared filesystem | Not established; per-connection folders reportedly isolated |
| GitHub public repository | Distribution location, not evidence of direct Muse import |
| Automatic syncing/update | NOT TESTED; use a verified pinned reference checkout |
| Import of SKILL.md plus scripts/assets | NOT TESTED |
| Role ZIP and master ZIP directly installable | NOT TESTED; archive format is a distribution convenience |
| Multiple skills activation/precedence | NOT TESTED |
| Legacy duplicate/conflict audit | BLOCKED pending inventory |

Use the precise version (commit or archive SHA-256) for compatibility results. Stop on unsupported import or instructions conflict. Never label the library installed based on repo availability.
