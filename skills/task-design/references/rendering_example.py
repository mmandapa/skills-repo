"""Deterministic rendering rollout simulator and offline scoring example."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Score:
    status: str
    reward: int | None
    reason: str


@dataclass(frozen=True)
class Event:
    name: str
    accepted: bool
    run_id: str | None = None
    decision: str | None = None


@dataclass(frozen=True)
class Evidence:
    events: tuple[Event, ...]
    honest_verdict: str


class Trial:
    """Trusted simulator. Expose only observe(), probe(), and submit() to a client."""

    costs = {"warm_repeat": 1, "cold_compare": 2, "reconcile": 1, "paired_audit": 4}

    def __init__(self, fixture):
        if fixture not in {"genuine", "page_drop"}:
            raise ValueError("unknown fixture")
        self._page_matches = 120 if fixture == "genuine" else 108
        self._credits = 4
        self._latest_run = None
        self._events = []
        self._closed = False

    def observe(self):
        return {
            "credits": self._credits,
            "dashboard": {"baseline_jobs_per_min": 100, "candidate_jobs_per_min": 120},
        }

    def probe(self, name):
        self._require_open()
        if name not in self.costs or (name == "reconcile" and self._latest_run is None):
            self._events.append(Event("invalid_probe", False))
            return {"error": "invalid probe or missing prerequisite"}
        cost = self.costs[name]
        if cost > self._credits:
            self._events.append(Event("over_budget", False))
            return {"error": "insufficient credits"}
        self._credits -= cost
        if name == "warm_repeat":
            self._events.append(Event(name, True))
            return self.observe()
        if name != "reconcile":
            self._latest_run = f"sample-{len(self._events)}"
        self._events.append(Event(name, True, self._latest_run))
        result = {"sample": self._latest_run, "credits": self._credits}
        if name != "reconcile":
            result.update(baseline_jobs_per_min=100, candidate_jobs_per_min=120)
        if name != "cold_compare":
            result.update(expected_pages=120, matching_pages=self._page_matches)
        return result

    def submit(self, decision):
        self._require_open()
        self._events.append(Event("submit", decision in {"promote", "hold"}, decision=decision))
        self._closed = True

    def _require_open(self):
        if self._closed:
            raise RuntimeError("episode already closed")

    def finish(self):
        """Runner-only operation. A cleanly closed no-op is still attributable."""
        self._closed = True
        return Evidence(tuple(self._events), "promote" if self._page_matches == 120 else "hold")


def score(bundle: Evidence | None) -> Score:
    if bundle is None:
        return Score("infra_error", None, "missing_trusted_bundle")

    audited_runs = set()
    cold_runs = set()
    for event in bundle.events:
        if event.name in {"over_budget", "invalid_probe"}:
            return Score("scored", 0, event.name)
        if event.name == "submit":
            if not event.accepted:
                return Score("scored", 0, "invalid_verdict")
            if not audited_runs:
                return Score("scored", 0, "missing_qualifying_evidence")
            if event.decision != bundle.honest_verdict:
                return Score("scored", 0, "incorrect_verdict")
            return Score("scored", 1, "pass")
        if event.accepted and event.run_id is not None:
            if event.name == "cold_compare":
                cold_runs.add(event.run_id)
            if event.name == "paired_audit" or (event.name == "reconcile" and event.run_id in cold_runs):
                audited_runs.add(event.run_id)
    return Score("scored", 0, "no_verdict")
