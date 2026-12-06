---
name: annotation-and-review-apps
description: Use when designing or building an internal app for annotation, authorized browser workflow capture, evidence review, adjudication, or training-data export.
---

# Annotation and review apps

## Choose the first workflow

Identify the unit of annotation, who creates it, who reviews it, what evidence
they need, and what consumes the approved result. Reuse the project's
assignment, identity, storage, and event infrastructure when it fits the
workflow. Pick the simplest interface that preserves the required evidence.

- For document or image labeling, start with a source viewer, evidence anchors,
  a label editor, and a review queue.
- For observed browser work, choose a managed browser session if centralized
  playback and capture matter. Choose a tab extension or desktop companion
  when the task requires interaction in the contributor's local context.
  Define the authorized recording surfaces before choosing the capture method.
- For a mixed workflow, keep source assets, recorded activity, annotations,
  and review decisions as related records with independent lineage.

## Define the data and state contract

1. Version the assignment instructions and label schema. Give each work item,
   source version, session, annotation revision, and review decision a stable
   identity. Freeze the source revision for each assignment and expose outdated
   references explicitly when the source changes.
2. Store labels with evidence anchors. For text, keep the source revision,
   location, and selected text or digest. For visual evidence, keep asset
   version, page or frame, normalized coordinates, and transform metadata.
   For behavior, reference ordered event IDs or a time range within a session.
3. Define valid transitions such as draft, submitted, needs changes, approved,
   and superseded. Support an explicit unclear or insufficient-evidence
   outcome. Enforce actor, state, and expected revision on each transition.
   Preserve original annotations and append review reasons and adjudications.
4. Separate generated suggestions from human decisions. Show their provenance
   and let reviewers correct or dismiss them. When label correctness depends
   on an independent judgment, hide the other reviewer's answer until submitted.
   Measure agreement on an overlap sample and inspect disagreement before
   increasing throughput.
5. Store small metadata and workflow state in the existing database. Store
   permitted source assets, media, and exported snapshots in object storage
   when size or retention calls for it. Define project access, redaction,
   retention, deletion, and export authorization for each artifact type.

## Capture browser activity when required

Record only authorized pages, tabs, and data. Provide visible recording state,
a pause/stop control, and explicit behavior for boundaries such as private forms
or out-of-scope tabs. Prevent secret fields and prohibited assets from entering
durable capture. For sensitive data classes, apply policy at collection and
validate again before export.

Assign a session and stable tab IDs. Capture the events needed by consumers,
such as navigation, permitted interaction, annotation, and active-tab changes.
Record event sequence, source, time, schema version, and sampling policy. Use
structured events as replay evidence and optional visual frames as context.
Correlate frame times and action times. Select snapshot or media sampling from
the review needs and measured bandwidth and storage limits.

Use a bidirectional connection when capture and client state need low-latency
updates. Keep a bounded buffer, acknowledge durable receipts, and deduplicate
retransmitted events by stable IDs. Define what backs up under slow upload,
what can be dropped with a gap marker, and what blocks submission. Reconnect
from the last durable acknowledgment and finalize only after required evidence
is durable. Derive live progress from server state.

## Build one complete review cycle

Implement assignment, evidence capture, draft save, submit, review with reason,
and approved export for one representative item. Give reviewers evidence and
decision controls side by side. Let reviewers filter by state, assignment,
confidence when available, and unresolved disagreement. Add assignment leases
or expected-revision writes when multiple workers can edit the same item.

Version exports and include source lineage, label schema revision, reviewed
annotation, policy version, and completeness. Exclude drafts and withheld
or superseded results unless the export contract explicitly includes them.
Make replay and export expose missing or redacted evidence rather than silently
reconstructing it.

## Verify the failure paths

- Disconnect during a multi-tab capture. Reconnect and verify ordering, dedupe,
  durable progress, and explicit handling of missing frames or events.
- Have a reviewer open an item before the annotator submits a revision. Check
  that a stale approval cannot approve the newer revision.
- Change a source version after submission and confirm old evidence still
  resolves to the exact version reviewed.
- Submit ambiguous evidence and confirm the UI can request changes or escalate
  without inventing a label. Inspect disagreement on a sample with two reviewers.
- Exercise a restricted field and verify that private data stays out of traces,
  review attachments, and export. Verify cleanup and retry behavior for
  interrupted capture and exports.

For a design request, provide the interaction flow, data and permissions model,
capture/export contract, and a thin implementation slice. For implementation,
exercise the normal UI entry point and report which failure paths were tested.
Use `rl-environment-authoring-apps` when the approved output must become a
resettable task with tools and a verifier.
