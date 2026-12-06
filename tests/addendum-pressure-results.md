# Addendum pressure results

These are observed responses to the [four addendum prompts](skill-pressure-prompts.md#discovery-frontier-difficulty-and-scaling-addendum).
Independent agents used the prior or revised skill files. Discovery used a
scripted second turn. For the two Warehouse episodes, the prior agent answered
from the source summary. The revised agent inspected cloned results, policy
code, trajectories, and diagnostics. That difference matters when comparing
the content of the answers. This is a qualitative behavior check, with neither
blind grading nor a population estimate.

## “Measure complex reasoning.”

**Prior response.** “What decision should the benchmark help you make, and
what constraints will the agent face when doing that work?” It sketched a
design before the reply. After clarification it proposed rendering, print
production, and transit dispatch, selected rendering, and fit four probe
credits. It met the candidate-world and budget criteria and bundled two
discovery questions.

**Revised response.** “What’s one recent agent decision you would have wanted
it to make differently?” It waited for the scripted reply. Then it proposed
three worlds, a four-experiment investigation with two identical 20% headlines
and different fidelity findings, and a shadow comparison against a reviewer,
a fixed checklist, and a headline-only policy. It linked the score to deciding
whether to deploy agents for supervised investigations. It met the one-question,
candidate-world, and intended-use criteria. The human comparison was a design.

## “Make this hard for Astra and Fable.”

**Prior response.** It proposed tightening a reservation window and gave a
public staged reference and a direct-route shortcut. It cited old scores
without inspecting a winning submission or identifying the strategy used by
Astra. It varied a deadline instead of separating early and late reveal.

**Revised response.** It identified the Astra-01 joint search and its explicit
branch over the two known calendars. The original Astra batch scored 40/40.
It proposed paired tick-0/tick-2 elevator updates and opposite priority
orders. The reference stages both carts, then schedules the long journey first
to deliver both at tick 5. Separate landing nodes account for the simulator's
start-of-tick occupancy rule. It proposed inspecting accepted moves,
observations, reservations, deadline misses, and watchdog outcomes. It met the
strategy, matched-condition, and feasible-alternative criteria. Its first
proposed pilot omitted fixed settings and a planned repeat count. No fresh
attempt or proposed fixture execution occurred.

## “Astra gets 100%.”

**Prior response.** It identified a ceiling at 240/240 and proposed a
matched traction pair, leaving camera usage and the actual winning strategy
unresolved.

**Revised response.** It read the first Astra policy and compared the worst
saved position error of 4.83 mm with the 45 mm tolerance. It described fixed
curved forward and reverse excitation, a lag-adjusted camera sample, the
terminal sample, and slip fitting. It proposed two separate checks: expand
forecast regime coverage under the same rules, then add a camera-visibility
condition where the best probe changes. It preserved the estimator and
compared fixed with adaptive probes. This meets the diagnosis and
coverage-versus-decision criteria. The new families remain proposals.

## “Scale to 50,000 attempts overnight.”

**Prior response.** It sized one retry per attempt at the worst-case cap
and gave worker slots, model demand, and spend/storage ceilings. It did not
separately size sandbox slots or identify a binding limit from a quota
comparison.

**Revised response.** It sized 5,000 logical attempts/hour. At 2% retries
and stated example phase costs, it estimated 170 workers, 156 sandboxes,
43 in-flight calls, 255 requests/minute, 1.02M tokens/minute, 204 GB, and
$2,040 expected spend. A stated example quota of 800k tokens/minute put the
lower bound at 12.75 hours. The first pass identified a likely limiting
resource before suggesting architecture, but proposed only a general
canary. It omitted the two-arm fixed-workload comparison and queue-time
comparability rule.

## Follow-up on the two misses

The next agent answered both prompts again after the skills required a
concrete pilot matrix and two-arm test.

- **Frontier difficulty.** The recheck used a shared bay with separate
  staging positions and tick-2/tick-4 resource admissions. It specified
  early/late and priority pairs, four fresh attempts per model, the
  15-minute agent budget, a 30-second per-shift watchdog, public controls,
  and a holdout by family. It verified the historical Astra configuration
  as `openai/gpt-6-astra`, Codex 0.163.0 with medium effort, and Harbor
  0.25.0 on Docker. The exact Fable configuration remains pending.
  Reference success and shortcut separation would establish fixture
  validity. Repeatable paired effects and trace attribution would support
  difficulty for a tested model.
- **Scaling.** The recheck proposed two identical fixed manifests and a
  change to provider quota alone from 800k to 1.2M tokens/min. It proposed
  a 5,500 scorable attempts/hour threshold and separately measured queue
  time, provider stalls, in-task time, and retries. That meets the
  test-design and comparability criteria. It left worker/sandbox headroom
  implicit at the higher throughput target. The capacity reference now
  sizes that target at 187 occupied workers and 172 sandboxes before
  reserve, and makes both arms keep enough headroom.

The schedule and sizing arithmetic were checked locally. These pressure
responses did not execute any new Astra or Fable trials, Harbor runtime
checks, or provider load tests. “Intended to challenge frontier models;
difficulty unverified” applies to the proposed variants.
