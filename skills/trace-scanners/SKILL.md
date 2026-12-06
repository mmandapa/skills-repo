---
name: trace-scanners
description: Use when saved agent traces need detectors for suspected shortcuts, timing failures, invalid actions, or evaluator defects.
---

# Trace scanners

## Purpose

Convert execution traces into structured, reviewable evidence about why cases
passed or failed. Scanners diagnose; they do not silently rewrite scores or
replace a controlled pilot.

## Decide what a finding can control

Identify whether the detector is for investigation, a CI warning, or a blocking
gate. Unlabeled or proxy-only findings are report-only. A command string can
show a match without establishing that the command executed successfully. A
blocking gate needs trusted evidence tied to an explicit rule, labeled pass,
violation, near-miss, and incomplete controls, plus an accepted false-positive
policy. Ask about the intended rule or gate only when it is unresolved and
changes the detector or its consequences. Otherwise implement the smallest
report-only detector and mark missing evidence as unknown.

## Required workflow

1. Define the trace schema and version before scanning: observations, actions,
   timestamps/clocks, tool responses, events, resource usage, terminal state,
   grader diagnostics, and infrastructure status.
2. Validate inputs and classify missing, truncated, malformed, or mixed-version
   traces before extracting features.
3. Build scanners for the claim's decision points: forbidden actions, hidden
   state access, timing lateness, probe choice, recovery behavior, calibration
   errors, dispatch conflicts, budget exhaustion, and terminal-state mismatch.
4. Emit structured findings with case/attempt IDs, event indices, evidence
   excerpts or hashes, detector version, confidence, and whether the finding is
   a hypothesis or a directly observed violation.
5. Compare traces against reference, no-op, targeted-wrong, alternate-valid,
   shortcut, and boundary controls. Use matched cases when attributing a
   shortcut or timing effect.
6. Sample findings for human review and measure scanner precision/recall on
   labeled controls. Keep scanner failure distinct from policy failure.
7. Hand evidence to `benchmark-calibration` and
   `offline-replay-and-failure-analysis`; never change the grader based only on
   an unvalidated scan.

## Required output

Return a scanner specification or report containing:

- input and version contract
- detectors and their evidence fields
- findings taxonomy and confidence policy
- control-case results and human-review sample
- aggregate patterns by task family, case, attempt, and timing/resource band
- causal claims, alternative explanations, and next controlled check
- unrun detectors and unsupported inferences

## Design rules

- Prefer event-history evidence over post-hoc narrative.
- Make scans deterministic and rerunnable on pinned artifacts.
- Do not expose hidden fixtures or trusted grader internals in exported reports.
- A correlation (for example, late actions and failure) is not a causal claim
  until a matched timing or resource comparison supports it.

## Write a detector against a falsifiable predicate

Begin with one labeled pass, one near-miss, and one incomplete trace. For a
late-action detector, join the action to the decision deadline by case and
phase. Compare **accepted** semantic time to the cutoff, with the task's
inclusive/exclusive rule. An issue timestamp is insufficient. Check that the
action was valid and could have changed the state. A missing acceptance or
cutoff yields `unknown`, which goes in the coverage denominator and stays out
of the positive count.

For a suspected shortcut, record a behavioral proxy with exact event
evidence. Example: `promote_without_qualifying_probe` joins the verdict
and pre-verdict probe receipts by attempt and sample ID. Report the proxy as
observed. Test the shortcut explanation by masking the suspect cue or
flipping the required action in a matched twin, then compare with the
reference policy. A scanner cannot establish what the model privately used.

Emit machine-readable rows such as `{attempt_id, detector_version,
finding, state: observed|absent|unknown, supporting_event_ids}`. Group by
family and clock mode. Report true/false positive and negative counts against
hand labels and include examples from each bucket when available. Keep labels
and detector results separate so the same test can catch scanner regressions.

## Design checks to apply

Apply the relevant checks while designing, implementing, and validating. Make
routine choices from the task contract, repository, and run evidence. Record
assumptions that change behavior and distinguish verified checks from checks
still pending. Ask the user only when a missing requirement materially changes
the design and cannot be resolved from the available evidence.

- Translate the rule into a falsifiable trusted-event predicate. Check that command
  text alone cannot establish action execution.
- Mark truncated or missing evidence as unknown when a conclusion requires the
  missing segment. Preserve the gap and relevant event IDs.
- Use per-attempt event sequence and clock semantics to order events. Mark
  conclusions that depend on unresolved cross-worker order.
- Validate against labeled violations, valid cases, and near misses. Set an
  acceptable false-positive policy before giving a detector blocking authority.
- Validate schema compatibility, monitor detector coverage, and identify which
  traces need reprocessing after a schema change.
- Design for bounded processing and retain exact evidence pointers with aggregated
  findings. Check that reviewers can inspect the original supporting events.

## Reference patterns

Use Warehouse Frontier Bench diagnostics and saved result artifacts, the
wall-clock traces and event-aware evaluators in Realtime-Bench, and the gated
evidence mindset in PED-Bench.
