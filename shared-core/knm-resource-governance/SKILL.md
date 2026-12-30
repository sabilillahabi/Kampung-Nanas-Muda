---
name: knm-resource-governance
description: "Use when estimating or managing KNM quota, local storage, temporary artifacts, dependencies, permissions or third-party assets."
---

# Budget, storage and rights
Keep default studio budget Rp0; do not spend or install unapproved dependencies. Verify available tools and their versions before choosing a method. Prefer preview-sized experiments and bounded loops. Stop and report resource blockers instead of infinite retries.

## Storage procedure
- Classify master source, approved source assets, approved deliverable, evidence, intermediate render, cache, duplicate and connection staging separately.
- Record directory size, file count, workspace usage versus physical disk capacity (not interchangeable), project owner and regeneration cost. Never infer account quota from disk free space.
- Estimate working-set peak: sources + dependencies + current output + intermediate frames + staging copies. Report resolution, fps and duration; approximate uncompressed bytes as width × height × channels × frames. Actual encoded size can differ.
- Preserve originals, approved versions, reports and essential evidence. Before any cleanup, propose explicit candidate paths, expected reclaimed bytes, recoverability, retention policy and backup/restore checks. Obtain approval for deletion; never remove unknown directories or an entire legacy project as a convenience.
- Use scoped cache directories, cleanup manifests and staged copies; verify surviving file hashes and restore path after any authorized cleanup.

## Third-party resources
Record origin URL, creator, license/version, redistribution/modification/commercial conditions, attribution, acquisition date and whether the exact file is covered. An image/model from a search result is not automatically licensed. Use original geometry and original creative direction; reference assets are not automatically production assets. Do not copy recognizable protected characters, interfaces, melodies, scenes or brands into production. If rights unclear, mark reference-only and seek alternatives.

## Phase 00 capability boundary
Historical storage incident: 69-byte receive rejected near 89 GB workspace; after approved ~19 GB old cache cleanup, receive succeeded near 70 GB. This does not establish quota or exact threshold; disk and account/workspace measures differ. Track size, owner, retention class, restore path and known approved deletion separately; clean only explicitly approved reproducible cache paths, never final output, evidence or archived baselines. Preserve dependency register with exact version/source/date, license, redistribution/commercial permission and substitute if blocked; flag unknown rights instead of adoption. No paid tool, external service or production generation under current HOLD. Source: KNOWLEDGE_MANAGEMENT §6, TECHNICAL_STANDARDS §6.
