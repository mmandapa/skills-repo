---
name: benchmark-calibration
description: Use when pilot scores suggest saturation, excessive difficulty, shortcuts, or a possible mismatch between the benchmark and its claim.
---

# Benchmark calibration

## Purpose

Use execution evidence to tune difficulty and validity without turning every
failure into a task change. Calibration distinguishes planning failure, grader
defect, resource limit, environment defect, and another observed cause.

## Pick the next test from the evidence

Start with the frozen protocol, controls, strongest available trajectories,
and per-case diagnostics. If only scores are available, record the ceiling or
floor and list what it could mean. Request the smallest decisive artifact set,
such as one successful trace, its verifier output, and the exact task version.
While those are missing, propose a paired pilot and keep difficulty and cause
provisional. Fix a demonstrated verifier defect or shortcut before adding
difficulty. Preserve the original version and isolate one lever per comparison.

## Required workflow

1. Freeze the package version and protocol before the pilot.
2. Run a reference policy under exactly the agent's information, timing, and
   resource constraints. If it cannot succeed, investigate the case before
   calling it difficult.
3. Run no-op, targeted weak, alternate-valid, and shortcut controls. Explain
   what each control establishes.
4. Run repeated model pilots with stable task, grader, harness, and budget
   versions. Preserve every attempt and infrastructure status.
5. Inspect traces and diagnostics. Identify the intended decision, the observed
   failure, and any plausible shortcut or grader artifact.
6. Create one matched case change at a time. Hold the workflow, budget, and
   evaluation rule fixed while varying the suspected difficulty lever.
7. Compare before and after results and state whether the evidence supports a
   planning gap, measurement gap, verifier problem, resource bottleneck, or
   unresolved hypothesis.

## Required output

Return a calibration report containing:

- frozen package and protocol identifiers
- reference and control results
- repeated pilot results and infrastructure statuses
- trace-backed failure categories
- matched case variants and their rationale
- difficulty and validity conclusions
- changes accepted, rejected, or deferred
- remaining hypotheses and next pilot
- exercised, partially exercised, and unrun checks

Do not infer difficulty from a no-op failure, an oracle success, or one model
attempt. A high score can still indicate a shortcut or weak verifier.

## Calibrate for Astra and Fable

Inspect a strong attempt's trajectory, submitted program or artifact, and
per-case verifier output alongside the exact task config. Record the
strategy, the condition it relies on, and the evidence showing why it
succeeds. Mark explanations based on inaccessible evidence as hypotheses.
For a clean 100%, inspect margins and trials by family before diagnosing
the ceiling:

- **Broader coverage** when the intended decision is valid but fixtures omit
  a relevant regime. Hold the solver contract fixed and vary that regime.
- **A more demanding decision** when the same fixed rule or probe schedule
  is sufficient across the claimed regime. Add a justified fork that changes
  which action is best. Keep an original-contract control.
- **Both** when the prior regime is narrow and understates the decision.
  Test each change separately first. Fix detected shortcuts and grader
  defects before interpreting scores. Preserve the old suite as a control.

For a worked example with a matched early/late update, read
[frontier-difficulty.md](references/frontier-difficulty.md).

Run a small development suite with per-family public-information reference
policies, frozen winning policies where interfaces stay compatible, and
targeted shortcut controls. Run repeated fresh attempts for available exact
Astra and Fable configurations. Record provider/model ID, harness build,
reasoning effort, prompt and tools, task/fixture/grader versions, budgets,
seed policy, and attempt count. Pair cases across conditions. Inspect passes
for shortcuts and failures for fairness, grader, resource, and infrastructure
faults. Reserve whole scenario families and related fixture lineages for
confirmation. Report outcomes by family and attempt, with unscored statuses
and denominators. For target configurations without fresh runs, use
“intended to challenge frontier models; difficulty unverified” and say which
configurations were exercised. A design-only answer still needs a pilot
matrix with target conditions, the planned repeat count, fixed versions and
budgets, and the comparison that would accept or reject the new family.
Mark unavailable model identifiers and configurations as pending verification.

## Make the next run discriminate between explanations

| Pilot pattern | Next controlled comparison | What to do with it |
|---|---|---|
| Privileged oracle passes, public reference fails | Enumerate the observation branches and worst-case budget. Move only the signal release time or decision cutoff | Repair a broken case before attributing difficulty |
| Policy reaches the intended outcome and still scores zero | Rescore the same frozen trace against a hand-labeled expected result and inspect the first differing predicate | Version grader changes and regrade the same artifacts where compatible |
| Model misses only under a live clock | Pair identical case seeds and model settings under live and paused clocks. Record action latency and state at acceptance | A difference supports a timing contribution under the tested harness |
| Cheap shortcut matches strong policy | Preserve the shortcut-visible feature, flip the hidden condition and required action, then run both on both variants | A matched gap supports the intended decision. Similar results warrant more diagnosis |
| Everything fails after more complexity was added | Run original, each single change, then their combination if needed | Restore solvable variants and attribute the failure only where the comparison supports it |

Record paired scores, reason codes, and the first differing observation or
action. A case can have a ceiling on verdict accuracy and still expose
differences in evidence or efficiency, but change the claim before changing
the score. Predeclare a pilot decision rule. For example, retire a pair if the
public reference cannot solve both, or if a metadata-only baseline can
reliably distinguish them. Keep all measurements from replaced versions.

## Design checks to apply

Apply the relevant checks while designing, implementing, and validating. Make
routine choices from the task contract, repository, and run evidence. Record
assumptions that change behavior and distinguish verified checks from checks
still pending. Ask the user only when a missing requirement materially changes
the design and cannot be resolved from the available evidence.

- Diagnose a ceiling from saved traces. Use a matched variant to distinguish missing
  coverage from a fixed shortcut that solves the decision.
- For a floor case, compare a reference under the same information and budget with
  weak and alternate-valid controls. Check fairness and verifier behavior before
  declaring difficulty.
- Distinguish world deadlines from provider timeouts. Change one pressure source at
  a time in matched cases and compare the resulting behavior.
- Keep proposed difficulty separate from calibrated difficulty. Define a pilot
  criterion and report evidence and uncertainty before relabeling or revising the
  variant.
- After iterating against the same strong model, freeze the task and evaluate on
  untouched scenario families. Document which models and cases informed development.
- Allocate fresh runs to the uncertainty that drives the next decision. Specify a
  result that would justify extra coverage, repeats, or a design change.

## Reference patterns

Use the qualification and model-result reports in [Warehouse Frontier Bench](https://github.com/mmandapa/warehouse-frontier-bench),
the wall-clock and repeated-pass comparisons in [Realtime-Bench](https://www.steadyworks.ai/research/realtime-bench),
and the audit-and-fix approach in [Harbor-Index](https://harbor-index.org/).
