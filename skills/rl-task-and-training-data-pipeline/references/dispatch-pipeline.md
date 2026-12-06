# Warehouse Dispatch pipeline implementation

## Candidate and validation contract

Build one local command that takes a generated Dispatch candidate directory
and emits a structured report. Validate required Harbor files and manifest
fields, launch the packaged task, then run the oracle and no-op with fixed
inputs. Record expected and observed reward, runner status, and artifact paths
per control. Keep the candidate bundle and logs in its own working directory.
Keep the deterministic verifier authoritative for reward. Use an independent
LLM reviewer for clarity, realism, leakage, and capability alignment.

Exercise the complete path with one candidate, then run two in parallel before
scaling to the target batch of twenty accepted tasks. Keep stage limits
independent. A bounded thread pool can handle concurrent model API calls.
If Harbor runs in subprocesses, cap active runner processes based on local
resources. A candidate that clears local checks can join a draft PR and queue its
pilots while another candidate uses the last eval slot. Its pilots wait for
capacity. Start with four or five related variants per draft as a review
heuristic for a twenty-task batch. Track evidence and retries per task.

## Dispatch variant quotas

Example pilot batch of twenty accepted tasks. Replace the counts with the
requested mix when one is supplied.

| Primary capability | Easy | Medium | Hard | Total |
| --- | ---: | ---: | ---: | ---: |
| Multi-cart coordination | 2 | 3 | 3 | 8 |
| Replanning after a calendar reveal | 2 | 3 | 2 | 7 |
| Deadline-aware prioritization | 2 | 2 | 1 | 5 |
| **Total** | **6** | **8** | **6** | **20** |

Within a row, vary a decision the agent has to make. For example, vary
route contention from one obvious shared lane, to conflicting bay reservations,
to a shared route and bay whose conflicts require a coordinated schedule.
Hold unrelated calendar and deadline settings stable for matched comparisons.
Treat tier labels as hypotheses until pilots provide evidence. If a medium
coordination variant behaves like easy, count it in an available easy slot
after review and generate a replacement for medium. Keep related variants in
the same dataset split.

## Job identity and merge

At enqueue, capture the exact PR head SHA or immutable local revision.
Record candidate ID, revision, model and config, a logical run ID, and a
separate attempt ID. Check out the scheduled revision before evaluating it.
Write results using the identity from the job payload, including the status,
reward when valid, and artifact paths. Persist artifacts before reporting
completion. Keep failed and superseded results available for diagnosis.

When a PR receives a new commit, schedule checks for the new revision and
cancel superseded work where practical. Bind published checks to the commit
that was evaluated. Require passing checks on the current PR head. A late
passing result from an older commit cannot satisfy those requirements.
For example, if revision A returns a pass after revision B is pushed, retain
A's report and keep B pending until its required checks finish.

## Control and infrastructure failures

A completed no-op that earns positive reward invalidates qualification. Verify
that no action was executed and inspect the initial state and verifier
evidence for an already satisfied goal or a permissive assertion. Preserve
the result even if the candidate is discarded. If unrelated candidates start
failing the same control, check the shared verifier or harness before
continuing the batch.

When the runner cannot produce valid scoring evidence, record an infrastructure
status and keep the reward empty. A local wrapper can reserve exit code 2
for this outcome as part of its own interface. Persist the structured status,
exit code, failure kind, and log path in the attempt report. Retry transient
failures with a bounded attempt budget and retain each attempt. Escalate
persistent failures. A completed model attempt that legitimately earns zero
is a scored outcome.

Use a matched Dispatch pilot to test the capability claim. For example, relax
the in-world delivery deadline while holding the competing-cart schedule,
calendar, and model budget constant. Compare results to the original case
to check whether deadline pressure drives misses. To test coordination,
change the competing-cart constraint while keeping the deadlines fixed.
Treat the runner's timeout as a separate infrastructure setting.

## Live coding interview prompts

Ask one question at a time and wait for the candidate to answer. Keep these
prompts available as follow-ups while the candidate narrates the implementation.

- What makes twenty generated candidates count as twenty accepted tasks?
- The total is twenty, but the hard coordination cell is one short. What happens?
- Two variants differ only by seed. What budget should those runs count toward?
- What goes into the authoring prompt, and what does the local command return?
- Why open the draft before full model evals? Which checks must pass first?
- Candidate A holds the last eval slot. Candidate B just passed local checks.
  What can B do immediately, and what waits?
- You push revision B while A is evaluating. A posts a pass after cancellation.
  What does the worker record, and what does the merge gate check?
- The no-op earns a positive reward. What is the first thing you inspect?
  When would you investigate the shared grader?
- The runner crashes before producing a score. What does it write, where does
  it write it, and how does the scheduler know which commit and attempt failed?
- What matched comparison would tell you whether Dispatch is measuring
  coordination or mainly reflecting deadline pressure?
