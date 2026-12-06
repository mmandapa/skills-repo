# Source notes and reusable design principles

These notes record what was inspected while drafting the skills. They are
orientation and provenance, not substitutes for reading the current source
before making a runtime claim.

## Warehouse Frontier Bench

Primary source: [repository](https://github.com/mmandapa/warehouse-frontier-bench).
Inspected the root [README](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/README.md),
[`AGENTS.md`](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/AGENTS.md),
the task READMEs for [Recovery](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/tasks/warehouse-recovery/README.md),
[Calibration](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/tasks/warehouse-calibration/README.md),
and [Dispatch](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/tasks/warehouse-dispatch-windows/README.md),
their `task.toml` and `instruction.md` contracts, grader/runner directories,
and the [qualification](https://github.com/mmandapa/warehouse-frontier-bench/tree/main/results)
and saved-results reports. The task source was inspected before making claims
about process boundaries or offline grading.

Reusable principle: one coherent world can support distinct capabilities when
each task creates a different expert decision and collects different evidence.
Recovery tests control from partial observations; Calibration tests inference
from limited probes; Dispatch tests joint planning with delayed information.
The public design also demonstrates binary per-case offline grading,
reference/no-op controls, private held-out cases, fresh process boundaries, and
preservation of diagnostics. Runtime configuration and mounts still need to be
checked for any new runner.

| Task | Decision and trusted evidence | What the saved attempts support |
|---|---|---|
| Recovery | Replan after closures discovered during motion. A Python controller sees the survey and sensor readings. The evaluator grades physical docking, settlement, heading, and collisions per mission. | Four trials passed 33/64 missions total. Replayed policies reproduced the original diagnostics. Recurring collisions across matched conditions show why case-level evidence matters. A later final-tick fix was separately reported. [Contract](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/tasks/warehouse-recovery/instruction.md) · [Grader](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/tasks/warehouse-recovery/tests/grader/grade.py) · [Results](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/results/warehouse-recovery/RESULTS.md) |
| Calibration | Choose commands and camera observations to estimate drive behavior that encoders and gyro alone cannot distinguish. The scorer checks simulator position and wrapped heading for each forecast. | Four fresh Luna attempts passed 226/240 forecasts and four Astra attempts passed 240/240. Position errors concentrated in certain sequences for the imperfect submissions. The result applies to these fixtures, tolerances, and budgets. [Contract](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/tasks/warehouse-calibration/instruction.md) · [Grader](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/tasks/warehouse-calibration/tests/grader/grade.py) · [Results](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/results/warehouse-calibration/RESULTS.md) |
| Dispatch | Reserve joint moves before the maintenance order arrives, keeping a viable continuation under either order. Credit requires all on-time deliveries and valid moves. | Two Luna submissions passed 10/10, and two passed 4/10 with simulated deadline failures. An independent decision-log checker and a larger policy watchdog separated these failures from wall-time limits. Four subsequent Astra submissions each passed 10/10 using joint continuations. [Contract](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/tasks/warehouse-dispatch-windows/instruction.md) · [Session](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/tasks/warehouse-dispatch-windows/tests/grader/session.py) · [Grader](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/tasks/warehouse-dispatch-windows/tests/grader/grade.py) · [Results](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/results/warehouse-dispatch-windows/RESULTS.md) |

The inspected task configs declare an allowlisted agent phase, a separate
offline verifier, and a policy artifact at `/app/policy.py`. These are
configuration findings. The saved run reports provide historical evidence.
Current runtime mounts and egress were not exercised for this skill pack.
[Recovery](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/tasks/warehouse-recovery/task.toml) ·
[Calibration](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/tasks/warehouse-calibration/task.toml) ·
[Dispatch](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/tasks/warehouse-dispatch-windows/task.toml)

## Steadyworks Realtime-Bench

Sources: [methodology](https://www.steadyworks.ai/research/realtime-bench),
[public repository](https://github.com/RealtimeAgents/Realtime-Bench),
[`docs/evaluation.md`](https://github.com/RealtimeAgents/Realtime-Bench/blob/main/docs/evaluation.md),
[`realtime_framework/clock.py`](https://github.com/RealtimeAgents/Realtime-Bench/blob/main/realtime_framework/clock.py),
the web task [`instruction.md`](https://github.com/RealtimeAgents/Realtime-Bench/blob/main/realtime_tasks/web/rt_return_receipt_exchange/instruction.md),
[`task.toml`](https://github.com/RealtimeAgents/Realtime-Bench/blob/main/realtime_tasks/web/rt_return_receipt_exchange/task.toml),
[`environment/engine.py`](https://github.com/RealtimeAgents/Realtime-Bench/blob/main/realtime_tasks/web/rt_return_receipt_exchange/environment/engine.py),
and [`tests/evaluation.py`](https://github.com/RealtimeAgents/Realtime-Bench/blob/main/realtime_tasks/web/rt_return_receipt_exchange/tests/evaluation.py).
The Gomoku [task metadata](https://github.com/RealtimeAgents/Realtime-Bench/blob/main/realtime_tasks/game/gomoku/task.toml)
and [evaluator](https://github.com/RealtimeAgents/Realtime-Bench/blob/main/realtime_tasks/game/gomoku/tests/evaluation.py)
were also inspected. The engine was outside the inspected path.

Reusable principle: if the world changes while the agent thinks, the clock and
action timing are part of the capability evidence. Record semantic and
operational clocks, event history, and unsafe/manual-resolution outcomes rather
than treating a late final state as equivalent to a timely decision. The public
task and game evaluator were inspected; do not infer uninspected engine or
private-lane details.

## PED-Bench

Source: [Fireworks scoring summary](https://fireworks.ai/specialized-intelligence-index/benchmarks/engineering-design/ped-bench).
The `pedbench.com` site was not accessible during research, so no claims rely
on it.

Reusable principle: realistic deliverables need gates before quality weights.
A submission that fails the required artifact/result checks receives no credit;
passing submissions are then evaluated on weighted accuracy, fit/function,
editability, manufacturability, and engineering performance. This supports
verifiers that separate hard validity from graded quality.

## Research discipline

For a new brief, label each motivation as documented failure, observed pilot
pattern, or capability-gap hypothesis. Make the pilot that could confirm or
weaken each hypothesis explicit. Prefer exact source files and saved artifacts
over README-level assertions, and record inaccessible or unrun checks.
