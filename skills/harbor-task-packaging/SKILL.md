---
name: harbor-task-packaging
description: Use when a task must run as a Harbor package, preserve a private verifier or oracle, or pass package qualification.
---

# Harbor task packaging

## Purpose

Turn a task and its evaluator into a runnable, inspectable package. This skill
owns packaging and qualification; it does not invent the world or decide what
the suite-level score means.

## Choose the packaging target

Inspect project locks, passing examples, and the intended runtime. For a design
with no Harbor version, give the folder layout and artifact contracts, mark
version-specific commands provisional, and identify what to verify before the
build. For a runnable package, resolve and pin the exact Harbor version and
provider. Ask only if a deployment constraint makes the supported choices
meaningfully different. For no-egress targets, account for pre-staged images,
dependencies, and private fixtures in the qualification plan.

## Required workflow

1. Start from the approved task, environment, and scoring contracts. Do not
   invent hidden requirements while packaging.
2. Define the package layout: task metadata, instructions, environment image
   and workspace, policy or agent interface, verifier, fixtures, controls,
   result paths, and manifests.
3. Keep agent build context separate from verifier build context. Never copy
   oracle code, private fixtures, provider credentials, host authentication,
   or repository access into the agent image.
4. Encode public practice material and held-out material as separate inputs.
   Pin task, environment, fixture, verifier, and runner versions.
5. Set explicit process, memory, CPU, wall-time, child-process, file-size, and
   request-size limits. Record the resolved values.
6. Add qualification controls: oracle/reference, no-op, targeted wrong,
   alternate valid, boundary, and infrastructure-failure cases.
7. Run lint and the smallest meaningful end-to-end qualification. Save control
   results, task checksums, diagnostics, manifests, and exact commands.
8. Hand off the frozen package to `benchmark-calibration`,
   `offline-replay-and-failure-analysis`, and `eval-framework-design`.

## Guardrails

- Preserve all attempts, including infrastructure failures.
- Version any package change observed after model trials and separate its
  results from the original package.
- Treat a valid reward of zero differently from a launch, setup, provider, or
  verifier error.
- Do not publish a score without the package identifier and control evidence.

## Package and qualify in order

1. Pin the Harbor version and provider, inspect installed help/config, and
   start from a passing task on that version. Make an inventory of where
   `instruction.md`, `task.toml`, agent build context, solution, and
   `tests/test.sh` or equivalent are materialized. Compare the submitted
   path in the instruction, export list, and verifier import. Package trusted
   fixtures and code on the verifier side.
2. Where the runner supports a separate verifier, set its own baseline
   mounts and network policy and allowlist exported artifacts. Current Harbor
   examples use `[verifier] environment_mode = "separate"` and a
   `[verifier.environment]` block. Check the pinned version before adopting
   these fields. An artifact crossing the boundary remains untrusted.
   Validate type, size, expected relative path, and schema before use.
3. Run the frozen oracle and no-op through the real harness, then each legal
   alternative, targeted wrong submission, and injected verifier failure.
   Inspect the exact reward file and trial status for each. The conventional
   shell verifier publishes `/logs/verifier/reward.txt`. Confirm the format
   and path with the installed version. Publish only after successful
   grading, with a temporary file and atomic rename if supported. Initialize
   a fresh output directory per trial and keep diagnostic logs separate.
4. Before spending on models, rerun the smallest real task from clean images.
   Save image digests, package checksum, resolved provider settings, exact
   command lines, control outcomes, and artifact hashes. If passing local
   grader tests disagree with the harness trial, compare user, CWD, mounts,
   artifact transfer, and invocation before changing task logic.

Use the versioned equivalent of the [separate-verifier example](https://github.com/harbor-framework/harbor/blob/main/examples/tasks/separate-verifier-environment/task.toml)
and the [network policy documentation](https://github.com/harbor-framework/harbor/blob/main/docs-mintlify/tasks/network-policies.mdx).
Check provider support before relying on a phase-specific network override.

## Deliverable

Return a package tree, resolved configuration, public/private boundary report,
control matrix, lint and qualification commands, manifest/checksum, artifact
locations, and an explicit list of checks not run.

## Founder-style design interview

In interview mode, ask one question at a time and let the candidate finish.
Follow their answer into a concrete interface, failure case, or verification
step. Use the review criteria after they answer or when they ask for feedback.

- **Package contract.** Which files must the runner, agent, verifier, and oracle each
  see? Walk through how one candidate becomes a runnable package.
  *After the answer.* Identify the package contract and who owns each artifact.
- **Reproducible build.** The same task builds on your machine and fails on the runner.
  Which identities and build logs would you compare first?
  *After the answer.* Name source revision, image digest, dependency lock, runtime, and
  platform.
- **Qualification controls.** Which checks can be run before a PR, and which require the
  published package on the target runtime?
  *After the answer.* Use a pass/fail plan with expected oracle and no-op outcomes.
- **Result semantics.** Harbor exits before writing reward on one attempt and writes
  zero on another. How does the adapter represent each?
  *After the answer.* State what is persisted and who can assign a valid reward.
- **Offline execution.** How would an offline worker obtain the exact image,
  dependencies, and private verifier inputs?
  *After the answer.* Describe staged artifacts, integrity checks, and missing-input
  behavior.
- **Packaging change.** A base image refresh changes the package digest but task text is
  identical. Which qualifications do you rerun and why?
  *After the answer.* Trace dependency impact and scope the resulting release claim.

## Reference patterns

Study the task layouts and qualification artifacts in [Warehouse Frontier Bench](https://github.com/mmandapa/warehouse-frontier-bench)
and the public task, evaluation, and submission layout in [Realtime-Bench](https://github.com/RealtimeAgents/Realtime-Bench).
