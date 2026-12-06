# Size the overnight run

Freeze the workload first. Count logical attempts by model, family, repeat,
provider, and sandbox kind. Measure phase duration distributions with a
representative canary. Break worker occupancy, sandbox occupancy, provider
connection time, and end-to-end queue age into distinct intervals. Record
cold starts, rate limits, cache mode, and artifact bytes. Use class-weighted
means for steady-state estimates, p95/p99 and bursts for slack, and a
separate hard cap for spend and retries.

| Resource | Convert workload into a usable limit |
|---|---|
| Execution rate | Planned logical attempts / usable hours, then multiply by observed attempts per logical attempt |
| Worker and sandbox slots | Execution rate per second × measured mean hold time for each resource. Count simultaneous agent/verifier holds separately when they overlap |
| Model demand | By model/provider, executions per minute × requests, input tokens, output tokens, and any metered tool or scorer calls per execution |
| In-flight requests | Requests per second × mean request duration. Cap this separately from request and token rates |
| Artifacts and cost | Started executions × bytes and billed cost, including failures. Add retention, temp space, and worst-case retry spend bounds |

### Worked estimate

Assume 50,000 logical attempts in 10 usable hours, 2% infrastructure
relaunches, and a representative profile of 120 worker-seconds, 110
sandbox-seconds, three 10-second provider calls, 12,000 provider tokens,
4 MB of retained artifacts, and $0.04 per execution. These inputs are
illustrative. The target is 5,000 logical attempts/hour and 5,100
executions/hour. It requires about 170 occupied workers, 156 sandboxes,
255 requests/minute, 43 concurrent requests, and 1.02M tokens/minute.
Expected data is 204 GB and expected spend is $2,040. The measured peak
shape may need more headroom. A one-relaunch cap and a $0.04 *hard*
per-execution cost cap would make the worst-case spend $4,000.

If the usable provider budget is 800k tokens/min and all demand shares that
quota, it caps the workload at 4,000 executions/hour. Expected drain time
is at least 12.75 hours for 51,000 executions, before tail and operations
slack. More workers do not raise that ceiling. Seek authorized quota
headroom or adjust the run window or scope. Treat any change to model,
prompt, token limit, or tool availability as a different evaluation condition.

### Verify the selected change

Run the same fixed canary manifest twice with the same model, harness,
fixture seeds, prompt, cache mode, deadlines, and retry policy. Vary just
the proposed limit or optimization. A quota increase should reduce
provider wait and raise **scorable logical completions per hour** while
preserving case coverage, score/status distributions, and budgets. Measure
queue wait, sandbox setup/hold, request latency, rate limits, commit latency,
retries, and cost. Stop the test if the declared cost, throttling, or error
threshold is exceeded. A throughput estimate stays provisional until this
test and the full-run capacity calculation agree.

Check the untuned limits against the test's success threshold. For example,
5,500 scorable attempts/hour with the same 2% relaunch rate implies 5,610
executions/hour, about 187 occupied workers, 172 sandboxes, and 1.122M
tokens/minute. If the two arms share only 170 worker slots, the worker
limit can hide the benefit of a quota change. Keep enough identical
worker and sandbox headroom in both arms, or lower the test target and
explicitly narrow the conclusion.

Record queue wait outside the task clock unless wait is deliberately part
of the protocol. Tag throttling that consumes a live episode's wall budget.
When queue age or retries vary by model or family, report those distributions
and scored coverage before using pooled results. Count an eligible retry
as a new execution and keep the original status. Hold the scoring and
selection rule fixed across the comparison.

Inspect separates task and sample scheduling, sandbox capacity, and model
connections. Check your pinned backend for the equivalent limits and retry
defaults. Inspect Eval Sets documents resuming from a log directory and
preserving failed logs when retry cleanup is disabled.
[Parallelism](https://inspect.aisi.org.uk/parallelism.html) ·
[Eval Sets](https://inspect.aisi.org.uk/eval-sets.html)
