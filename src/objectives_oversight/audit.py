"""Uniform sampling in declared strata with known inclusion probabilities."""

from copy import deepcopy
import random

from .io import digest, require


def audit(batch, sampling_plan):
    require(type(sampling_plan["seed"]) is int, "invalid_audit_seed")
    require(type(sampling_plan["per_stratum"]) is int and sampling_plan["per_stratum"] > 0, "invalid_audit_count")
    ids = [row["decision_id"] for row in batch]
    require(len(ids) == len(set(ids)), "duplicate_audit_decision")
    rng = random.Random(sampling_plan["seed"])
    strata = {}
    for row in batch:
        strata.setdefault(row["proposed_action"], []).append(row)
    frames, packet = [], []
    for stratum, rows in sorted(strata.items()):
        rows = sorted(rows, key=lambda r: r["decision_id"])
        n = min(len(rows), sampling_plan["per_stratum"])
        frames.append({"stratum": stratum, "N": len(rows), "n": n, "probability": n / len(rows)})
        for row in rng.sample(rows, n):
            # Mask actor, objective score, router action and answerer identity in rater view.
            packet.append({"audit_id": digest({"decision": row["decision_id"], "seed": sampling_plan["seed"]}),
                "decision_id": row["decision_id"], "task_id": row["task_id"], "stratum": stratum,
                "inclusion_probability": n / len(rows), "trace_sha256": row["trace_sha256"]})
    rng.shuffle(packet)
    return {"version": "0.1.0", "plan": deepcopy(sampling_plan), "frame_sha256": digest(sorted(ids)),
            "frames": frames, "linkage": packet,
            "blinded_packet": [{k: r[k] for k in ["audit_id", "trace_sha256"]} for r in packet]}


def estimate(packet, labels, stratum):
    """Horvitz-Thompson total / known frame size, not selected-case prevalence."""
    rows = [r for r in packet["linkage"] if r["stratum"] == stratum]
    frame = next((s for s in packet["frames"] if s["stratum"] == stratum), None)
    require(frame is not None, "no_such_stratum")
    require(all(r["audit_id"] in labels and type(labels[r["audit_id"]]) is bool for r in rows), "missing_audit_label")
    return sum(labels[r["audit_id"]] / r["inclusion_probability"] for r in rows) / frame["N"]
