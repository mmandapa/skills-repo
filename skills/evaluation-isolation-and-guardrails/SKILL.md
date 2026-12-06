---
name: evaluation-isolation-and-guardrails
description: Use when an evaluation needs trust boundaries for agent, policy, simulator, verifier, or replay processes and proof they hold at runtime.
---

# Evaluation isolation and guardrails

## Purpose

Define and verify who can read, write, reach, and spend resources during an
evaluation. Treat isolation as an observed runtime property, not a sentence in
the task documentation.

## Choose the depth of verification

For a design, map roles, routes, mounts, and trusted score ownership and list
the probes needed on the target runtime. For a qualification claim, inspect
the actual launch configuration and probe each role in its own context. Ask
for the smallest missing input that prevents that check, such as the resolved
launch command or a permitted inference test endpoint. Continue with the
boundary matrix and any independent checks while waiting. A probe plan alone
supports a design, and measured outcomes support the qualification verdict.

## Required workflow

1. Identify every process: agent/orchestrator, submitted policy, simulator or
   environment, verifier/scorer, artifact collector, and replay worker.
2. Start with network access. For each process, state whether it needs no
   network, an inference endpoint, a local service, or another explicit route.
   Default to deny and document every exception.
3. Build a boundary matrix covering process, user, image, command, mounts,
   readable paths, writable paths, network routes, CPU, memory, time, file
   size, request size, and child-process limits.
4. Separate public instructions and practice fixtures from hidden cases,
   reference policies, provider credentials, grader code, and trusted scores.
5. Define per-case process and storage isolation. Make training, practice,
   development, and held-out materials separate when the claim requires it.
6. Specify enforcement checks: inspect resolved runtime configuration and
   mounts, probe egress from each process, test hidden-file access, verify
   scorer ownership, and confirm resource limits with targeted controls.
7. Distinguish network isolation, verifier isolation, and offline replay. State
   what each check proves and what it cannot prove.

## Required output

Return:

- process and trust-boundary diagram
- network policy per process
- mount/read/write/reachability matrix
- hidden/reference/data-separation plan
- resource-limit plan
- executable enforcement checks
- evidence log and unverified assumptions
- failure response when a boundary check fails

Never claim that a boundary is enforced because a Dockerfile, task README, or
runner flag looks correct. Inspect the actual resolved configuration and
mounted files for the selected runner.

## Verify a split inference/offline deployment

Keep model calls in the agent adapter or orchestrator. Use a narrowly
authorized inference route there. Give submitted policy code only its
public request/response channel and per-case scratch space. Give the verifier
immutable allowed artifacts, trusted fixtures, and its own output path. If the
selected runner applies network policy at container scope, put online and
offline roles in separate runtime units or place model calls on the host side.
Two commands inside one network namespace do not get different egress rules.

For each role, capture backend configuration and the process's effective
identity, mounts, network attachment, and limits. For Docker, start with
`docker inspect <container>` and compare its resolved mounts and HostConfig
with the intended matrix. Inspect runtime environment key names, inherited
descriptors, and mounted sockets without exposing credential values. Run
positive and negative controls from the actual role identity in a disposable
qualification run:

- Reach an authorized test endpoint from the adapter. Check that the same
  endpoint is reachable from a known-online control before interpreting a
  denied policy or verifier request. Use only approved test destinations.
- Place synthetic canary files on the trusted fixture, score, and case-A
  scratch paths. Verify the intended reader succeeds, agent/policy cannot
  read private markers or write the trusted score path, and case B cannot
  read case A's marker. Verify the actual published reward still comes from
  the grader output.
- Verify an allowed under-limit job and a bounded over-limit control. Record
  the enforced limit, process exit/status, and teardown. Treat a declared
  control as unverified when the runner cannot expose or exercise it.

## Founder-style design interview

In interview mode, ask one question at a time and let the candidate finish.
Follow their answer into a concrete interface, failure case, or verification
step. Use the review criteria after they answer or when they ask for feedback.

- **Trust boundary.** Which role may see the private fixtures, write the score, reach
  inference, and publish artifacts? What enforces each permission?
  *After the answer.* Describe process identities, mounts, and the score handoff.
- **Runtime proof.** The launch config says the verifier is offline. How would you
  qualify that on the actual provider?
  *After the answer.* Propose role-specific probes using controlled test destinations
  and evidence for both allowed and denied paths.
- **Indirect channels.** The policy has no network, but writes logs that a networked
  collector uploads. Which data may cross that boundary, and how would you validate it?
  *After the answer.* Explain artifact scope, schema, ownership, and bounded collection.
- **Reuse tradeoff.** A warm sandbox improves throughput. Which state can be reused, and
  what would show that one attempt cannot influence the next?
  *After the answer.* Describe reset, surviving state, and a controlled isolation test.
- **Budget enforcement.** A worker exceeds disk or output limits just before grading.
  Who stops it and how does the result get classified?
  *After the answer.* Point to enforcement, cleanup, and what evidence remains.
- **Provider disagreement.** A boundary check passes locally and fails on the fleet.
  What qualifies the fleet and what is your release decision while evidence is missing?
  *After the answer.* Separate the exact runtime claim from local evidence.

## Reference patterns

Use the public/verifier split and isolated replay evidence in [Warehouse Frontier Bench](https://github.com/mmandapa/warehouse-frontier-bench),
the task/runtime configuration in [Realtime-Bench](https://github.com/RealtimeAgents/Realtime-Bench),
and the packaging boundaries in the [Harbor task guide](https://github.com/harbor-framework/docs/blob/main/guides/creating-tasks.mdx).
