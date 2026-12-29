---
name: knm-muse-relay
description: "Use when coordinating KNM work in Muse Switcher or transferring actual files through Muse Network."
---

# Coordinate in Switcher, exchange files through Network
Use the existing topology: commander hub, connections isolated by specialist. The group discussion can carry instructions and summaries; an actual attachment is distinct from a text link or filename. Small TXT transfer and edit-return were reported successful in a KNM benchmark; other formats/sizes and persistent shared storage require verification.

## Dispatch
- Commander mode: one assignment with explicit task owners and dependency order; begin at 1 round. Do not assume members can cross-review before outputs arrive.
- Parallel: independent proposals or searches, 1 round. Review: inspect the actual artifact and correct version; final synthesizer may depend on member order. A2A Relay: targeted handoffs or troubleshooting, start with low hop count. Treat rounds/hops as platform settings, not guarantees of work completion.
- Send concise checkpoint messages with next owner. Follow the real completion/approval state, not the UI Done badge.

## File exchange
1. Sender stages only requested file(s); records basename, version, exact bytes and SHA-256. Do not reveal a test identifier in chat if testing actual receipt independently.
2. Share via the intended pre-authorized connection. If approval is required, present filename, sender, recipient and purpose to founder. Never bypass it.
3. Receiver opens actual retrieved bytes and computes hash independently. Queued/shared by sender is NOT received. A checksum copied from a chat is not verification.
4. Cross-spoke relay: commander copies bytes from incoming isolated folder to destination connection staging, confirms hash unchanged, then shares. Receiver confirms independently. Do not edit original.
5. Edit-return: new distinct version, changelog and hash; receiver verifies. Resolve conflicts by authoritative baseline, never silently overwrite.
6. On storage rejection check actual workspace capacity without deleting any data. Log error, attempted bytes, state, alternative and owner. Do not guess limits.

## Transfer receipt
Transfer ID | sender | receiver | source version | byte count | expected SHA-256 | computed SHA-256 | actual open | approval status | verdict | retained path. Avoid redundant transfers; combine compatible milestone deliverables only when supported.
