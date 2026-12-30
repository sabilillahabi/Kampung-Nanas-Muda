---
name: knm-muse-relay
description: "Use when coordinating KNM work in Muse Switcher or transferring actual files through Muse Network."
---

# Coordinate in Switcher, exchange files through Network
Use the existing topology: commander hub, connections isolated by specialist. The group discussion can carry instructions and summaries; an actual attachment is distinct from a text link or filename. P00-CAP-002 demonstrated bounded TXT transfer and edit-return via Aboy; actual Markdown relays and ZIP Aboy→Agoy/Belek (r5 260883 bytes per targeted QC reports) also have evidence. Do not generalize to other formats, leg pairs, maximum size, approval policies or persistence; those remain NOT TESTED/UNKNOWN.

## Dispatch
- Commander mode: one assignment with explicit task owners and dependency order; begin at 1 round. Do not assume members can cross-review before outputs arrive.
- Parallel: independent proposals or searches, 1 round. Review: inspect the actual artifact and correct version; final synthesizer may depend on member order. A2A Relay: targeted handoffs or troubleshooting, start with low hop count. Treat rounds/hops as platform settings, not guarantees of work completion.
- Send concise checkpoint messages with next owner. Follow the real completion/approval state, not the UI Done badge.

## File exchange
1. Sender stages requested file(s) only; send hub-only metadata: basename/version/size/SHA-256/status/revision log/sender/recipient/purpose; test phrase stays inside the file. Hub recomputes bytes/hash and reads phrase; mismatch = FAIL, no content review. Reviewer pre-verification metadata is ONLY filename/version/recipient/purpose plus instructions — no expected size, hash or phrase.
2. Share via the intended pre-authorized connection. If approval is required, present filename, sender, recipient and purpose to founder. Never bypass it.
3. Receiver opens actual retrieved bytes, independently computes size/hash and reads phrase from file, returns all to hub. Hub compares against its verified record before review. Queued/held/staged = PENDING, not receipt; missing access blocks review. Never copy metadata as evidence.
4. Cross-spoke relay: commander copies bytes from incoming isolated folder to destination connection staging, confirms hash unchanged, then shares. Receiver confirms independently. Do not edit original.
5. Edit-return: new distinct version, changelog and hash; receiver verifies. Resolve conflicts by authoritative baseline, never silently overwrite.
6. On storage rejection check actual workspace capacity without deleting any data. Log error, attempted bytes, state, alternative and owner. Do not guess limits.

## Transfer receipt
Transfer ID | sender | receiver | source version | byte count | expected SHA-256 | computed SHA-256 | actual open | approval status | verdict | retained path. Avoid redundant transfers; combine compatible milestone deliverables only when supported.

One inbound manual Bil approval per file on tested legs; sender approval elsewhere NOT TESTED. Ask in one line: filename | sender (via Aboy) | recipient | purpose. Do not request redundant CAP-001/002 or claim an approval bypass. Keep evidence of actual receiver verification; mark transcripts as weaker than original reviewer files. Source: COLLABORATION_PROTOCOL §§1–4; CAPABILITY_ASSESSMENT; targeted r5 QC.
