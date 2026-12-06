---
name: scoring-and-verifier-design
description: Use when an evaluation needs trusted pass or fail evidence, grading rules, or controls for valid alternatives and shortcuts.
---

# Scoring and verifier design

## Purpose

Own the evidence and grading contract. A verifier should test the claim using
trusted state and history, not reward a particular implementation or a hidden
requirement.

## Decide what the available evidence can prove

Map each hard requirement to the smallest trusted observation that can prove
it. Use final state for docking position and event or motion history for
collision-free travel. A pose trace is sufficient for clearance only if its
timing, geometry, and motion between samples establish the full path. When the
current evidence cannot decide a hard requirement, propose instrumentation
and a same-endpoint counterexample. Ask only if a product choice remains, such
as whether brief contact is permitted. If required evidence is absent at
runtime, report it as unscorable with a reason instead of assigning policy credit.

## Required workflow

1. Map every requirement to observable evidence. Mark evidence as final-state,
   event-history, timing, artifact, or rubric-based.
2. Choose the least subjective evaluator that can establish the requirement:
   exact comparison for known values, executable checks for state and history,
   or a validated rubric only when interpretation is unavoidable.
3. Define hard constraints, tolerances, scoring unit, aggregation, and
   diagnostics. Distinguish binary per-case credit from all-or-nothing suite
   reporting.
4. Specify how multiple valid solutions pass. Never require an unannounced
   sequence when the claim concerns an outcome.
5. Define controls and explain what each establishes:
   reference/oracle, no-op, targeted wrong, alternate valid, shortcut,
   boundary, and infrastructure-failure controls.
6. Preserve a valid zero as a scored result. Keep unscored, timeout, provider,
   setup, and verifier errors in a separate status family.
7. Validate the grader before model trials. Inspect false passes, false
   failures, edge cases, and the mapping from diagnostics to requirements.

## Required output

Return:

- requirement-to-evidence table
- evaluator choice and trusted inputs
- hard constraints and tolerances
- per-case and suite aggregation rules
- diagnostics and failure taxonomy
- control matrix with the purpose of each control
- grader-validation plan
- explicit statement of what the score supports and does not support

The output hands grading rules to `harbor-task-packaging` and calibration
controls to `benchmark-calibration`.

## Failure modes to prevent

- final state passes after a forbidden action
- a valid alternative is rejected because the grader expects one path
- an unstated requirement is checked
- a model or agent judges its own success
- infrastructure errors are counted as agent failures
- a single aggregate hides systematic case failures

## Build the grader from counterexamples

Write the evidence map before coding: public requirement, trusted producer,
scope/identity, predicate, exact boundary, and failure reason. For a temporal
gate, match by case/attempt/run ID, then order by trusted sequence or semantic
clock. “An audit happened” is insufficient if it checked a different run or
arrived after submission. Grade the qualifying evidence and terminal state
without requiring the reference's exact path.

| Requirement type | Check | Mutation that must change credit |
|---|---|---|
| Outcome only | Recompute from frozen output or trusted final state | Flip one required value with the same trajectory |
| Forbidden transition or deadline | Check complete ordered history | Insert a prohibited event or move success past the cutoff with identical final state |
| Composite engineering quality | Gate required artifact, integrity, and result first. Score eligible outputs with independently anchored metrics or a validated rubric | Missing required page scores zero even with near-perfect remaining output |
| Subjective criterion | Use anchored examples, independent ratings on a calibration set, and measured disagreement | Change only the criterion under test. Revise ambiguous anchors before release |

Run the smallest test that would fail if each predicate were removed:
reference pass, second legal pass, incorrect verdict with full evidence,
correct verdict with nonqualifying evidence, boundary just below/on/above,
no-op, and missing or corrupted trusted evidence. Keep the valid zero as
`{status: scored, reward: 0, reason: ...}`. If the evaluator cannot establish
a result because its trusted input is missing, emit an unscored error with a
null reward. Use a stable diagnostic for each decision and check that a
successful simulator run cannot write or substitute the trusted score.

## Founder-style design interview

In interview mode, ask one question at a time and let the candidate finish.
Follow their answer into a concrete interface, failure case, or verification
step. Use the review criteria after they answer or when they ask for feedback.

- **Trusted evidence.** Two traces end at the same dock pose, and one clips an obstacle
  between samples. What evidence proves which one passes?
  *After the answer.* Specify enough observability and sampling to decide the
  requirement.
- **Score semantics.** An agent finishes nine deliveries on time and violates a hard
  constraint on the tenth. How would binary and partial credit each change policy
  incentives?
  *After the answer.* Separate constraints, aggregation, and the interpretation of a
  score.
- **Ambiguity.** Two valid solutions disagree on event order at a deadline boundary.
  What does your grader do, and where is the agreed rule recorded?
  *After the answer.* Show a boundary fixture or identify the missing contract decision.
- **Control diagnosis.** The oracle passes and the no-op also passes. What artifact do
  you inspect first and what would distinguish a bad fixture from a permissive
  assertion?
  *After the answer.* Give the first check and a discriminating negative control.
- **Missing evidence.** The required event log is truncated, but the final state looks
  right. What status and evidence do you return?
  *After the answer.* Explain the impact on scoring, aggregation, and retry eligibility.
- **Grader change.** A verifier fix retroactively changes some results. When can you
  rescore stored artifacts and when do you need fresh attempts?
  *After the answer.* Name version lineage, evidence sufficiency, and how you compare
  reports.

## Reference patterns

Study the verifier and qualification artifacts in [Warehouse Frontier Bench](https://github.com/mmandapa/warehouse-frontier-bench),
the event-aware evaluator in [Realtime-Bench](https://github.com/RealtimeAgents/Realtime-Bench),
and the gated plus weighted scoring described for [PED-Bench](https://fireworks.ai/specialized-intelligence-index/benchmarks/engineering-design/ped-bench).
