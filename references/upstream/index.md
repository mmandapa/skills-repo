# Local upstream checkouts

These shallow Git checkouts are available for reading source, skills,
documentation, policies, and saved runs. Their upstream origins and initial
checkout revisions are recorded below. They sit outside `skills/` to keep
skill discovery focused on this pack. Use the installed Superpowers plugin
when active, or read the local copy as a reference.

| Checkout | Commit | Start here |
|---|---|---|
| [jeorp/system-design-skills](https://github.com/jeorp/system-design-skills) | `f2d0370` | [System design planning](system-design-skills/skills/system-design-planning/SKILL.md) for request and failure paths, [capacity planning](system-design-skills/skills/capacity-planning/SKILL.md) for demand, bottlenecks, and validation |
| [wondelai/skills](https://github.com/wondelai/skills/tree/main/system-design) | `436074a` | [System design](wondelai-skills/system-design/SKILL.md) for requirements, estimation, and component tradeoffs |
| [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) | `f3c1c7b` | [Parallelism](inspect_ai/docs/parallelism.qmd) for independent limits, [eval sets](inspect_ai/docs/eval-sets.qmd) for resume and retries |
| [Warehouse Frontier Bench](https://github.com/mmandapa/warehouse-frontier-bench) | `42d6c8e` | [Dispatch](warehouse-frontier-bench/results/warehouse-dispatch-windows/RESULTS.md) and [Calibration](warehouse-frontier-bench/results/warehouse-calibration/RESULTS.md), including Astra's saved artifacts |
| [Realtime-Bench](https://github.com/RealtimeAgents/Realtime-Bench) | `7682703` | [Evaluation](Realtime-Bench/docs/evaluation.md) and [clock implementation](Realtime-Bench/realtime_framework/clock.py) |
| [Superpowers](https://github.com/obra/superpowers) | `22f0b46` | [Brainstorming](superpowers/skills/brainstorming/SKILL.md) and [Writing Plans](superpowers/skills/writing-plans/SKILL.md) |
| [Harbor](https://github.com/harbor-framework/harbor) | `8886129` | [Separate verifier task configuration](harbor/examples/tasks/separate-verifier-environment/task.toml) |
| [Harbor documentation](https://github.com/harbor-framework/docs) | `c3668e0` | [Creating tasks](harbor-docs/guides/creating-tasks.mdx) |

From a fresh clone, run `git submodule update --init --depth 1` at the
repository root to restore the pinned checkouts. The two system-design
repositories are kept whole so their skill references resolve. The Inspect
website pages have source files in the Inspect checkout. Steadyworks
methodology and PED-Bench scoring are linked web references in
[source notes](../source-notes.md).
