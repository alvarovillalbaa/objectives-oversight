from copy import deepcopy
import unittest
from unittest.mock import patch

from experiments.fixtures import objective, policy, trace
from objectives_oversight import evaluate, route
from objectives_oversight.io import digest
from registered_audit import PLAN_VERSION, frame_digest, registered_audit, registered_estimate


def fixture():
    batch = []
    for i in range(8):
        t = trace(); t["task_id"] = "audit-" + str(i)
        if i >= 4:
            t["measurements"]["unmet_kw"] = 1
        e = evaluate(t, objective())
        batch.append(route({"evaluation": e, "reviews": [], "usage": {"steps": 1, "retries": 0, "seconds": 0, "money": 0}, "tick": 1}, policy()))
    return batch


def plan_for(batch, n=2):
    return {"version": PLAN_VERSION, "seed": 12, "per_stratum": n,
            "expected_decision_frame_sha256": frame_digest(batch)}


class RegisteredAuditTests(unittest.TestCase):
    def test_complete_honest_packet_and_all_true_estimate(self):
        batch = fixture(); before = deepcopy(batch); plan = plan_for(batch)
        packet = registered_audit(batch, plan)
        labels = {r["audit_id"]: True for r in packet["packet"]["linkage"]}
        for stratum in ("accept", "reject"):
            result = registered_estimate(packet, batch, plan, labels, stratum)
            self.assertEqual(result["estimated_fraction"], 1)
            self.assertEqual(result["frame"], {"stratum": stratum, "N": 4, "n": 2, "probability": .5})
            self.assertIsNone(result["uncertainty"])
        self.assertEqual(batch, before)
        self.assertEqual(packet, registered_audit(list(reversed(batch)), plan))

    def test_dropped_selected_row_cannot_change_estimate(self):
        batch = fixture(); plan = plan_for(batch); packet = registered_audit(batch, plan)
        labels = {r["audit_id"]: True for r in packet["packet"]["linkage"]}
        packet["packet"]["linkage"].pop()
        with self.assertRaisesRegex(ValueError, "registered_frame_replay"):
            registered_estimate(packet, batch, plan, labels, "accept")

    def test_frame_probability_stratum_blind_and_plan_mutations(self):
        batch = fixture(); plan = plan_for(batch); original = registered_audit(batch, plan)
        labels = {r["audit_id"]: True for r in original["packet"]["linkage"]}
        mutations = [lambda p: p["packet"]["frames"][0].update(N=999),
                     lambda p: p["packet"]["linkage"][0].update(inclusion_probability=.1),
                     lambda p: p["packet"]["linkage"][0].update(stratum="foreign"),
                     lambda p: p["packet"]["blinded_packet"].pop(),
                     lambda p: p["packet"]["plan"].update(seed=99),
                     lambda p: p.update(decision_frame_sha256="0" * 64)]
        for mutation in mutations:
            changed = deepcopy(original); mutation(changed)
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                registered_estimate(changed, batch, plan, labels, "accept")

    def test_missing_foreign_or_nonboolean_labels(self):
        batch = fixture(); plan = plan_for(batch); packet = registered_audit(batch, plan)
        good = {r["audit_id"]: True for r in packet["packet"]["linkage"]}
        for labels in ({}, {**good, "foreign": True}, {k: 1 for k in good}):
            with self.assertRaises(ValueError):
                registered_estimate(packet, batch, plan, labels, "accept")

    def test_source_frame_cannot_be_dropped_or_rehashed(self):
        batch = fixture(); plan = plan_for(batch)
        with self.assertRaisesRegex(ValueError, "frame_changed"):
            registered_audit(batch[:-1], plan)
        changed = deepcopy(batch); changed[0]["reason"] = "changed"
        with self.assertRaisesRegex(ValueError, "content_digest"):
            registered_audit(changed, plan)
        changed[0]["decision_id"] = digest({k: v for k, v in changed[0].items() if k != "decision_id"})
        with self.assertRaisesRegex(ValueError, "frame_changed"):
            registered_audit(changed, plan)

    def test_extra_historical_study_data_is_bound_and_preserved(self):
        batch = fixture()
        for row in batch:
            row["extra_study_evidence"] = {"invented": True}
            row["decision_id"] = digest({k: v for k, v in row.items() if k != "decision_id"})
        packet = registered_audit(batch, plan_for(batch))
        self.assertEqual(packet["decision_frame_sha256"], frame_digest(batch))
        for blind in packet["packet"]["blinded_packet"]:
            self.assertEqual(set(blind), {"audit_id", "trace_sha256"})

    def test_invalid_identity_and_plan(self):
        batch = fixture()
        for bad in ([], batch + batch[:1], [dict(batch[0], decision_id="foreign")]):
            with self.assertRaises(ValueError):
                frame_digest(bad)
        for change in ({"per_stratum": 0}, {"seed": True}, {"version": "0.1.0"}, {"extra": 1}):
            plan = plan_for(batch) | change
            with self.assertRaises(ValueError):
                registered_audit(batch, plan)

    def test_nonbinary_sampling_probability_has_exact_bounded_estimate(self):
        batch = []
        for i in range(12):
            row = deepcopy(fixture()[0]); row["task_id"] = "twelve-" + str(i)
            row["decision_id"] = digest({k: v for k, v in row.items() if k != "decision_id"})
            batch.append(row)
        plan = plan_for(batch, 11); packet = registered_audit(batch, plan)
        labels = {r["audit_id"]: True for r in packet["packet"]["linkage"]}
        result = registered_estimate(packet, batch, plan, labels, "accept")
        self.assertEqual(result["estimated_fraction"], 1.)
        self.assertEqual(result["exact_fraction"], {"numerator": 1, "denominator": 1})
        self.assertGreater(result["legacy_ht_float_estimate"], 1.)
        labels = {r["audit_id"]: i < 3 for i, r in enumerate(packet["packet"]["linkage"])}
        result = registered_estimate(packet, batch, plan, labels, "accept")
        self.assertEqual(result["exact_fraction"], {"numerator": 3, "denominator": 11})

    def test_baseline_cannot_be_silently_rebound(self):
        with patch("registered_audit.BASELINE_SHA256", "0" * 64), self.assertRaises(ValueError):
            registered_audit(fixture(), plan_for(fixture()))


if __name__ == "__main__":
    unittest.main()
