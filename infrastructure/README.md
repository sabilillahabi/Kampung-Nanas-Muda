# KNM GitHub Infrastructure V1

Infrastructure candidate for the public KNM Skill Library. It validates the existing
draft without changing its 30 skill definitions, 6 diagnostics, existing tests or
published role packages. It does not enable Muse deployment or production Phase 01.

## Run locally

Python 3.10+; no pip install, secrets, paid service or external API required.

```sh
python3 infrastructure/run_qc.py
```

Individual read-only checks:

```sh
python3 infrastructure/audit_library.py
python3 infrastructure/public_guard.py
python3 infrastructure/verify_distribution.py
python3 infrastructure/check_history.py --base <full-commit-sha>
python3 -m unittest discover -s infrastructure/tests -v
```

| Check | Enforced evidence | Not proven |
|---|---|---|
| Baseline validator | manifest/folder/frontmatter/resource consistency | semantics in Muse |
| Baseline and infrastructure unit tests | synthetic positive and negative cases | production asset quality |
| Skill audit | static Python syntax and standard-library/local imports, referenced resource paths, exact duplicate descriptions | dynamic imports, real Muse tool support |
| Trigger overlap | lexical similarity candidates (warning only) | semantic conflict, legacy skill inventory |
| Public guard | configured file rules and recognizable credential shapes in tracked text | complete secret/PII or copyright detection |
| Version history guard | rejects edits/additions/deletions in previous distribution directories and changes to packaged source without a distinct version | uses PR base/push before commit; first push/manual without base reports NOT TESTED |
| Package verification | committed receipt hashes, byte size, ZIP safety and exact member content vs source; freshly rebuilt content parity | actual import and activation in Muse |

The pack rebuild happens in a temporary directory. A compressed ZIP can differ across
Python/zlib versions without changing its content: recorded SHA-256 applies to the
committed distribution archive; rebuild parity compares names and uncompressed bytes.
No automatic publishing, replacement of existing ZIPs, artifact/cache upload or release tag.

## Actions configuration

The workflow validates pushes to main/develop/infra branches, PRs to main/develop, and
manual dispatch. It uses the standard Ubuntu hosted runner with a five-minute timeout,
a read-only contents token, checkout pinned to a verified commit, no persistent checkout
credential, no extra packages and no artifact upload. An explicit job condition prevents
running if the repository becomes private. Standard hosted runner compute is free for
public repositories according to GitHub's [billing documentation](https://docs.github.com/en/actions/concepts/billing-and-usage).

References:
- [Workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [Pinned checkout v7.0.1 commit](https://github.com/actions/checkout/commit/3d3c42e5aac5ba805825da76410c181273ba90b1)

For local historical validation use `python3 infrastructure/run_qc.py --base FULL_COMMIT_SHA` in a Git checkout. The base comparison uses committed HEAD, not uncommitted changes.

A workflow run must finish successfully before claiming hosted CI passed. A structurally
valid file or a skipped job is not a successful hosted check. Branch protection/rulesets
are not automatically enabled by this commit.

## Repository conduct

- `main` is a traceable baseline; development or feature branches carry candidates.
  PRs describe exact inputs, changed paths, validation and rollback. Do not bypass review
  just because CI passes.
- Do not commit actual internal SOPs, raw Muse reports, personal data, credentials,
  unlicensed assets or production media to this public repository. Verify audience and
  approvals before widening scope or sharing internal deliverables.
- Keep old versions and checksum manifests. If a future approved skill revision changes
  packaged source bytes, create a distinct manifest/release version and build a new
  distribution directory. Preserve old distributions as history. The current builder's
  draft status is deliberate; changing release/deployment semantics needs a separate decision.
- CI checks the current version. Historical archives remain retained for traceability;
  assess their recorded receipts independently if a rollback is needed.
- Do not add Secrets, paid runners, external services, automatic merge/publish/deploy,
  dependency updates, or expand permissions without approval. The public guard is
  a limited safeguard, not a replacement for human review.
- GitHub access by Muse agents, import compatibility and legacy 52-skill conflict audit
  remain NOT TESTED/BLOCKED pending actual evidence.

See the issue and PR templates for executable handoff format.
