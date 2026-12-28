"""Retrospective registered-audit diagnostics; all labels remain synthetic."""

import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT), str(HERE)]

from objectives_oversight import audit, estimate
from objectives_oversight.io import digest, read, write
from registered_audit import registered_audit, registered_estimate
from test_registered_audit import fixture, plan_for


def diagnostic():
    frozen = read(HERE / "freeze.json")
    for name, expected in frozen["files"].items():
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != expected:
            raise ValueError("Frozen source/input differs: " + name)
    protocol = read(HERE / "protocol.json")
    replays = []
    for stage, spec in protocol["stages"].items():
        decisions = read(ROOT / spec["decisions"])
        packets = read(ROOT / spec["packets"])
        if {p["arm"] for p in packets} != set(spec["plans"]):
            raise ValueError("Original audit arm coverage changed")
        for old in packets:
            batch = [r["decision"] for r in decisions if r["arm"] == old["arm"]]
            plan = spec["plans"][old["arm"]]
            packet = registered_audit(batch, plan)
            if packet["packet"] != old["packet"]:
                raise ValueError("Original sampling/blinding changed")
            result = registered_estimate(packet, batch, plan, old["independent_synthetic_labels"], "accept")
            if result["legacy_ht_float_estimate"] != old["accepted_residual_estimate"] or old["human_labels"]:
                raise ValueError("Original HT result or deferred human status changed")
            replays.append({"stage": stage, "arm": old["arm"], "source_decisions": len(batch),
                            "original_packet_sha256": digest(old["packet"]), "estimate": result,
                            "sampling_and_original_ht_reproduce": True, "human_labels": 0})
    batch = fixture()[:2]
    plan = plan_for(batch, 2)
    complete = registered_audit(batch, plan)
    labels = {r["audit_id"]: True for r in complete["packet"]["linkage"]}
    damaged = deepcopy(complete)
    damaged["packet"]["linkage"].pop(); damaged["packet"]["blinded_packet"].pop()
    try:
        registered_estimate(damaged, batch, plan, labels, "accept")
    except ValueError as exc:
        refusal = str(exc)
    else:
        raise AssertionError("Truncated packet was accepted")
    twelve = []
    for i in range(12):
        row = deepcopy(batch[0]); row["task_id"] = "roundoff-" + str(i)
        row["decision_id"] = digest({k: v for k, v in row.items() if k != "decision_id"})
        twelve.append(row)
    p = plan_for(twelve, 11); packet = registered_audit(twelve, p)
    all_true = {r["audit_id"]: True for r in packet["packet"]["linkage"]}
    rounding = registered_estimate(packet, twelve, p, all_true, "accept")
    return {"version": "ai04-registered-audit-diagnostic-1.0.0", "protocol_sha256": digest(protocol),
            "freeze_sha256": digest(frozen), "replays": replays,
            "truncation": {"frame_N": 2, "selected_n": 2, "complete_legacy_estimate": estimate(complete["packet"], labels, "accept"),
                           "truncated_legacy_estimate": estimate(damaged["packet"], labels, "accept"),
                           "frame_hash_unchanged": damaged["packet"]["frame_sha256"] == complete["packet"]["frame_sha256"],
                           "successor_refusal": refusal},
            "nonbinary_probability_roundoff": rounding,
            "study_kind": "Exposed T2 mechanism probes and retrospective replay; no independent confirmation",
            "new_empirical_observations": 0, "human_annotations": 0, "new_confirmatory_units": 0}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = diagnostic()
    path = HERE / "results/diagnostic.json"
    if args.check:
        if read(path) != result:
            raise ValueError("First diagnostic changed")
    else:
        write(path, result)
    print(json.dumps({"status": "PASS", "historical_audit_packets": len(result["replays"]),
                      "truncated_packet_refused": True, "human_annotations": 0,
                      "mode": "replay" if args.check else "first diagnostic"}, sort_keys=True))


if __name__ == "__main__":
    main()
