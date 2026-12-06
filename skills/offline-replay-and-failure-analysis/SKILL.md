---
name: offline-replay-and-failure-analysis
description: Use when saved evaluation artifacts need rescoring, action replay, policy rerun, fresh execution, or failure attribution.
---

# Offline replay and failure analysis

## Purpose

Separate reproducible computation from a new agent attempt. Explain exactly
what an offline result establishes and what uncertainty remains.

## Match the claim to the evidence

Choose the smallest mode in the table that answers the question. Check its
required input identities before running it. If a higher mode is blocked,
report the lower-mode result and name the exact missing input. Ask for that
input only if the user needs the stronger claim and it cannot be recovered
from manifests or logs. For release notes, write the verified statement first.
For example, say that offline rescoring matched and that execution reproduction
is pending the original image digest.

## Replay modes

Name the mode before running it:

- **Rescoring:** run a grader on saved artifacts or diagnostics.
- **Action replay:** execute recorded actions against a pinned environment.
- **Policy rerun:** run the saved policy against the same or regenerated
  observations.
- **Fresh attempt:** start a new model/environment execution.

Matching scores across these modes do not have the same evidentiary meaning.

| Question | Smallest useful mode | Additional inputs beyond the frozen result |
|---|---|---|
| Did the same artifact receive the same grade? | Rescore | Exact trusted artifact, grader, private fixtures, config, and identity/hash checks |
| Did the same actions cause the same state transitions? | Action replay | Reset seed and initial state, accepted action order and times, external event tape, simulator and clock |
| Does the submitted policy produce the same behavior? | Policy rerun | Executable and dependencies, fresh per-case state, policy RNG state or seed; record differences in observations |
| Does the model behave consistently under the stated protocol? | Fresh attempt | Model ID and settings, prompt and tool versions, task snapshot, new attempt ID; record provider nondeterminism |

Choose **frozen-observation playback** to isolate policy output from simulator
drift and **closed-loop rerun** to test interaction. Frozen playback is
comparable only through the first action divergence if later observations
depended on the original actions. Preserve the capture's original attempt ID
and use a distinct ID for replay output in either mode.

## Required workflow

1. Assign a stable logical attempt ID and separate execution/replay IDs.
2. Pin and save task, environment, simulator, verifier, policy, model, prompt,
   tools, fixtures, seeds, clocks, resource limits, container/image digests,
   action traces, observations, outputs, and diagnostics as applicable.
3. Record the exact artifact set and mode used for the replay.
4. Compare outcomes, diagnostics, timing, event history, and artifacts, not only
   the aggregate reward.
5. Trace failures backward from the observed symptom to the first bad state,
   input, action, resource event, or evaluator decision.
6. Use controlled comparisons or independent checks before making causal claims.
7. Preserve infra failures and incomplete attempts rather than converting them
   into policy failures.

## Required output

Return a replay/failure report with mode, pinned inputs, identity mapping,
comparison results, reproduced differences, root-cause hypothesis, evidence,
remaining uncertainty, and the next controlled check.

Never write “replay validated the model” when only the scorer was rerun. A
matching rescore can establish deterministic grading or artifact consistency;
it does not establish that the model would choose the same actions or that the
capability generalizes.

For a mismatch, compare in dependency order: input hashes, reset
observation, event sequence/timestamps, policy/tool outputs, terminal
artifact, grade. Report the first divergence with IDs and expected/actual
values. Example: equal rewards with different diagnostics verifies reward
agreement for the observed runs. A changed time-of-acceptance with unchanged
actions points to a clock or scheduling comparison. Neither establishes
identical execution traces.

## Founder-style design interview

In interview mode, ask one question at a time and let the candidate finish.
Follow their answer into a concrete interface, failure case, or verification
step. Use the review criteria after they answer or when they ask for feedback.

- **Claim selection.** The same reward recomputes offline. Which failure hypotheses does
  that test, and what would you still need to prove execution replay?
  *After the answer.* Name the mode and exact remaining artifact dependencies.
- **First divergence.** Two runs diverge half way through. What event or state
  fingerprint do you compare first, and how do you distinguish time, inputs, and
  behavior?
  *After the answer.* Identify stable event ordering and an ordered narrowing procedure.
- **Unavailable input.** You have the trace and seed, but the image digest or model
  response is missing. What analysis can still be done and how do you report it?
  *After the answer.* Name the strongest supported claim and the missing dependency.
- **Counterfactual.** You replay old actions on a new simulator and they fail. What
  could that establish about the change?
  *After the answer.* Distinguish action replay from how a policy responds to different
  observations.
- **Obsolete grader.** A fixed verifier changes historical outcomes. What records do you
  keep and what makes scores comparable?
  *After the answer.* Explain immutable originals, derived results, and lineage.
- **Cold handoff.** Another engineer gets one incident bundle tomorrow. What single
  command do they run and what report distinguishes their failure from yours?
  *After the answer.* Specify inputs, versions, expected outputs, and error
  classification.

## Reference patterns

Use the saved trajectories, diagnostics, manifests, and offline replay reports
in [Warehouse Frontier Bench](https://github.com/mmandapa/warehouse-frontier-bench)
and the run summaries, clocks, and recordings in [Realtime-Bench](https://github.com/RealtimeAgents/Realtime-Bench).
