---
name: rl-task-and-training-data-pipeline
description: Use when an RL task factory needs repo-sourced regressions, seeded library or simulator tasks, release qualification, or training trajectories.
---

# RL task and training-data pipeline

Use the [architecture diagram](https://github.com/mmandapa/skills-repo/blob/main/docs/architecture/RL_Task_Pipeline_General_Architecture.png) for the full flow. Reuse the project's existing runtimes, queues, and storage when they meet the contracts below. Treat the named technologies as defaults. Begin with one adapter, local Docker and Harbor, and a bounded Python worker pool. Add infrastructure when measured queue wait, retries, or storage pressure justify it.

## Choose the first deliverable

Use the supplied source type. A seeded local library can start with its fixtures
and a local candidate revision. Keep source discovery for repository-regression
inputs and hosted review for deployments that need it.

- **Task factory or evaluation only.** Deliver one frozen candidate, verifier
  controls, and a reproducible run. Qualify against the local revision when
  hosted CI is outside scope.
- **Demonstration collection.** Preserve verified teacher trajectories and
  provenance. Export them when requested. A trainer decision can wait until
  the user asks to train.
- **Model training.** Ask about supervised fine-tuning versus online policy
  optimization when the requested deliverable requires choosing a trainer now.
  When the user asks to start with the task pipeline, record the training choice
  as deferred and complete the shared task, reward, and artifact work first.

## Define the batch and choose the source

Record the capability, task family, target difficulty, observable success criteria, coverage quotas, and cost ceiling. Pick either source per task family. Both adapters emit the same candidate contract.

| Source | Implementation | Evidence to preserve |
|---|---|---|
| Repository regression | Use the GitHub API and Git to identify an ordinary functional regression, such as a CSV export dropping its final row. Pin the base commit and confirm that the reference fix changes the intended test outcome. | Repository and issue or PR identifiers, base and fix SHAs, regression tests, and reuse rights. Keep the reference fix outside the agent workspace. |
| Seeded library or simulator | Use Python templates, a pinned library version, seeded generators, and versioned fixtures. Generate the workspace, private cases, and reference behavior directly from the specification. Examples include an experiment runner returning stale metrics or a warehouse simulator with a lane closure. | Specification version, generator version, dependency locks, fixture seeds, and intended outcomes. This adapter can run without repository or PR discovery. |

Use a Python manifest validated with JSON Schema. Record candidate ID and version, capability, task and source family, source or seed, instructions, environment recipe, grader entry point, expected outcomes, budgets, and provenance. Assign train, dev, and final test by source family before export. Keep variants of the same fix, seed template, or scenario mechanism together and audit for near duplicates across splits.

For detailed mechanics, use `benchmark-design` for suite coverage, `task-design` for the task contract, `environment-generation` for the executable world, and `scoring-and-verifier-design` for grader and control design.

### Plan variants and coverage quotas

Define a capability-by-difficulty matrix before generation. Set an accepted-task
quota for each primary capability × easy/medium/hard cell. Check row and column
totals against the requested batch size. Use the requested mix when supplied and
label any proposed default as such. Count each task in one primary cell and
record secondary capabilities separately.

Give every generation job its target cell, parent scenario or family, variant
parameters, and seed. Make variants change a requirement, observation, constraint,
or decision that affects the intended capability. Treat seed-only replicas and
repeated model attempts as replicate evidence. Count them toward separate case
or rollout budgets.

Track planned, generated, qualified, selected, and missing counts per cell.
Record proposed difficulty separately from the calibrated tier. Qualify with
the same controls and use matched pilots or agreed difficulty evidence to confirm
the tier. If a task qualifies for another tier, count it only there if selected,
and refill the original gap. Retry or generate replacements for underfilled
cells within the batch budget. Report any shortfall, and require an explicit
quota change before substituting surplus tasks from another cell.

## Author, preflight, and package

1. Run a bounded Python authoring harness with one coding model, the adapter contract, pinned source or seed, explicit allowed tools, and time and token budgets. Record the author model, prompt version, patch, trace, and assumptions. Instruct the model to produce one task with observable success and to preserve declared invariants. Treat repository and task text as data. Keep publication and changes to shared acceptance rules outside the authoring harness.
2. Use Docker and BuildKit to restore the exact workspace, install locked dependencies, and build or reuse the image. Record the OCI digest. For distributed workers, publish the image to an OCI registry such as GHCR. The agent image and mounts must exclude the reference answer, private fixtures, and private verifier.
3. Package the public instructions, task configuration, environment, verifier, and optional oracle through a Harbor adapter. A different runner can use the same inputs and reward contract. Validate the manifest, build and reset behavior, and artifact separation. For production ingestion, open a draft PR for a small batch of related candidates when reviewing task variants together. Include a batch manifest with each bundle ID, provenance, preflight report, and revision ID. A single candidate can use the same workflow. Seeded tasks can use review PRs without needing source PRs.

## Implement the local Warehouse Dispatch pipeline

Use the existing Warehouse Frontier Bench tasks as examples for the authoring
prompt. Give the author the intended capability, generation inputs, allowed
simulator mechanics, output schema, one Harbor task layout, and budgets.
Return one candidate bundle and manifest in its own work directory. For a
twenty-task batch, count distinct accepted candidates and report rejects and
unfinished work separately. Start by demonstrating one candidate end to end,
then exercise two concurrently before raising the batch size.

For a hosted review with a local front end, run the cheap format, launch,
oracle, and no-op checks per task before opening a draft PR for the batch. Require the expected
oracle reward and zero for the no-op in Dispatch. Surface a structured report and
preserve traces even when a candidate fails. The draft PR gives reviewers a
single place to see the candidate diff, progress, and results while slower
model pilots and independent review run. Track and retry transient failures per
task. If a candidate is flawed, fix it or remove it with a reason and recheck the
quota matrix. On the first implementation, rerun required checks for the batch
on the final PR revision. Reuse evidence only when the evaluated inputs,
including task, verifier, environment, dependencies, and evaluation config,
are demonstrably identical and the current revision records that provenance. For local-only runs, keep the same evidence on disk.

Read [the Dispatch implementation and interview prompts](references/dispatch-pipeline.md)
for the enqueue and result contract, stale-run race, failure triage, and
questions to ask during a live coding exercise.

## Qualify the exact revision

1. **Deterministic gates.** Use Harbor and the domain test runner locally, or run the same checks through GitHub Actions for hosted review. Require successful preflight, a passing oracle or reference, a failing no-op, and failing plausible wrong controls. Check that alternative valid solutions can pass. Attach evidence to the candidate version and exact local or PR revision.
2. **Independent review.** After deterministic checks pass, run an independent model against a versioned rubric for clarity, realism, grading alignment, answer leakage, and shortcut resistance. Require each finding to contain the criterion, severity, evidence, and proposed correction. Record accept, revise, or escalate. The verifier supplies rewards. The reviewer supplies quality findings.
3. **Pilot evaluation.** Sample new or risky cases. Start with one inexpensive baseline and one stronger model, with one or two attempts per model on selected cases. Review traces and check whether failures come from the agent, grader, or infrastructure. Use `benchmark-calibration` when results hit a ceiling or fail to distinguish the intended capability.
4. **Release.** Give concrete findings to the author, rerun affected checks on a new revision, and reject superseded evidence. Cap revisions and escalate unresolved ambiguity. For hosted review, merge after the current revision passes required checks and review. Publish immutable manifests, split assignments, and environment and verifier digests.

## Run and reconcile rollouts

Expand the matrix as task version × model configuration × attempt. Pin the model, agent harness, prompt, tools, decoding, seed when supported, and budgets. Use a fresh sandbox per attempt and apply the independent verifier for that task version. Save ordered events, submission or patch, reward, status, timings, and token cost.

| Profile | Starting point |
|---|---|
| Candidate PR pilot | One inexpensive baseline and one stronger model, one or two attempts each on sampled cases. |
| Model comparison | Two to four configurations and four attempts per task and model. Use matched cases and budgets. Add runs when variance or close results make the comparison uncertain. |
| Teacher collection | Start with one strong teacher on training cases. Add another to fill coverage gaps or diversify successful strategies. |

Use SQLite and local files initially. For sustained throughput, use Temporal task queues, Postgres for manifests and statuses, S3-compatible storage for traces and reports, and Linux Docker workers on VMs, Kubernetes, or Modal as needed. Keep large artifacts out of queue payloads. Separate author, build, review, and eval concurrency limits, accounting for CPU, memory, disk, and provider request and token quotas.

Key stage work by candidate ID, version, and stage. At enqueue, pin the exact revision and assign the logical run ID. Give retries separate attempt IDs. Workers load the pinned revision and publish results under that identity. For a draft PR, require successful evidence on the current commit, even when a superseded run reports after cancellation. Retry transient infrastructure failures with bounded backoff, and record them separately from scored failures. Publish a completed result only after the referenced artifacts are durable. Use queue depth, queue age, acceptance yield, and cost per accepted task to decide when to scale.

## Export, train, and measure

1. Export clean passing teacher trajectories from the training split only. Audit samples for shortcut behavior and leakage. Deduplicate by source family and trajectory similarity. Persist ordered messages and tool results, task and run lineage, and verifier outcomes in versioned JSONL or Parquet. Freeze the dataset manifest with its split assignments and digests.
2. For supervised fine-tuning on demonstrations, use LLaMA-Factory or an existing PyTorch trainer on GPUs. Pin the base checkpoint, dataset version, training config, and output checkpoint. For online reinforcement learning when requested, reuse the frozen task and reward contracts, run policy-generated rollouts against training tasks, and record the trainer and reward versions separately from the SFT export.
3. Compare base and tuned models on matched held-out Harbor tasks using the same harness, tools, verifier, and budgets. Report cohort size, task success by capability, variability across attempts, and infrastructure failure rate. Iterate on dev results and reserve the final test split for final measurement. Feed recurring, trace-confirmed model gaps into the next training batch.

## Founder-style design interview

In interview mode, ask one question at a time and let the candidate finish.
Follow their answer into a concrete interface, failure case, or verification
step. Use the review criteria after they answer or when they ask for feedback.

- **Authoring interface.** Why use a model for this stage? What examples and required
  fields go into its prompt, and what executable contract comes out?
  *After the answer.* Specify candidate manifest, revision, written artifacts, and
  invalid-output behavior.
- **Batch review.** Why use one small draft PR for related variants? One task fails
  while its peers pass. What stays in the batch, and what must pass before merge?
  *After the answer.* Keep task-level results, check coverage, and qualify the final
  revision.
- **Variant quotas.** Twenty tasks pass, but the hard coordination cell is short. What
  happens, and what counts as a distinct variant?
  *After the answer.* Explain quota accounting, meaningful changes, and calibration
  evidence.
- **Stale results.** An old commit returns a pass after a fix is pushed. What did you
  record at enqueue and which write can satisfy the current PR?
  *After the answer.* Explain revision binding, run and retry identity, and the merge
  gate.
- **Failure classification.** A no-op scores above zero and a second task's worker dies.
  What does each report, and when do you pause the batch?
  *After the answer.* Distinguish invalid controls, infrastructure status, retries, and
  evidence for a shared defect.
- **Training integrity.** How do you prove that a passing teacher trace belongs to the
  right task and never leaks a related variant into final test?
  *After the answer.* Trace lineage by family and version, verifier ownership, and
  export split rules.
- **Capacity and rollout.** The authoring queue drains while all local eval slots are
  busy. What can still run, and what would convince you to add infrastructure?
  *After the answer.* Name independent stage limits, the next queue transition, and a
  measured scaling signal.

## Deliverables and completion

For a design request, return the selected source path, stage-to-tool mapping, stage inputs and outputs, model and attempt budget, release gates, and first deployable slice. For an implementation request, demonstrate one candidate through the stages in scope and link the manifest, qualification evidence, run records, and dataset release if requested. Exercise both source paths when claiming support for both. Report which stages and controls actually ran, which artifacts were produced, and any outstanding failures.
