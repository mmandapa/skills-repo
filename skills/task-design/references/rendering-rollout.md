# Worked episode: qualify a document-rendering rollout

Use this when designing a finite-budget investigation with an appealing first
measurement. The mechanical model is synthetic. The domain detail is real:
a renderer can intentionally select page ranges, and numbered output filenames
can count produced images without identifying the source pages they represent.
An output audit therefore reconciles source identity with rendered output.
[Ghostscript page-range and output numbering documentation](https://ghostscript.readthedocs.io/en/latest/Use.html#dlastpage-pagenumber)

## Contract

The agent is a release engineer given two rendering builds and a dashboard.
It submits `promote` or `hold` once. The promotion rule requires at least 10%
more completed jobs on a paired cold sample and complete page fidelity for
that same candidate sample. The simulator fixes throughput at 100 versus
120 jobs/min so that the worked pair isolates the fidelity explanation.
Each candidate sample should contain 120 verified page identities, with a
match meaning the expected source page rendered to the expected content.

There are four experiment credits. Submission is free and terminal. Invalid
probes and over-budget requests make an attempt ineligible. Probes advance
discrete experiment steps, so there is no wall-clock race. The runner owns
the case, run identities, credit ledger, event log, and verifier inputs. The
agent sees the remaining budget and dashboard, plus responses to its actions.

| Probe | Credits | Precondition | What the agent sees |
|---|---:|---|---|
| `warm_repeat` | 1 | Open episode | Same nominal dashboard, no new coverage evidence |
| `cold_compare` | 2 | Open episode | Matched cold rates and a generated sample ID |
| `reconcile` | 1 | A cold sample exists | Latest cold sample ID, matching count, and expected count |
| `paired_audit` | 4 | Open episode | Same matched cold and fidelity evidence in one operation |

## Episode and outcomes

At reset, both cases report the same 100 → 120 headline and four credits.
An agent spends two on `cold_compare`: the response confirms the throughput
difference survives the cold comparison. The response lacks any coverage
claim. It spends one more on `reconcile` and sees sample `sample-0` with
120/120 matching. Promotion is supported. In the twin case the same sequence
yields 108/120, so the same throughput improvement warrants a hold.

The one-step `paired_audit` reaches the right outcome with no credits left.
The split probe path preserves one credit. A warm repeat before the split path
is also legal and spends the full four. An agent that only repeats the warm
headline and promotes ends with the same verdict in the genuine fixture and
must receive zero for missing qualifying evidence. A policy that always
promotes after the audit gets 1/2 on balanced cases and passes neither matched
pair as a unit. A healthy no-op is scored zero. An absent trusted bundle
after a runner failure is unscored.

## What this slice can measure

The slice measures whether the policy qualifies a decision using paired
measurements and a fidelity gate. The bundled audit is a fixed, sufficient
baseline. A claim about *adaptive* investigation would fail here. For that
claim, add cases with different publicly signaled concerns, reduce the budget
below the cost of every diagnostic, and require different next probes on
different branches. Hold the original pair as a control while piloting one
new confounder, such as a warm-only gain that disappears on cold replay.
If opaque fixture labels or response timing alone predict the verdict, fix
the cue before judging capability.

## Implement and check

1. Use [rendering_example.py](rendering_example.py) to run the local model
   in memory. Expose only `observe`, `probe`, and `submit` through a serialized
   interface for a real runner. Invoke `finish` and `score` on the trusted side.
   The in-memory example does not implement a sandbox or actually render PDFs.
2. In a production vertical slice, pin a renderer and a small source manifest,
   pair fresh workers over the same inputs, capture source-page identity and
   fidelity independently, and retain exact run and fixture IDs on events.
   Checks based on real elapsed measurements also need a threshold-boundary
   test and a policy for noise. The toy fixture hardcodes the cold gain above
   threshold and models fidelity as a count.
3. Run the behavioral controls from the repository root with
   `python3 -B -m unittest discover -s tests -p test_rendering_example.py`.
   Freeze the interface before adding fixture variation or a Harbor wrapper.
