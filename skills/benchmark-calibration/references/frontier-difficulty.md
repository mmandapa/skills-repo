# Frontier difficulty from saved behavior

## Dispatch: preserve a feasible continuation after a late update

In the published Dispatch results, four Astra policies passed all ten
shifts apiece. The saved policies use joint fleet plans and check that a
continuation exists under either of two known calendars. That works on this
suite because the known alternatives determine future closures and the
policy can branch when the active calendar is announced. This is evidence
about the published layouts. The variant below is a proposed experiment.
[Dispatch Astra results, policies, and verifier logs](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/results/warehouse-dispatch-windows/RESULTS.md#astra-comparison)

**Capability and evidence.** Preserve reachable staging positions while
an update is pending, then change the elevator order when the public update
changes downstream travel times. Grade accepted joint moves, elevator
occupancy, and on-time deliveries from verifier-owned events.

**Prototype fixture.** Two carts are both due by tick 5, inclusive. At
tick 0 the policy can take direct approaches or enter staging before the
elevator. Staged carts arrive at tick 1. Once entered, the direct approaches
cannot be left before tick 3. Both work under the announced nominal calendar
and deliver by tick 4. A new maintenance notice can close both approaches'
outgoing links and require use of the one remaining elevator. Publish the
possibility and update time at reset. Publish which cart has a two-tick
onward route after the elevator in the notice. The other cart has a
one-tick onward route. Direct carts displaced by the notice may enter the
lift queue at tick 3. Every lift trip takes one tick and carries one cart.
Represent waiting bays and delivery landings as distinct nodes for each
cart, with the shared lift as a resource. In Dispatch, two consecutive
departures through a single exit node would need to account for
start-of-tick occupancy, including when its occupant leaves that tick.

**Shortcut and public reference.** A planner scoped only to the two
original calendars can commit both carts to direct approaches. Under the
outage, its earliest lift departure is tick 3, so the long-leg cart cannot
arrive before tick 6. The reference stages both at tick 0, reads the notice
before acting at tick 2, and sends the long-leg cart at tick 2 and the
short-leg cart at tick 3. The arrivals are ticks 5 and 5. The reverse
priority notice flips that order. A genuine contingent planner that models
the extra notice can still be the strongest solution. The reference
schedule is a feasibility argument to test in the simulator.
Include a fixed-order staging baseline. It avoids the commitment trap but
misses the deadline in the sibling where it sends the long-leg cart second.

**Matched pilot.** Compare the same outage at tick 0 versus tick 2. Pair
both reveal timings for both priority orders. Keep fixture, available moves,
deadline, policy watchdog, and scoring fixed within each timing comparison.
Replay a frozen winning policy if compatible. Log notice delivery and
subsequent observation, first commitment, reservations and conflicts, search
duration, timeout, and first missed deadline. Classify missed update only
when the observation evidence supports it. Run a precomputed public
reference through the actual interface and use a separate watchdog
comparison if the policy times out. Add the family only after both branches
pass the public reference and the targeted direct-route baseline separates.

## Calibration: diagnose the 100% first

The published Cart Calibration Astra batch got 240/240 forecasts. The
largest position error was 4.83 mm against a 45 mm tolerance. The first
saved policy uses a fixed mixed-load drive sequence, a first camera sample
whose tick is adjusted for observed lag, and a terminal camera sample. Its
bounded slip fit uses camera displacements from deliberately different
motions. This is evidence of a legitimate estimation strategy on the
published regime, with large margin. Treat any claims about other policies'
internals as hypotheses until inspecting them.
[Calibration Astra results and saved artifacts](https://github.com/mmandapa/warehouse-frontier-bench/blob/main/results/warehouse-calibration/RESULTS.md#astra-comparison)

First vary only a supported parameter or forecast waveform family and
keep all timing and tolerances unchanged. That tests broader coverage.
Separately prototype a public measurement condition under which the
informative next probe changes, for example a known camera visibility
window that leaves an early choice between testing sustained reverse and
checking recovery after idle. Build twins where the best probe differs,
provide a cue distinguishing when each is worth using, and confirm
identifiability and feasibility with two legal camera requests. Keep the
old winning driver and a fixed-probe baseline as controls. A tighter
tolerance needs an operational reason independent of the saved errors.

## Realtime-Bench: isolate time from reasoning before tuning a cutoff

Keep the world events and model settings fixed. Compare the exact
wall-clock protocol against a supported token-clock or paused comparison.
Inspect the observation time, action acceptance time, and world state in
both versions. A late action with the right intent can be a timing failure.
A wrong action in both settings suggests that moving the deadline alone
will not recover the behavior. Save the clock mode and keep the live
score distinct from diagnostic variants.
[Realtime-Bench evaluation clocks](https://github.com/RealtimeAgents/Realtime-Bench/blob/main/docs/evaluation.md#choose-a-clock)
