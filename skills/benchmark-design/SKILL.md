---
name: benchmark-design
description: Use when a benchmark brief leaves the capability claim, suite composition, or interpretation of the score undecided.
---

# Benchmark design

## Purpose

Own the suite-level decision: what capability the benchmark claims to measure,
which world makes that capability necessary, which task families provide
complementary evidence, and what the final score can support.

Use this skill for benchmark briefs and suite decisions. Use `task-design` for
one independently runnable task, `scoring-and-verifier-design` for evaluator
rules, and `benchmark-calibration` for pilot results.

## Decide what the score should measure

Read the brief, relevant repository material, and existing results. Identify the
real failure, observable behavior, target setup, and decision the score will inform.

- If those inputs settle the claim, start the design. An existing suite fixes
  the world when the user asks to keep it. Compare evidence or protocol designs
  within that world.
- If different plausible claims would change what earns credit, ask one
  question naming that choice. For an existing incident suite, ask whether the
  score should prioritize diagnosing and repairing the incident or judging
  whether its evidence is trustworthy. For a broad brief, ask for one recent
  agent decision the user wanted made differently.
- If the user is unsure, offer two or three interpretations with example
  decisions and recommend one. If they ask you to proceed without questions,
  choose a provisional claim, say how the alternative would change grading,
  and develop the shared protocol. Mark case mappings pending when the cases
  are unavailable.

Generate mechanics, fixture ideas, score controls, and implementation defaults
yourself. An agreed claim and intended score use are enough to begin.

## Required workflow

1. State the capability claim in observable terms. Include the information
   available to the agent, constraints, decision horizon, and what success
   would mean outside the benchmark.
2. Separate documented failures from hypotheses about a capability gap. For
   every hypothesis, state what pilot evidence would confirm, weaken, or refute
   it.
   For an experimental or autoresearch brief, list competing explanations for
   a promising result (noise, leakage, confounding, regression, or genuine
   improvement) and the finite-budget experiment that would distinguish them.
3. If the world is open, invent at least three materially different candidate
   worlds. If it is fixed, compare plausible task-family or protocol designs. For each,
   describe the real workflow, expert decisions, consequential constraints,
   observable evidence, plausible shortcuts, verifier quality, implementation
   cost, and difficulty-tuning levers.
4. Compare candidates explicitly on realism, claim fit, shortcut resistance,
   verifier credibility, implementation cost, and tunability. Pick one and
   explain why the strongest alternative lost.
5. Decompose the selected world into complementary task families. Each family
   must add evidence that the others do not. Do not make three cosmetic
   variants of one decision.
6. Define controls and protocol: reference, no-op, targeted wrong, alternate
   valid, boundary cases, held-out splits, case weights, repeated attempts,
   resource budgets, and the scoring unit.
7. Explain what a score supports and what it cannot establish. Preserve
   unscored infrastructure failures separately from valid zero results.
8. Mark checks as exercised, partially exercised, or unrun. Do not imply that
   an unrun isolation, fairness, grader, or pilot check supports the claim.

## Choose a world by testing its decision

1. Write the decision as a fork: “After seeing **X**, choose **A** or **B**
   before **Y**. Getting it wrong costs **Z**. The verifier independently sees
   **E**.” If the decision survives swapping the domain nouns, go back to
   a real artifact such as a work order, incident timeline, or test report.
   Map one fact from that artifact to an observation, one to a constraint,
   and one to a scoring check. Label any simulator simplifications.
2. Draft two cases with identical tempting first observations and opposite
   defensible actions. Name the smallest permitted observation that separates
   them, its cost, and when it arrives. If no public experiment or robust
   action can resolve the fork in time, repair the episode. If cheap metadata
   resolves it, the task tests lookup. If the initial headline suffices,
   add a matched counterexample before expanding the suite.
3. Eliminate candidates with unfair decisions or unverifiable outcomes before
   weighing realism, cost, or polish. Among the survivors, prefer the world
   where a single simple simulator can capture the causal difference; spend
   complexity on the decision boundary, evidence, or clock.
4. Give each family a different error signature. For each claim-to-case row
   record `decision → fixed controls → changed factor → discriminating
   observation → scored event/artifact → result that weakens the claim`.
   For example, fixed probe order matching adaptive probes weakens a claim
   about experiment selection even if both pass a final verdict task.

For promising early throughput gains, compare three mechanisms:

- **Document rendering** has a release gate where dropped output can look like
  faster work. Compare paired cold replays and reconcile source-page identity
  with output. Cheap to simulate and easy to verify.
- **Print production changeover** must distinguish faster setup from a batch
  that produces more rejects. Track accepted sheets and destructive sampling
  against a finite stock of test material. A simulator needs a credible model
  of drift across the run.
- **Transit schedule adjustment** must distinguish true headway improvement
  from an easy traffic window or buses turning short. Compare matched periods
  and trip completion. Strongest alternative for a claim about delayed
  downstream harm, but independent traffic and travel-time variation add
  unnecessary implementation effort for a first test of evidence selection.

Select rendering for the first slice. Reuse the workflow for **screening**
(choose a discriminating run, evidenced by probe and its result),
**qualification** (promote or hold, evidenced by matched workload and output
fidelity), and **rollout monitoring** (rollback before customers receive bad
outputs, evidenced by event time and delivered pages). Scope the first claim to
qualification under fixed credits. Only promote the other families into the
suite when they distinguish real failure modes in pilots.

## Decide the protocol before running models

Group cases by mechanism and workload lineage before splitting. Keep matched
pairs together and keep related siblings across seeds in one split. Choose
family weights for the claim (equal mass per family is a reasonable default if
they matter equally), then case weights inside each family. For repeats,
average scored attempts within each case before weighting cases. Predeclare
what coverage is sufficient to report a score and what missing attempts make
it provisional. Report scored and planned denominators. Compare policies on
the same case IDs and summarize variation by case group, not as independent
repeats. Keep development pilots separate from confirmation; a suite changed
after seeing held-out traces needs a fresh confirmation split.

## Design for strong models

Inspect strong-model traces, submitted programs or artifacts, and verifier
outcomes before strengthening an existing benchmark. Identify the winning
strategy and the conditions that make it sufficient. For a new benchmark,
label the strongest expected strategy as a hypothesis.

Write five fields for each task family: **capability and observable behavior**,
**strongest plausible strategy and convincing shortcut**, **exact case
where the shortcut fails or loses value**, **feasible public-information
alternative under the stated tools and budget**, and **verifier evidence
plus matched comparison that helps explain failure**. Tie each constraint to
the decision it changes. Extra files, larger maps, and tighter time budgets
need their own measurement rationale. Use the [Warehouse and Realtime source
notes](../../references/source-notes.md) for reference patterns where this
pack is available. Hand off the frontier pilot to `benchmark-calibration`.

## Creative standard

An underspecified request such as “measure whether an agent can run a reliable
investigation when an early result may mislead” must produce three realistic
worlds before selecting one. A generic puzzle, lookup exercise, or warehouse
reskin fails. The chosen world must have expert decisions, changing or hidden
state, meaningful tradeoffs, and evidence the verifier can observe without
trusting the agent's story.

For the selected world, write one complete episode from the agent's point of
view: what it sees, what it can do, how the world changes, and how a strong
solution differs from a convincing weak strategy. Show how the same setting
supports several task families and give an engineer enough detail for a first
vertical slice. Include a second worked example outside warehousing when the
brief is general.

## Deliverable

Return a benchmark brief containing:

- capability claim and non-claims
- three candidate worlds and a comparison table when the world is open, or a
  comparison of relevant task-family or protocol designs within a fixed world
- rationale for the selected world or fixed-world design
- claim-to-case and task-family map
- controls, splits, weights, repeats, budgets, and protocol
- score interpretation and known limitations
- pilot questions and falsification evidence
- exercised, partially exercised, and unrun checks
- handoffs to `task-design`, `scoring-and-verifier-design`,
  `evaluation-isolation-and-guardrails`, and `harbor-task-packaging`

Do not claim that a network, isolation, or offline control exists until the
selected runner's configuration and mounted files have been inspected.

## Founder-style design interview

In interview mode, ask one question at a time and let the candidate finish.
Follow their answer into a concrete interface, failure case, or verification
step. Use the review criteria after they answer or when they ask for feedback.

- **Capability claim.** Your suite score rises after a prompt change. What competing
  explanations would you rule out before attributing the increase to the target
  capability?
  *After the answer.* Name a matched comparison and what result would change your claim.
- **World selection.** Two worlds expose the same decision. Why build one first, and
  what evidence would make you switch?
  *After the answer.* Compare realism, observability, implementation cost, and what each
  world could falsify.
- **Score aggregation.** One family has 100 near-duplicate cases and another has 10
  distinct cases. How does the final score weight each, and what decisions does that
  weighting support?
  *After the answer.* Specify aggregation, denominator, and family-level reporting.
- **Coverage and generalization.** All hard cases come from a single template. What
  would you hold out, and how would you tell coverage gaps from model variance?
  *After the answer.* Name the split unit, coverage cells, and repeat design.
- **Validity under change.** The strongest model passes every pilot by using one fixed
  rule. What would you test before adding difficulty?
  *After the answer.* Propose a contrast case where the rule and intended decision
  diverge.
- **Release decision.** The team can afford either more distinct cases or more attempts
  per case. How do you decide, and what uncertainty remains at launch?
  *After the answer.* Tie the choice to the intended use and evidence from a small
  pilot.

## Reference patterns

Use the public [Warehouse Frontier Bench](https://github.com/mmandapa/warehouse-frontier-bench)
as the primary worked example. Its Recovery, Calibration, and Dispatch tasks
illustrate distinct decisions within one world. Use [Realtime-Bench](https://www.steadyworks.ai/research/realtime-bench)
for evolving environments and timing-sensitive evidence, and [PED-Bench](https://fireworks.ai/specialized-intelligence-index/benchmarks/engineering-design/ped-bench)
for realistic deliverables with gated and weighted scoring.
