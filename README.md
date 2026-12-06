# Frontier evaluation skill pack

This pack covers the Warehouse Frontier Bench-style workflow from capability
brief to benchmark design, executable task, trusted grading, isolation,
packaging, calibration, scaling, replay, trace analysis, and internal
annotation and authoring apps. Each skill is
standalone and has trigger metadata so it can be invoked independently.

The Superpowers plugin remains separate and unchanged. Use its writing-skills,
test-driven-development, writing-plans, systematic-debugging, and
verification-before-completion skills as the coding/design layer when creating
or modifying this pack; these skills own frontier-benchmark decisions.

## Setup prompt for Codex

Paste this into Codex to set up the pack for use across repos on your Mac.

```text
Set up my skill pack at `mmandapa/skills-repo` so I can invoke all skills from any repo in a new Codex session on this Mac.

Reuse `/Users/maharshi12/skills-repo` if it’s already checked out. Otherwise, clone it with its submodules. Make sure all eight pinned upstream references are present, then symlink each skill folder into `~/.agents/skills`. Preserve any existing skill with the same name and report the conflict. Check that the Superpowers plugin is available separately.

Verify that the links resolve to their `SKILL.md` files, that one skill’s local examples and upstream references are readable, and that the pack’s tests pass.

Show me how to use the skills from the Codex composer. In the Codex CLI, have me open a session in another repo, enter `/skills`, select `benchmark-design`, and add my request. Show the direct `$benchmark-design` picker option too. Set up skill discovery so invocation requires no shell executable. Tell me whether I need to reopen Codex and how to check that the pack appears.
```

## Use skills from the Codex command menu

1. After running the setup prompt, open a Codex session in the repo you want
   to work on.
2. In the **Codex CLI composer**, type `/skills` and press Enter. Select a
   skill such as `benchmark-calibration`, then add your request and send it.
3. You can also select a skill from the composer’s skill picker. In the CLI
   or IDE, type `$` and select the skill by name. For example, select
   `$benchmark-design` and add “Design a suite for detecting misleading
   performance results.”

The built-in slash command is `/skills`. Individual skills appear in its
picker and use `$skill-name` mentions in prompts. The setup prompt installs
the skill folders for discovery, so invoking them requires no shell
executable. If the picker is missing the pack after setup, restart Codex and
check that the `~/.agents/skills` links still resolve.
[Codex commands](https://learn.chatgpt.com/docs/developer-commands#use-skills-with-skills) ·
[Skill invocation and discovery](https://learn.chatgpt.com/docs/build-skills#how-chatgpt-and-codex-use-skills)

For a favorite workflow in the Codex CLI, open `/presets` and press `n`
to save a complete skill prompt in a numbered slot. Open `/presets` and
press that number to run it again.
[Codex presets](https://learn.chatgpt.com/docs/developer-commands#reuse-prompts-and-commands-with-presets)

## Inventory and routing

| Skill | Invoke when | Primary output | Next handoff |
|---|---|---|---|
| `benchmark-design` | A capability brief needs a suite-level claim and world | Benchmark brief and claim-to-case map | `task-design`, `scoring-and-verifier-design` |
| `task-design` | One independently runnable task is needed | Task contract and worked episode | `environment-generation`, `scoring-and-verifier-design` |
| `environment-generation` | A contract must become an executable world | State/transition and fixture contract | `scoring-and-verifier-design`, `evaluation-isolation-and-guardrails` |
| `scoring-and-verifier-design` | Requirements need trusted evidence and grading | Verifier and control matrix | `harbor-task-packaging`, `benchmark-calibration` |
| `evaluation-isolation-and-guardrails` | Runtime boundaries need enforcement evidence | Boundary matrix and probes | `harbor-task-packaging`, `eval-framework-design` |
| `harbor-task-packaging` | Components must become a reproducible Harbor task | Package manifest and qualification report | `benchmark-calibration`, `offline-replay-and-failure-analysis` |
| `benchmark-calibration` | Pilots must tune difficulty and validity | Calibration report and matched variants | `benchmark-design`, `offline-replay-and-failure-analysis` |
| `offline-replay-and-failure-analysis` | Saved artifacts need rescore/replay/rerun interpretation | Replay/failure report | `benchmark-calibration`, `trace-scanners` |
| `eval-framework-design` | Runtime lifecycle, clocks, schemas, and artifacts need architecture | Framework architecture brief | `evaluation-isolation-and-guardrails`, `scaling-eval-runs` |
| `scaling-eval-runs` | A qualified eval must run across cases/models/repeats | Batch execution and reconciliation plan | `offline-replay-and-failure-analysis`, `trace-scanners` |
| `trace-scanners` | Traces need structured failure and shortcut analysis | Scanner spec/report | `benchmark-calibration`, `offline-replay-and-failure-analysis` |
| `rl-task-and-training-data-pipeline` | Task sourcing, qualification, agent rollouts, and training export need one pipeline | Pipeline design or implementation with versioned task and data artifacts | `task-design`, `scoring-and-verifier-design`, `scaling-eval-runs` |
| `annotation-and-review-apps` | Contributors need annotation, browser capture, or human review tooling | Evidence, review, and export contracts with one working flow | `trace-scanners`, `rl-environment-authoring-apps` |
| `rl-environment-authoring-apps` | Domain experts need a guided way to create runnable tasks | Versioned authoring, preview, qualification, and publishing flow | `environment-generation`, `harbor-task-packaging`, `rl-task-and-training-data-pipeline` |

For an ambiguous capability brief, start with the discovery step in
`benchmark-design`. For “make this harder” or a ceiling on an existing
suite, start with `benchmark-calibration` and inspect saved strong attempts
before redesigning task families.

The [RL task and training-data architecture diagram](docs/architecture/RL_Task_Pipeline_General_Architecture.png) shows the source adapters and shared release pipeline.

## Example invocations

- `benchmark-design`: “Design a benchmark for whether an agent knows when a promising experimental result is trustworthy.”
- `task-design`: “Turn the selected clinical-trial monitoring workflow into one runnable task with two valid policies.”
- `environment-generation`: “Specify the simulator, hidden state, seeds, fixtures, and reset contract for this task.”
- `scoring-and-verifier-design`: “Grade the task using event history and reject the constraint-violating shortcut.”
- `evaluation-isolation-and-guardrails`: “Prove the model adapter can use the inference endpoint while policy and verifier stay offline.”
- `harbor-task-packaging`: “Package the frozen task, controls, private fixtures, and qualification checks as a Harbor task.”
- `benchmark-calibration`: “Use reference, weak, and repeated pilots to find whether the suite is too easy or mismeasured.”
- `offline-replay-and-failure-analysis`: “Explain what a matching offline rescore establishes and what remains uncertain.”
- `eval-framework-design`: “Design the per-case lifecycle, clock, artifact, and status schemas for this evaluation.”
- `scaling-eval-runs`: “Size 50,000 attempts for a ten-hour window. Identify the likely bottleneck and show how to test it.”
- `trace-scanners`: “Scan saved traces for forbidden actions, late decisions, and evidence of a shortcut.”
- `annotation-and-review-apps`: “Build an app that records an authorized multi-tab workflow and lets a reviewer approve the evidence.”
- `rl-environment-authoring-apps`: “Build an internal authoring app where an engineer can submit a CAD task and preview its grading controls.”

## Quality gate

Before shipping a new or changed skill, apply the Superpowers writing-skills
workflow: write pressure prompts first, obtain a baseline, make the smallest
skill change that addresses the observed failure, rerun the prompts, and score
realism, capability alignment, meaningful choices, verifier credibility,
shortcut resistance, implementation completeness, and interpretability. Label
unrun checks explicitly.

See the [pressure prompts](tests/skill-pressure-prompts.md), [before/after
review](tests/pressure-results.md), and [source notes](references/source-notes.md).
The [addendum pressure results](tests/addendum-pressure-results.md) cover
discovery, strong-model ceilings, frontier difficulty, and overnight sizing.
See [local upstream checkouts](references/upstream/index.md) for the source
and skill references cloned into this workspace.
The [document-rendering rollout](skills/task-design/references/rendering-rollout.md)
shows the target level of specificity. Run its offline controls with
`python3 -B -m unittest discover -s tests -p test_rendering_example.py`.
