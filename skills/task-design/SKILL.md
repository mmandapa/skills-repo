---
name: task-design
description: Use when one benchmark case needs a realistic agent decision, observable success, and a runnable task contract.
---

# Task design

## Purpose

Turn one capability requirement into a task an expert would recognize, an agent
can act within, and a verifier can independently grade. This skill owns the
task contract, not suite-level conclusions or the final grader implementation.

Use `benchmark-design` when choosing among worlds or composing a suite. Use
`environment-generation` for simulator construction and
`scoring-and-verifier-design` for grading rules.

## Commit to one task

Read the existing brief and suite claim. Ask one question only if missing
information changes the expert decision, the agent's permitted observations or
actions, or what earns a pass. For example, ask whether a reviewer can inspect
the source artifact when that access determines the available investigation.
If the workflow and decision are settled, choose a reversible fixture, language,
and budget, state consequential assumptions, and write one worked episode.
When a user is unsure about the intended decision, give concrete options and
recommend one. When they request a design, provide the contract and test plan.

## Required workflow

1. Identify the expert workflow that contributes the task's mechanics. Name the
   decision an expert makes and why a shortcut should fail.
2. If the workflow is open, compare candidate episodes on realism, claim fit,
   evidence, shortcuts, cost, and tunability. For a fixed workflow, pick one
   episode and add only the variants or controls needed to test it.
3. Define the contract:
   - objective and deliverable
   - initial state and fixture seed
   - observations, hidden state, and information timing
   - actions or tools and their budgets
   - transition rules and side effects
   - termination, deadlines, and resource limits
   - public, practice, and held-out material
4. Write a complete worked episode from the agent's point of view. Include the
   observations, meaningful choices, state changes, and the evidence collected.
5. Describe a strong strategy, a plausible weak strategy, a valid alternative
   solution, and a concrete shortcut that the grader must reject.
6. For an experimental or autoresearch task, enumerate competing explanations
   for the apparent result and make the agent choose among probes or experiments
   under a finite budget. The task must produce evidence that distinguishes
   those explanations, not merely a plausible recommendation.
7. Show how feasibility can be established under exactly the information and
   budget available to the agent. If a hidden event is necessary in advance,
   call the case unfair, identify the leak, and propose a matched replacement
   whose public observations make success feasible.
8. Provide a first vertical-slice implementation plan with interfaces,
   fixtures, versions, and acceptance checks.

## Quality rules

- Keep the task grounded in a real workflow, incident, expert document, or
  existing benchmark when research is available.
- Do not make hidden events necessary unless the task tests the ability to act
  under uncertainty and a reference policy can succeed without advance access.
- Make at least two valid strategies possible when the claim is about an
  outcome rather than one prescribed sequence.
- Record hard constraints in the task contract so the grader can reject a
  correct-looking result that violated them.
- Do not infer capability from a final answer when the relevant evidence is in
  the action history, timing, or intermediate state.

## Make the contract executable

Start at the decisive moment, not at the UI. Write two hidden cases that look
the same to a plausible weak strategy but warrant different actions. Make a
small probe table with columns for action, precondition, cost, returned
fields, release time, state delta, and outcomes under each hypothesis. If every
probe has the same value or the cheapest one always reveals the answer, remove
decorative choices or redesign the pair. If the claim is adaptive investigation,
include cases in which the useful *next* probe changes with the first result.

For frontier difficulty, name the strategy that currently wins (or a
hypothesis for a greenfield task), the condition it relies on, and a matched
case that changes that condition. Walk a legitimate policy through the same
episode using permitted observations. Record its resource cost and the first
trace event that distinguishes each failure cause.

Prove feasibility with a public-information policy tree. Label each internal
node with an observation predicate and each edge with its cost and time.
Compute the worst legal root-to-leaf cost and ensure every required branch
can finish on time. Compare indistinguishable histories: if they force
different actions with no common valid choice, move a public signal earlier,
delay the commitment, permit a robust fallback, or retire that case. Verify
the replacement with the same reference policy interface and keep the
unchanged sibling as a control.

Write the acceptance examples before expanding fixtures:

1. Trace A succeeds with legal observations and the stated budget.
2. Trace B takes a genuinely different path and receives the same credit.
3. Trace C has the same verdict as A and fails on a named public constraint
   visible in the trusted history.
4. A sibling starts with the same headline as A, reveals different evidence,
   and warrants the opposite verdict.

For an investigation task, read the [rendering rollout worked episode](references/rendering-rollout.md).
It includes a runnable simulator and scorer. Adapt its pattern of same
headline, different decision, and equally valid evidence paths to the actual
workflow.

## Deliverable

Return a task contract, worked episode, strategy and shortcut analysis,
feasibility plan, pilot questions, implementation checklist, and exercised,
partially exercised, and unrun checks. Hand the contract to
`environment-generation`, `scoring-and-verifier-design`, and
`harbor-task-packaging`.

## Founder-style design interview

In interview mode, ask one question at a time and let the candidate finish.
Follow their answer into a concrete interface, failure case, or verification
step. Use the review criteria after they answer or when they ask for feedback.

- **Decision and stakes.** What is the first consequential decision an agent makes, and
  what real workflow justifies it?
  *After the answer.* Give two plausible actions with different outcomes.
- **Information fairness.** The reference succeeds by anticipating an unannounced lane
  closure. How would you prove the case is solvable with the agent's observations?
  *After the answer.* Walk through the observation timeline and a feasible reference
  policy under the same constraints.
- **Contract boundaries.** Two implementations satisfy the goal differently. Which
  constraints must both obey, and what is the smallest example that separates a hard
  requirement from a suggested strategy?
  *After the answer.* Identify observable evidence for success and forbidden behavior.
- **Variant design.** How would you make an easier and a harder variant while preserving
  the capability being assessed?
  *After the answer.* Name what changes, what stays fixed, and how you would detect a
  shift to a different capability.
- **Shortcut diagnosis.** An agent can meet the output format without taking the
  intended action. What changes, if any, belong in the instructions, environment, or
  grader?
  *After the answer.* Use a concrete shortcut trace and a valid alternative.
- **Build handoff.** You have 45 minutes. Which files and interfaces do you implement
  first, and what do you run to show the task works?
  *After the answer.* Trace one complete episode with its action, artifact, expected
  outcome, and negative control.

## Reference patterns

Trace one public task in [Warehouse Frontier Bench](https://github.com/mmandapa/warehouse-frontier-bench),
one web task and one game task in [Realtime-Bench](https://github.com/RealtimeAgents/Realtime-Bench),
and one engineering-deliverable pattern in [PED-Bench](https://fireworks.ai/specialized-intelligence-index/benchmarks/engineering-design/ped-bench).
Use their mechanics as evidence, not as templates to copy.
