---
name: eval-framework-design
description: Use when an evaluation harness needs attempt lifecycle, semantic clocks, provider retries, or durable and reproducible result commits.
---

# Evaluation framework design

## Purpose

Design the execution framework that makes a task contract runnable and its
results auditable. Keep suite claims in `benchmark-design`, task mechanics in
`task-design`, and evaluator semantics in `scoring-and-verifier-design`.
Use `scaling-eval-runs` independently for capacity, scheduling, and batch
execution once the attempt contract exists.

Use Superpowers `brainstorming` for requirements discovery when the purpose
or constraints are unsettled. Use `writing-plans` at the build handoff to
capture the smallest validated architecture as file-level changes, test
commands, expected results, and dependency-ordered increments.

## Choose the attempt contract before the infrastructure

Trace one case from provision to committed result. When the task has semantic
time, separate it from provider wall time and state which events advance each
clock. Ask only if the intended clock or timeout rule changes scoring and the
task does not settle it. On an execution retry, retain the failed execution ID
and start a clean execution under the logical attempt. On a grading retry,
reuse the immutable sealed inputs. Define which actor can commit a result,
including the crash points before sealing and after commit. Start with a
single host when the case contract permits it.

## Required workflow

1. Draw the execution graph: orchestrator, agent/model adapter, submitted
   policy, simulator, clock, artifact collector, verifier, and result store.
2. Define the lifecycle for one case: provision, reset, observation, action,
   transition, timeout/truncation, teardown, grading, and artifact commit.
3. Specify the information and clock model. Separate semantic time in the
   world from operational wall, token, pause, or turn clocks; record timestamps
   and the clock mode used for every action.
4. Define the policy interface and schemas for observations, actions, errors,
   events, traces, scores, and infrastructure statuses. Reject malformed
   outputs without conflating them with a valid zero.
5. Define version and identity propagation: suite, task, environment,
   fixtures, policy, model, prompt, runner, verifier, image digest, seed, and
   attempt ID must travel into artifacts and results.
6. Specify isolation handoffs to `evaluation-isolation-and-guardrails` and
   package boundaries to `harbor-task-packaging`. Do not assume a runner flag
   enforces a boundary until its resolved configuration is inspected.
7. Design deterministic and failure-path tests before model pilots: reset
   determinism, clock behavior, timeout, malformed action, process crash,
   verifier crash, artifact truncation, and repeated grading.

## Required output

Return an architecture brief containing:

- component and trust-boundary diagram
- per-case lifecycle and state machine
- policy, event, clock, artifact, and result schemas
- identity/version propagation rules
- timeout, retry, crash, and status semantics
- resource and isolation assumptions with verification hooks
- deterministic, adversarial, and end-to-end test matrix
- handoffs and unresolved implementation questions

## Design rules

- Persist enough evidence to distinguish a model choice from a harness event.
- Make retries explicit; never silently turn a second attempt into the first.
- Keep private grader inputs and trusted scores outside policy-visible paths.
- Treat changing environments and action timing as first-class state when the
  claim depends on them.

## Choose the smallest runner that preserves the claim

Use a local deterministic loop for discrete, low-risk episodes. Introduce a
separate worker or service when policy code must be isolated, the environment
must advance during inference, or the platform needs asynchronous execution.
Start with one completed case and make it inspectable before adding a queue.

- Give the simulator state, the orchestrator lifecycle, and the verifier
  reward ownership. Prefer immutable transitions
  `provisioned → active → sealed → graded → committed` with explicit error
  outcomes. Seal a manifest and artifact digests before grading. Commit once
  per execution ID with atomic rename or a transactional/conditional write.
  A verifier retry can reuse the sealed inputs. A policy retry gets a new
  execution ID and restarts from reset.
- Record `attempt_id, execution_id, case_id, event_seq, actor, kind,
  semantic_time, monotonic_elapsed, parent_event_seq, payload_version`.
  For timing claims record observation capture, inference start/end, action
  arrival, and state-changing acceptance. Specify which event the deadline
  compares. In a live harness, an action issued before the cutoff can arrive
  after it while simulated state advances.
- Test one complete success, crash before sealing, crash after sealing,
  invalid action, and duplicate commit. Inject a deadline tie and compare
  live versus controlled-clock tests. Prove that a failed worker cannot publish
  a stale result from a prior execution.

## Trace one attempt before drawing distributed components

Walk an attempt through the real entry point. For a greenfield system, walk
these transitions on the proposed single-host path. Name the durable record
at each boundary.

| Boundary | Owner | Invariant |
|---|---|---|
| Task publication | Task registry or manifest owner | Immutable task, fixture, image, and grader versions |
| Assignment | Scheduler or local orchestrator | Stable logical attempt ID, new execution ID and lease token for each launch |
| Provision and execution | Sandbox runner | One isolated case, declared budgets and clock, recorded teardown |
| Seal | Artifact collector | Immutable artifact manifest and hashes, with completeness status |
| Grade | Verifier | Trusted score and diagnostics bound to sealed inputs and grader version |
| Complete | Durable results store | Conditional commit for the active lease, then acknowledge. Readers see committed results |

If a worker dies **before** commit, expire its lease and inspect durable
inputs. Resume grading from a complete sealed bundle if supported.
Otherwise record the interrupted execution and relaunch under a fresh ID if
retry-eligible. Reject commits from stale leases. If it dies **after**
commit before acknowledgment, the redelivery checks the logical attempt
ledger, acknowledges, and returns the committed record without launching
another policy. Grade counts and metered execution counts stay separate.
Inject both worker-death windows in a controlled test.

Propose a minimum shippable path first, such as a single host with one
orchestrator, isolated sandboxes, immutable files, and a transactional
result ledger. Verify success, both crash windows, and resume from sealed
artifacts. Compare an existing batch CLI before adding a broker or
distributed store. Name the bottleneck or durability requirement that
would justify each additional component.

## Founder-style design interview

In interview mode, ask one question at a time and let the candidate finish.
Follow their answer into a concrete interface, failure case, or verification
step. Use the review criteria after they answer or when they ask for feedback.

- **Attempt lifecycle.** Walk through an attempt from provision to publish. What are the
  state transitions and which component owns each write?
  *After the answer.* Name logical attempt and execution IDs, terminal states, and the
  result commit point.
- **Clock contract.** The model API stalls while the simulator is waiting for a command.
  Which clock advances and what status does each timeout produce?
  *After the answer.* Separate world semantics, provider latency, and scoring.
- **Crash window.** A worker uploads trajectories and dies before finalizing the result.
  What can a replacement safely reuse and how do you prevent two completions?
  *After the answer.* Explain sealed artifacts, retries, and the idempotent commit.
- **Grader boundary.** When does a failed grading job reuse sealed inputs instead of
  starting a fresh policy execution?
  *After the answer.* Identify the versioned evidence contract and distinct failure
  statuses.
- **Schema evolution.** A new event schema ships while workers still process the
  previous version. What can readers accept and how would you roll back?
  *After the answer.* Name the compatibility boundary and version behavior for pending
  work.
- **Architecture choice.** Why start with one host? Which measurements or durability
  needs justify a queue, database, or separate workers?
  *After the answer.* Show the first vertical slice and the signal for each added
  dependency.

## Reference patterns

Use the process and offline-verifier split in [Warehouse Frontier Bench](https://github.com/mmandapa/warehouse-frontier-bench),
the clock modes and lane lifecycle in [Realtime-Bench](https://github.com/RealtimeAgents/Realtime-Bench),
and the gated deliverable/evidence boundary in [PED-Bench](https://fireworks.ai/specialized-intelligence-index/benchmarks/engineering-design/ped-bench).
Consult the [local reference index](../../references/upstream/index.md) for
Superpowers, system design planning, and Inspect's parallelism and eval set
behavior. Check the target runner version for any relied-on guarantee.
