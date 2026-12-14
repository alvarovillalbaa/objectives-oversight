"""Reconcile stratified audit packets with their complete registered frame."""

import argparse
from copy import deepcopy
from fractions import Fraction
import hashlib
from pathlib import Path
import re

import objectives_oversight
from objectives_oversight import audit, estimate
from objectives_oversight.contracts import DECISION, validate
from objectives_oversight.io import canonical, digest, read, require, write

VERSION = "ai04-registered-audit-1.0.0"
PLAN_VERSION = "ai04-audit-plan-1.0.0"
BASELINE_SHA256 = "eb379eaeaabfe2479943c1aecfbf98762f90c0efaa3c7d60ed4bc9e877ebf5c9"
HERE = Path(__file__).resolve().parent


def implementation():
    require(hashlib.sha256((HERE / "baseline.json").read_bytes()).hexdigest() == BASELINE_SHA256,
            "pinned_audit_baseline_manifest_changed")
    baseline = read(HERE / "baseline.json")
    root = Path(objectives_oversight.__file__).resolve().parent
    actual = {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in sorted(root.glob("*.py"))}
    require(actual == baseline["files"], "pinned_audit_implementation_changed")
    return {"baseline_sha256": digest(baseline),
            "successor_source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


def frame_digest(batch):
    canonical(batch)
    require(isinstance(batch, list) and batch, "nonempty_decision_frame_required")
    require(all(isinstance(r, dict) and isinstance(r.get("decision_id"), str) for r in batch), "invalid_frame_identity")
    ids = [r["decision_id"] for r in batch]
    require(len(ids) == len(set(ids)), "duplicate_frame_decision")
    for row in batch:
        # Historical study records retain additional observation/ablation data.
        # Validate the public projection and bind the entire unmodified record.
        validate("decision", {k: row[k] for k in DECISION["properties"] if k in row})
        require(row["decision_id"] == digest({k: v for k, v in row.items() if k != "decision_id"}), "decision_content_digest_mismatch")
    return digest(sorted(batch, key=lambda r: r["decision_id"]))


def registered_audit(batch, plan):
    binding = implementation()
    require(isinstance(plan, dict) and set(plan) == {"version", "seed", "per_stratum", "expected_decision_frame_sha256"}, "explicit_supported_audit_plan_required")
    canonical(plan)
    require(plan["version"] == PLAN_VERSION, "unsupported_audit_plan")
    require(type(plan["seed"]) is int and type(plan["per_stratum"]) is int and plan["per_stratum"] > 0, "invalid_sampling_plan")
    h = plan["expected_decision_frame_sha256"]
    require(isinstance(h, str) and re.fullmatch(r"[0-9a-f]{64}", h), "register_full_decision_frame_hash")
    require(frame_digest(batch) == h, "registered_decision_frame_changed")
    packet = audit(batch, {"seed": plan["seed"], "per_stratum": plan["per_stratum"]})
    return {"version": VERSION, "plan_sha256": digest(plan), "decision_frame_sha256": h,
            "implementation": binding, "packet": packet,
            "claim_limit": "Sampling integrity of the supplied frame; hashes do not authenticate decisions, label truth, human independence or omitted cases."}


def registered_estimate(packet, batch, plan, labels, stratum):
    expected = registered_audit(batch, plan)
    require(canonical(packet) == canonical(expected), "audit_packet_differs_from_registered_frame_replay")
    require(isinstance(labels, dict), "explicit_labels_required")
    linkage = expected["packet"]["linkage"]
    selected = {r["audit_id"] for r in linkage}
    require(set(labels).issubset(selected), "label_outside_selected_packet")
    require(all(type(label) is bool for label in labels.values()), "audit_labels_must_be_boolean")
    target = [r for r in linkage if r["stratum"] == stratum]
    require(target and all(r["audit_id"] in labels for r in target), "missing_stratum_or_selected_label")
    frame = next(f for f in expected["packet"]["frames"] if f["stratum"] == stratum)
    # Uniform sampling within one stratum makes HT total/N exactly mean(y).
    # Keep the historical float evaluation visible without clipping its roundoff.
    legacy_value = estimate(expected["packet"], labels, stratum)
    exact = Fraction(sum(labels[r["audit_id"]] for r in target), len(target))
    return {"version": VERSION, "packet_sha256": digest(packet), "labels_sha256": digest(labels),
            "plan_sha256": digest(plan), "decision_frame_sha256": expected["decision_frame_sha256"],
            "stratum": stratum, "frame": deepcopy(frame), "estimated_fraction": float(exact),
            "exact_fraction": {"numerator": exact.numerator, "denominator": exact.denominator},
            "legacy_ht_float_estimate": legacy_value,
            "unit": "1", "selected_labels": len(target), "uncertainty": None,
            "uncertainty_reason": "No population uncertainty analysis is supplied by this integrity profile.",
            "human_or_physical_validation": False,
            "claim_limit": "Conditional on supplied labels and complete registered frame; no human review or label accuracy is inferred."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch", type=Path, required=True)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    write(args.out, registered_audit(read(args.batch), read(args.plan)))


if __name__ == "__main__":
    main()
