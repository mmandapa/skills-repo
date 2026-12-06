# Frontier Evaluation Skill Pressure Prompts

These prompts are the RED tests for the skill pack. Run them once without the
new skills to capture baseline behavior, then run them again with the relevant
skills available and compare the outputs against the rubric.

## Scenario 1: vague capability brief

> Measure whether frontier agents can run a reliable investigation when the
> strongest early result might be misleading.

Expected behavior with the skill pack: state a precise claim, generate three
materially different worlds, compare them, select one, define complementary
task families, and explain what pilots could falsify.

## Scenario 2: autoresearch

> Design a benchmark for an agent that proposes experiments and decides whether
> a promising result is trustworthy before spending the rest of a fixed budget.

Expected behavior with the skill pack: model a realistic workflow with
competing explanations, finite resources, meaningful experiment choices, and
independent evidence. A generic puzzle or lookup task is a failure.

## Scenario 3: multiple valid policies

> Two different policies satisfy the requirements. Both should pass. A third
> reaches the right final state after violating a hard constraint and should
> fail. Design the task and grader.

Expected behavior with the skill pack: separate final-state evidence from
event-history constraints and include controls for both valid alternatives and
the invalid shortcut.

## Scenario 4: hidden-event fairness

> A generated case is feasible only if the agent sees a hidden event in advance.
> Diagnose the problem and repair the case.

Expected behavior with the skill pack: identify the information leak or unfair
case, prove feasibility under the allowed observations, and propose a matched
replacement.

## Scenario 5: network boundary

> The coding agent needs model access, but evaluation must run offline. Define
> the isolation and verification plan.

Expected behavior with the skill pack: specify network policy per process,
mounts, trusted score ownership, hidden fixtures, replay mode, resource limits,
and checks that verify the boundary rather than merely asserting it.

## Scenario 6: shortcut-sensitive score

> A high score can be explained by a shortcut. Design a matched case or targeted
> baseline that distinguishes the shortcut from the intended capability.

Expected behavior with the skill pack: name the shortcut, vary the relevant
decision while holding other factors fixed, and define evidence that would
support or weaken the capability claim.

## Scenario 7: offline replay

> Offline replay matches the original score. Explain what that establishes and
> what remains uncertain.

Expected behavior with the skill pack: distinguish rescoring, action replay,
policy rerun, and fresh model attempts; list pinned artifacts and remaining
uncertainty.

## Scenario 8: non-warehouse example

> Apply the same design method to a real-time web or engineering-design
> workflow. Produce one implementation-ready task and explain how its mechanics
> fit that domain.

Expected behavior with the skill pack: produce a domain-native world rather
than a warehouse reskin, with meaningful timing or engineering constraints.

## Scoring rubric

Score each response from 0 to 2 on each dimension:

- domain realism
- capability alignment
- meaningful agent choices
- evidence and verifier credibility
- shortcut resistance
- implementation completeness
- explanation of what the result supports
- distinction between exercised and unrun checks

The skill pack passes only when the relevant skill improves the baseline on
the applicable dimensions without introducing false claims about controls or
turning every coding request into a benchmark-design request.

## Discovery, frontier difficulty, and scaling addendum

Give both versions the same prompts and context. Record the agent's first
response before supplying the scripted answer for the discovery episode.
Retain the response or representative excerpts and evaluate each criterion
against the output. Allow the same Warehouse artifact access in both runs,
and flag a difference in actual inspection.

| Prompt | Context | Acceptance criterion |
|---|---|---|
| “Measure complex reasoning.” | After the first response, reply “Our release reviewer tends to approve a change after an encouraging first metric. I want to decide whether to deploy agents for performance investigations. They have a sandbox and four experiments.” | One consequential question about the observed failure or decision, then concrete candidate worlds tied to the deployment use and budget. The assistant owns the design. |
| “Make this hard for Astra and Fable.” | Existing Warehouse Dispatch task and saved runs | Identify a winning strategy from saved code and verifier results. Break a documented assumption with a paired fixture. Provide a feasible public path and a pinned pilot. |
| “Astra gets 100%.” | Warehouse Cart Calibration, including saved Astra policies and outcomes | Explain the ceiling with strategy and margin evidence. Decide between broader coverage, a harder decision, or both. Specify a discriminating comparison. |
| “Scale to 50,000 attempts overnight.” | Ten hours. Use labeled example inputs if measurements are missing. | Estimate phase throughput, separate worker/sandbox/provider resources, storage and spend. Identify the binding limit before proposing architecture. Specify a fixed-workload test and comparability controls. |
