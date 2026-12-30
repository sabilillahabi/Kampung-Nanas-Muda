---
name: knm-specify-npc-behavior
description: "Use to define convincing NPC routines, social behavior, goals, world state, state machines and testable interactions for a living world."
---

# Write behaviors engineers can implement
Describe a day or scenario in terms of goals, triggers, observations, decision rules, state, resources and constraints—not only narrative prose. Separate agent intent from animation and simulation implementation.

1. Define input state (time, location, needs, inventory, relationship, event) and allowed actions. Specify normal routine, choices, interruptions, reentry and priority conflicts.
2. Make states explicit with guarded transitions and exit conditions. Example coffee worker: IDLE → TAKE_ORDER → PREPARE → HANDOFF → CLEAN; interruption queues or pauses safely; return to appropriate state without duplicating orders.
3. For interaction identify actors, object ownership, station occupancy/reservations, arrival/order, start/end conditions, error cases and recovery. Define who updates the shared state and what happens if a participant leaves.
4. Specify time windows and variability (seeded where simulation requires repeatability) without dictating unnecessary code. Avoid exact universal thresholds without measurement.
5. Define invariant checks: no agent in incompatible states simultaneously; no duplicate transaction; inventory conservation; no impossible teleport; station release on interruption. Include stress cases (two agents compete, blocker, reset, full station).
6. Hand off behavior table, state diagram, observable success sample, edge-case matrix and asset/animation dependencies. Request engineering review of feasibility and use observed traces to revise.

## Behavior contract
State | entry guard | action | side effects | allowed interrupt | exit guard | next state | audio/gesture cue | failure recovery.

Register profession_id, routine_id, relation_id, character_id, location_id, rule_id, continuity_id and source version; tie transitions to before/after state in Continuity Ledger with scene_refs/shot_refs and requirement_id. Unissued IDs or missing facts remain PROPOSAL/BLOCKED; no simulated result without approved runtime test. Supply behavior contract to Cipet as world truth, not camera direction. Source: CREATIVE_STANDARDS §3, PRODUCTION_PIPELINE §§3,7–8.
