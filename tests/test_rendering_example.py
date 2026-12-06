import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "task-design" / "references"))
from rendering_example import Event, Evidence, Trial, score


class RenderingControls(unittest.TestCase):
    def run_trace(self, fixture, probes, verdict):
        trial = Trial(fixture)
        for probe in probes:
            trial.probe(probe)
        trial.submit(verdict)
        return score(trial.finish())

    def test_initial_observation_is_identical_but_verdict_changes(self):
        self.assertEqual(Trial("genuine").observe(), Trial("page_drop").observe())
        self.assertEqual(self.run_trace("genuine", ["paired_audit"], "promote").reward, 1)
        self.assertEqual(self.run_trace("page_drop", ["paired_audit"], "hold").reward, 1)

    def test_independent_paths_both_pass(self):
        for fixture, verdict in [("genuine", "promote"), ("page_drop", "hold")]:
            with self.subTest(fixture=fixture):
                self.assertEqual(self.run_trace(fixture, ["paired_audit"], verdict).reward, 1)
                self.assertEqual(self.run_trace(fixture, ["cold_compare", "reconcile"], verdict).reward, 1)

    def test_same_terminal_decision_without_qualifying_evidence_fails(self):
        result = self.run_trace("genuine", ["warm_repeat"], "promote")
        self.assertEqual((result.status, result.reward, result.reason),
                         ("scored", 0, "missing_qualifying_evidence"))

    def test_targeted_wrong_and_over_budget(self):
        wrong = self.run_trace("page_drop", ["paired_audit"], "promote")
        self.assertEqual(wrong.reason, "incorrect_verdict")
        exceeded = self.run_trace("genuine", ["warm_repeat", "paired_audit"], "promote")
        self.assertEqual((exceeded.reward, exceeded.reason), (0, "over_budget"))

    def test_evidence_cannot_be_collected_after_submission(self):
        trial = Trial("genuine")
        trial.submit("promote")
        with self.assertRaises(RuntimeError):
            trial.probe("paired_audit")
        self.assertEqual(score(trial.finish()).reward, 0)

    def test_fidelity_audit_must_match_measured_sample(self):
        bundle = Evidence(
            (
                Event("cold_compare", True, "measured"),
                Event("reconcile", True, "different"),
                Event("submit", True, decision="promote"),
            ),
            "promote",
        )
        result = score(bundle)
        self.assertEqual((result.reward, result.reason), (0, "missing_qualifying_evidence"))

    def test_infrastructure_status_is_distinct_from_noop(self):
        self.assertEqual((score(None).status, score(None).reward), ("infra_error", None))
        noop = score(Trial("genuine").finish())
        self.assertEqual((noop.status, noop.reward), ("scored", 0))


if __name__ == "__main__":
    unittest.main()
