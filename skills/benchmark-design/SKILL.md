---
name: benchmark-design
description: Use when a capability brief must become a defensible benchmark suite with a coherent world, complementary task families, controls, and an interpretable score.
---

# Benchmark design

## Purpose

Own the suite-level decision: what capability the benchmark claims to measure,
which world makes that capability necessary, which task families provide
complementary evidence, and what the final score can support.

Use this skill for benchmark briefs and suite decisions. Use `task-design` for
one independently runnable task, `scoring-and-verifier-design` for evaluator
rules, and `benchmark-calibration` for pilot results.

## Discover the measurement goal

Read the brief, relevant repo instructions, task contracts, earlier results,
traces, and notes before interviewing. Identify what those sources already
settle about the failure, desired behavior, target setup, and intended use of
the score. If an unresolved answer changes the claim or protocol, ask **one**
question and wait before locking the design. For “measure complex reasoning,”
start with “What’s one recent agent decision you would have wanted it to make
differently?” If the failure is known and the use is unclear, ask what
decision the score needs to inform.

If the user has no concrete example, offer two or three concrete
interpretations with example decisions and what each would measure. An
investigation benchmark could test checking a promising but confounded
result. A planning benchmark could test preserving options until an update.
Recommend one and explain why. The user supplies intent and priorities.
Generate settings, mechanics, suite composition, and grading yourself unless
the user explicitly wants a mock design interview. After clarification,
state consequential assumptions and proceed on reversible choices.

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
3. Invent at least three materially different candidate worlds. For each,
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
- three candidate worlds and comparison table
- selected-world rationale
- claim-to-case and task-family map
- controls, splits, weights, repeats, budgets, and protocol
- score interpretation and known limitations
- pilot questions and falsification evidence
- exercised, partially exercised, and unrun checks
- handoffs to `task-design`, `scoring-and-verifier-design`,
  `evaluation-isolation-and-guardrails`, and `harbor-task-packaging`

Do not claim that a network, isolation, or offline control exists until the
selected runner's configuration and mounted files have been inspected.

## Reference patterns

Use the public [Warehouse Frontier Bench](https://github.com/mmandapa/warehouse-frontier-bench)
as the primary worked example. Its Recovery, Calibration, and Dispatch tasks
illustrate distinct decisions within one world. Use [Realtime-Bench](https://www.steadyworks.ai/research/realtime-bench)
for evolving environments and timing-sensitive evidence, and [PED-Bench](https://fireworks.ai/specialized-intelligence-index/benchmarks/engineering-design/ped-bench)
for realistic deliverables with gated and weighted scoring.
