---
name: rl-environment-authoring-apps
description: Use when building an internal app for domain experts to author, preview, review, and publish runnable RL or evaluation tasks with fixtures, tools, and verifiers.
---

# RL environment authoring apps

## Put engineering complexity behind the authoring flow

Start with one domain and one complete example. Guide an expert from a task
draft to a preview, review, and a versioned runnable artifact. Keep inputs in
the expert's vocabulary. Ask for their goal, starting artifact or scenario,
allowed tools, constraints, evidence for success, and a plausible wrong
solution. Accept an optional solved example, recording, or playbook. The
engine can turn that into a demonstration when its provenance and outcome are
verified.

- For software tasks, accept a pinned project snapshot, an ordinary functional
  requirement, public setup and interfaces, and expected observable behavior.
- For physical engineering design, accept an approved CAD or simulation asset,
  required changes, units, material or geometric constraints, analysis
  settings, and measurable acceptance tolerances. Put long-running solvers
  behind a domain adapter and validate exported units and version compatibility.
- For a simulator task, ask the expert to identify what the agent sees or
  controls, what changes over time, and which outcomes matter.

## Define the app contract

1. Keep author, reviewer, evaluator, and publisher permissions explicit.
   Represent expert input as a versioned draft with linked assets. Define which
   editor fields, validation failures, and review comments a contributor can
   see. Use draft recovery and expected-revision updates.
2. Define one intermediate task model with domain, objective, capability,
   public inputs, private evidence, tool permissions, reset contract, budgets,
   success rules, adapter and dependency versions, and provenance. Keep
   domain-specific fields in validated schemas. Show authors clear messages
   and next actions for missing or inconsistent input.
3. Compile the saved revision through a domain adapter. Produce a task bundle,
   manifest, public preview, private verifier inputs, and control plan. Pin
   source assets, adapter, environment, and grader. Keep expected outputs and
   private checks out of the agent workspace and public preview.
4. Use guided templates and reusable assets. Offer draft suggestions only
   when useful, show how they were derived, and require an explicit author
   decision for suggested constraints, rewards, or acceptance criteria.
   Record important design choices without requiring an expert to edit Docker
   configuration or a raw verifier script for routine work.
5. Give authors a non-publishing trial with a worked episode, evidence view,
   and explanations for control failures. Provide an actionable review queue
   with changed task fields, artifact diffs, control results, ownership, and
   approve or request-changes actions.

## Validate, orchestrate, and publish

Validate cheaply at submit and queue build, reset and replay checks, reference
and no-op controls, plausible wrong and alternate-valid controls, and selected
model pilots as appropriate. Queue entries pin draft revision, logical job
ID, and attempt ID. Deduplicate repeated submissions, retry transient worker
failures within budget, and keep infrastructure errors distinct from valid
scores. Publish only the exact revision with valid control evidence and the
required human approval. Reject stale completion or review messages.

Store draft and run state in the database and large versioned assets and traces
in object storage as volume warrants. Expose structured status, last progress,
queue age, worker wait, failure kind, control outcomes, and linked logs by
draft revision and run. Choose a local worker for the first working slice.
Add durable orchestration or separate worker pools when retries, long jobs,
or resource contention justify them.

Keep authoring and demonstration export as related outputs with separate
eligibility. Split sibling variants by family. Label difficulty provisional
until calibrated. Feed published bundles into `rl-task-and-training-data-pipeline`
for release batches, rollout scoring, and training export. Use `task-design`,
`environment-generation`, `scoring-and-verifier-design`, and
`harbor-task-packaging` for their implementation contracts.

## Verify the first authoring slice

- Create one draft as an expert, save and reopen it, run its preview, submit it,
  approve the exact revision, and launch the exported bundle.
- Change the fixture while older validation is running. Confirm the late result
  remains associated with its earlier revision and cannot enable publication.
- Use one valid alternative and one plausible wrong solution. Inspect whether
  grader output matches the stated constraint, including boundary values and
  conversions for unit-sensitive tasks.
- Confirm that every public view and artifact excludes private fixtures,
  expected answers, and grader diagnostics that reveal hidden cases.
- Interrupt build or grading and verify recovery, retained diagnostics, and
  empty reward on an infrastructure failure. Repeat a submit and verify a
  duplicate job does not get accepted.
- Observe where the first expert needs engineering help. Simplify the form,
  template, or validation messages at that point and record the remaining
  friction before widening to a second domain.

For design, deliver the author/reviewer flow, versioned contract, adapter
handoff, status model, and implementation sequence. For implementation,
prove the complete slice and report what remains provisional.
