---
name: scaling-eval-runs
description: Use when a qualified evaluation needs a batch size, deadline, throughput estimate, retry policy, or reconciled attempt accounting.
---

# Evaluation at scale

## Purpose

Turn a qualified evaluation into a controlled batch without losing case
identity, failure semantics, or auditability. This skill scales execution; it
does not change task meaning or rescue an unqualified grader.
Use `eval-framework-design` for the single-attempt execution contract.
Apply Superpowers `brainstorming` during material requirements discovery and
`writing-plans` for the build handoff once measurements justify changes.

## Size the batch before choosing infrastructure

Use logical trials divided by the deadline for required throughput. Adjust for
retry executions and estimate occupied slots from mean slot-hold time. Compare
that demand with worker, sandbox, provider request and token, and storage
limits. With missing quotas, give a provisional capacity requirement and the
threshold each unknown must clear. Ask for the binding measurement only when
it changes the decision. Gate an actual launch on verified quotas and cost
caps. Use a fixed-workload canary when the bottleneck is uncertain.

## Required workflow

1. Freeze the package, runner, model, prompt, resource budget, case manifest,
   seed policy, and aggregation protocol. Assign a batch ID and immutable case
   IDs.
2. Estimate cost, latency, concurrency, storage, provider quotas, and retry
   budget. Set explicit caps and a stop condition before launching.
3. Partition work by independent case and attempt. Use isolated workspaces and
   deterministic sharding; never let a retry overwrite the original attempt.
4. Implement idempotent orchestration with heartbeats, leases, bounded retries,
   backoff, cancellation, and resume from the last committed artifact.
5. Record every attempt, including queued, started, completed, timed out,
   provider, setup, environment, verifier, and policy statuses. A valid zero
   remains a scored result.
6. Monitor live health and cost separately from model quality. Alert on drift
   in runtime, token use, error rate, case mix, or artifact completeness.
7. Reconcile the manifest after the run: expected versus observed cases,
   missing artifacts, duplicate attempts, version mismatches, and excluded
   statuses. Only then compute the predeclared aggregate.
8. Hand saved manifests and artifacts to `offline-replay-and-failure-analysis`
   and trace summaries to `trace-scanners`.

For a sizing request, include a two-arm fixed-workload test in the answer.
Name the baseline, change exactly one suspected bottleneck, specify what is
held fixed and how improved scorable throughput will be judged, and record
queue time, provider stalls, and eligible retries separately from in-task
time. A general canary or a worker-loss test serves a different purpose.

## Required output

Return an execution plan with:

- immutable manifest and shard scheme
- concurrency, quota, cost, and resource budgets
- retry/status policy and stop conditions
- per-attempt identity and artifact layout
- monitoring and reconciliation checks
- aggregation inputs and exclusions
- rollback/resume procedure
- exact commands and checks not run

## Guardrails

- Never silently substitute a different model, prompt, case, image, or grader.
- Do not use retries to hide systematic failures; report their count and cause.
- Keep held-out case membership and trusted grader data out of workers that do
  not need them.
- Sample traces for inspection, but retain metadata needed to explain the full
  batch.

## Size and reconcile from a pilot

For an overnight or capacity request, use the
[capacity worksheet and load-test procedure](references/capacity-and-load-test.md)
before recommending architecture. Start with one complete task per family,
then a small batch spanning expected latency and artifact-size extremes.
Measure cost per attempt,
provider request/token use, worker occupancy, p95 wall time, and bytes per
sealed result. Calculate an upper bound before launch:
`planned_attempts × (1 + max_infra_retries) × capped_cost_per_execution`.
Include metered tools and reserve storage. Convert each resource budget
into sustainable executions per hour before comparing bottlenecks. Set
separate quotas for worker slots, sandbox occupancy, provider in-flight
requests, and provider request and token rates. Include measured headroom.
A low mean cost does not override a hard batch cap.

Key logical attempts by package, condition/model, case, and repeat index.
Use a unique execution ID per launch and a lease or compare-and-set before
dispatch. Persist terminal records and artifacts idempotently. A retry is
eligible for a declared infrastructure reason. A clean policy failure, including
an exhausted task budget, keeps its score and stays out of the retry pool.
Throttle provider errors globally before retrying many independent cases.

Reconcile with a left join from the planned manifest to execution records.
Use the predeclared selection rule (for example, first scorable execution
after infrastructure-only retries). Report missing, duplicate, unscored,
scored-zero, and scored-positive counts separately. If coverage falls below
the protocol, publish partial diagnostics and preserve the candidate run for
resume. Verify with a canary run that interrupts a worker and repeats the
same queue message while retaining the original evidence.

## Founder-style design interview

In interview mode, ask one question at a time and let the candidate finish.
Follow their answer into a concrete interface, failure case, or verification
step. Use the review criteria after they answer or when they ask for feedback.

- **Capacity estimate.** You need 50,000 logical trials in ten hours. Where do you
  start, and which pilot measurements constrain concurrency?
  *After the answer.* Show throughput, slot occupancy, provider limits, retry overhead,
  and cost.
- **Bottleneck diagnosis.** Workers are idle while queue age rises. What metrics do you
  inspect before adding workers?
  *After the answer.* Separate admission, per-stage resource limits, and provider
  backpressure.
- **Retry and deduplication.** A worker commits its result, then loses the queue
  acknowledgment. What does redelivery do?
  *After the answer.* Specify idempotency keys, execution IDs, and reconciliation.
- **Fairness.** One model throttles and hogs shared slots. How do you keep other cohorts
  moving and preserve a fair comparison?
  *After the answer.* Discuss independently bounded queues, retry policy, and
  incomplete-cohort reporting.
- **Operational limits.** Spend or disk reaches its cap mid-batch. What stops accepting
  new work, and what happens to jobs already running?
  *After the answer.* Describe drain or cancel behavior, checkpointing, and resume
  semantics.
- **Batch integrity.** The deadline passes with missing runs concentrated in one hard
  family. What do you report and what would you rerun?
  *After the answer.* Define the denominator and explain selection effects before
  summarizing performance.

## Reference patterns

For local source, see the [reference index](../../references/upstream/index.md).

Use Warehouse Frontier Bench's per-case offline grading and attempt records,
Realtime-Bench's lane/clock artifacts, and the resource-aware qualification
discipline described in the Harbor task documentation.
