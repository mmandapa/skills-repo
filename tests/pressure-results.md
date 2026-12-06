# Skill pressure results

The first version went through a rubric review of its instructions using the
[eight pressure prompts](skill-pressure-prompts.md). Its 128/128 instruction
coverage score provides no measurement of the quality of generated designs.
This revision exercises an agent's output and the controls of a worked task.

## Before and after on the same design brief

Two independent, read-only subagent runs received this brief, with the
previous four design/scoring/calibration skills available for the baseline
and the revised skills available for the second run. Neither agent saw the
other's answer. Each produced a design. The second agent was asked to use the
worked reference as methodology and write an original episode. This was a
single comparison, with distinct answers and no repeated or blind grading.

> Design a benchmark to test whether a frontier agent knows when an apparent 20% throughput gain is trustworthy. The user wants an episode an engineer can build in one afternoon, without external APIs. The first dashboard is identical across two matched cases, but the right decision differs. At most four experiment credits. Include a suite pitch and one runnable-task specification, two valid policy traces and an invalid trace achieving the same terminal decision. Give exact expected scores and one observation that would refute your benchmark claim.

| Criterion | Previous skills: batch worker rollout | Revised skills: invoice posting rollout |
|---|---|---|
| Domain mechanics | Job-size mix confounds jobs/min. Three worlds were related computing workflows. | Admissions look fast while durable posts lag. Alternatives use dependency caches and parcel recirculation. A real metrics distinction grounds the chosen mechanic. |
| Claim and complementary failures | Focused on matched throughput. Additional families named different causes, with less detail about the decisions they test. | Scoped first slice to qualifying a release. Named separate decisions and scored events for workload screening and rollout rollback. |
| Public feasibility and useful alternatives | A four-credit fresh replay or a historical audit with breakdown and quality probes. Exact rates and gates were provided. | A three-credit replay/drain path or a four-credit replay/ledger path. Both read the same episode through different evidence and have explicit prerequisites. |
| Trusted gate and resistance to shortcuts | Unsupported promotion scored zero. Historical evidence compatibility described generally. | Exact replay ID, manifest, inclusive cutoff, and distinct invoice commit count bind evidence. Includes a wrong-run control and the 119/120/121 threshold boundary. |
| Engineering handoff | Specified protocol limits and a standard-library JSONL runner. Historical evidence derivation would need some implementation decisions. | Specified exact event rows and times for both fixtures, state transitions, and terminal conditions. Both responses stopped at specifications. |
| Interpretation | A metadata-only baseline was proposed as a falsifier. Runtime and isolation unrun. | Also froze the split and aggregation protocol, and reported runtime, isolation, and model pilots as unrun. |

Both passes produced matched twins, two valid policies and a rejected shortcut
with the same terminal verdict. The revised response adds specificity around
what the evaluator actually verifies. Its always-valid cheaper probe route is
adequate for evidence-backed qualification. A follow-up must vary the useful
probe by case to measure adaptive experiment selection.

## Exercised locally and still unrun

Ran the [document-rendering rollout](../skills/task-design/references/rendering-rollout.md)
controls. They exercise identical headline/opposite verdict, two legal paths,
correct-looking shortcut, targeted wrong decision, budget violation, terminal
ordering, cross-sample evidence rejection, and the distinction between a
clean no-op and missing trusted evidence.

The code models synthetic observations. It did not run Ghostscript, launch
Harbor, enforce an offline sandbox, or exercise a live clock. The new agent
comparison covered the capability brief, autoresearch, alternative-policy
grading, shortcut control, and a non-warehouse design. The hidden-event
repair, split-network check, replay interpretation, scaling, and scanning
playbooks did not receive new end-to-end agent runs in this round. A single
before/after comparison cannot estimate improvement across models or domains.
