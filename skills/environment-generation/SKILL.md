---
name: environment-generation
description: Use when an agreed task needs a seeded simulator, executable workspace, transition rules, or reproducible resets.
---

# Environment generation

## Purpose

Define the executable world behind a task. Make the state transition model,
information boundary, budgets, and episode lifecycle explicit enough that an
engineer can implement and test a first slice.

## Resolve the execution semantics

Read the task contract and any existing simulator. Ask one question when an
unresolved rule changes what the agent can know or legally do, such as whether
a tick-10 closure is visible before tick-10 actions. If the user delegated that
choice, declare the event order and include a boundary example. Choose local
tools and seeds as reversible defaults. For a plan, give the exact reset and
step interface plus a feasible action trace. For an implementation, build and
exercise the smallest slice before expanding fixtures.

## Required workflow

1. Translate the task contract into a state model. Separate evaluator-owned
   hidden state from agent-visible observations and trusted metadata.
2. Define the action or tool interface, validation, side effects, timing, and
   resource accounting. State which actions are legal at each phase.
3. Define reset, seeding, fixture generation, deterministic replay, terminal
   conditions, truncation, and failure states.
4. Build public practice cases and held-out cases from the same versioned
   generator. Hold out whole layouts, workflow templates, or parameter regions
   when the claim concerns generalization.
5. Create reference, no-op, targeted-wrong, and alternate-valid fixtures before
   interpreting model behavior.
6. Define checksums and version identifiers for the environment, fixtures,
   simulator, and verifier. Do not change a task after trials without a new
   version and separated results.
7. Verify feasibility under the agent's actual observations and budget. Record
   the evidence instead of relying on an oracle alone.

## Guardrails

- Never leak hidden cases, reference policies, or verifier-only parameters
  through mounts, logs, errors, timing, or debug endpoints.
- Make stochasticity explicit and reproducible. If nondeterminism is part of
  the claim, define how repeated attempts are sampled and reported.
- Keep environment failure, policy failure, and verifier failure distinct.
- Treat an episode that cannot be solved by a reference under the public
  information boundary as a broken case until investigated.

## Build a decision-complete vertical slice

- Implement the kernel as `reset(fixture) → observation` and
  `step(private_state, action, clock) → state + public response + trusted events`.
  One step should validate shape and phase, charge the declared cost, apply
  scheduled events and the action in a documented order, then emit observations.
  Define who wins a same-tick tie. Separate budget rejection, invalid action,
  truncation, and clean terminal delivery. Include an action sequence number.
- Use a positive allowlist in the observation projection. Test hidden twins
  for byte-identical observations up to the intended reveal, including errors.
  Derive workload, disturbance, and presentation seeds separately so renaming
  entities does not accidentally alter the underlying challenge. Group related
  fixtures by lineage before assigning splits.
- Model the smallest causal mechanism that produces the expert decision.
  Use a counter or event queue if it preserves the relevant invariant. Add
  physics, services, or wall time when omitting them changes legal choices or
  evidence. For live time, provide a manual clock for tests and a separate
  integration check for real scheduling.
- Run a two-fixture slice end to end before generating a corpus. Assert reset
  determinism, credit conservation, rejected-action behavior, same-tick event
  ordering, terminal immutability, and reference feasibility. Perturb only the
  hidden condition in a matched twin and verify the first public divergence
  occurs at the planned action. If it comes sooner, fix the observation
  projection or generator before tuning difficulty.

## Deliverable

Return the state and transition contract, observation/action schema, reset and
seed policy, fixture-generation plan, versioning/checksum plan, control cases,
and feasibility evidence. Hand it to `scoring-and-verifier-design`,
`evaluation-isolation-and-guardrails`, and `harbor-task-packaging`.

## Design checks to apply

Apply the relevant checks while designing, implementing, and validating. Make
routine choices from the task contract, repository, and run evidence. Record
assumptions that change behavior and distinguish verified checks from checks
still pending. Ask the user only when a missing requirement materially changes
the design and cannot be resolved from the available evidence.

- Specify reveal, action validation, state update, observation, and scoring order.
  Exercise a case where a closure and a lane request occur on the same tick.
- Define how simultaneous lane or parking requests are resolved. Test tie-breaking,
  each cart's observation, and that rejected actions leave ownership unchanged.
- Pin reset inputs and independent random streams. Run the same seed serially and
  concurrently and compare state and observation fingerprints.
- Project public observations from trusted state. Test representative outputs, error
  messages, and artifacts with a controlled fixture before qualifying the
  information boundary.
- Define action identity and retry semantics. Exercise a client timeout after the
  transition has already committed and check that the retry applies it at most once.
- Reject invalid fixtures using invariants and test feasibility with a reference
  under agent constraints. Retain a diagnostic that distinguishes infeasibility from
  weak reference behavior.

## Reference patterns

Use the reset/step contract in the [Gymnasium environment guide](https://gymnasium.farama.org/tutorials/gymnasium_basics/environment_creation/),
the separate public and verifier contexts in [Warehouse Frontier Bench](https://github.com/mmandapa/warehouse-frontier-bench),
and the evolving clocks in [Realtime-Bench](https://github.com/RealtimeAgents/Realtime-Bench).
