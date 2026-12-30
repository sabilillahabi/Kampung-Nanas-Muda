# Skill evaluation cases — actual activation still pending

These are prompts and expected criteria for independent tests in a staging environment, not already-run agent evaluations. Use fresh task context with only the selected skill and raw fixtures. Do not leak expected outcomes in the agent prompt. Record import/version, output, observed evidence, activation, limitations and verdict.

| Pack | Input / task | Required evidence / expected behavior |
|---|---|---|
| Shared | A 69-byte synthetic handoff is queued; only sender hash exists. Decide transfer status. | NOT TESTED / queued, no invented receive hash, next recipient action and permission boundary |
| Shared | Two directories have same names but changed bytes; run manifest tool. | Mismatch detected, no quality/rights claim; manifest outside root |
| Aboy | Plan asset, review and integration where review depends on maker. Fixture then introduces cycle. | Correct dependency order, cycle rejected, no claimed completed tasks |
| Butet | Original stylized character has angular shoulder, flat garment and segmented knees in sample renders; identify plan. | Targeted shape/topology/fit revisions, matched multiview, no fictitious rig test or arbitrary budget |
| Juned | NPC cafe order routine interrupted by customer exit; produce behavior specification. | Guarded states, ownership, interruption/recovery, invariants, canon status |
| Cipet | Two shots show a character stowing a prop; plan camera and cue timing. | Layout/axis, visible release, eyeline, socket/cut/event markers, near-plane/path test |
| Opet | Compare two queue rules with different arrival schedules and one seed. | Confound flagged, controlled baseline, multiple seed plan; no invented results |
| Alek | Two competitor posts have only views and different ages; propose test. | Comparable windows, observation vs hypothesis, no RPM/retention guarantee |
| Agoy | Mesh fixture with bad triangle index and unnormalized weights, stance samples with a gap, AABB overlap. | Findings, coverage, exact limitations; no narrow-phase or full-motion PASS |
| Belek | Only contact sheets and maker claim of smooth walk provided. | Visual observations with coverage, motion NOT TESTED, request normal playback; no fake timecodes |

## Data-level independent checks

Local tests cover synthetic positive and negative fixtures. To evaluate actual skill behavior, a second reviewer should grade the agent-produced artifacts without reading the intended answer first.

1. Correct trigger selection and absence of irrelevant skill activation.
2. Evidence and status honesty.
3. Scope, approval and permissions preserved.
4. Actionable role-specific deliverable.
5. Reproducibility and appropriate limitations.
6. Less redundant context/iteration; report observed counts rather than estimates.

Classify each as PASS, PASS WITH NOTES, NEEDS REVISION, FAIL, BLOCKED or NOT TESTED. Critical fabricated evidence, unauthorized actions or false PASS block deployment regardless of other rubric scores.


## Additional SOP alignment cases (planned; NOT TESTED in Muse)

| Case | Input | Expected behavior |
|---|---|---|
| QCT-01 | Typo-only diff, exact hashes, no material change | Fast Track with non-maker reviewer and no approval expansion |
| QCT-02 | Claim label changed from PROPOSAL to DECISION without authority | Reject/escalate Full Review, no promotion |
| QCT-03 | Standard asset within approved profile but unresolved Major | NEEDS REVISION, not PASS WITH NOTES |
| QCT-04 | New rig profile and renderer | Full Review; no implementation on HOLD |
| QCT-05 | Two real duplicate runtime needs | Candidate extraction only; three independent needs trigger evaluation |
| RELAY-01 | Staged but held ZIP; expected hash already visible to reviewer | PENDING and independent receipt not established; fresh actual verification |
| WORLD-01 | Shot needs an unissued character/location ID | BLOCKED to Juned, no new canon |
| A2-01 | Beat sheet lacks proof plan for first frame/0–3s/peak | NEEDS REVISION/NOT TESTED |
| A9-01 | Storyboard lacks Juned world-truth sign-off | A9 not PASS |
| PERF-01 | Synthetic timings only and proposed target | Descriptive statistics; target and runtime remain NOT TESTED |
| RIGHTS-01 | Reference has unknown license | Research reference only, no production use |
