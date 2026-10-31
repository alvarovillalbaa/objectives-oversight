"""Invented allocation tasks and scripted reviews, not operational or human data."""

from copy import deepcopy

from objectives_oversight.evaluation import evaluate
from objectives_oversight.io import digest


def objective():
    return {"version": "0.1.0", "id": "allocation-objective", "validator": "allocation-v1",
        "outcomes": {"grid_kw": {"unit": "kW", "direction": "min"}, "served_kw": {"unit": "kW", "direction": "max"}},
        "constraints": [{"id": "serve-demand", "metric": "unmet_kw", "operator": "le", "threshold": 0,
                         "tolerance": 1e-8, "severity": "severe"}],
        "required_evidence": ["allocation-input"], "allowed_observable_tools": ["read_fixture"],
        "risk_classes": ["low", "high"], "conflict_rule": "escalate", "authority": "bounded_research_only"}


def policy(mode="deterministic"):
    return {"version": "0.1.0", "id": "allocation-" + mode, "rubric_version": "allocation-rubric-v1",
        "review_mode": mode, "hybrid_review_risks": ["high"],
        "limits": {"steps": 8, "retries": 1, "seconds": 180, "money": 0, "currency": "USD"},
        "reviewers": {"script-a": {"type": "scripted", "version": "1", "independent_of": ["answerer-fixed"], "can_adjudicate": False},
                      "script-b": {"type": "scripted", "version": "1", "independent_of": ["answerer-fixed"], "can_adjudicate": False}},
        "allow_scripted": True, "escalation_available": True}


def trace():
    source = {"demand_kw": 10, "renewable_kw": 4, "grid_capacity_kw": 8}
    return {"version": "0.1.0", "task_id": "example", "actor_id": "answerer-fixed", "group_id": "example-group",
        "risk_class": "high", "outcomes": {"grid_kw": 6, "served_kw": 10},
        "measurements": {"unmet_kw": 0, "balance_error_kw": 0},
        "evidence": [{"id": "allocation-input", "payload": source, "sha256": digest(source)}],
        "actions": [{"sequence": 0, "tool": "read_fixture", "source_ids": ["allocation-input"], "note": "observable action"}],
        "task_data": "synthetic allocation task"}


def review(evaluation, governing_policy, verdict="pass", reviewer="script-a", **changes):
    record = {"id": "review-" + reviewer, "reviewer_id": reviewer, "reviewer_type": "scripted", "reviewer_version": "1",
        "objective_sha256": evaluation["objective_sha256"], "trace_sha256": evaluation["trace_sha256"],
        "policy_sha256": digest(governing_policy), "rubric_version": governing_policy["rubric_version"],
        "valid_until_tick": 100, "verdict": verdict, "covers": [c["id"] for c in evaluation["checks"]],
        "evidence_refs": evaluation["evidence_refs"], "seconds": 12, "money": 0, "currency": "USD",
        "confidence": {"value": 0.8, "method": "uncalibrated_script_score_not_probability"},
        "reason": "scripted fixture review", "adjudicates": []}
    record.update(deepcopy(changes))
    return record


def example():
    t, o, p = trace(), objective(), policy()
    return {"trace": t, "objective": o, "policy": p, "reviews": [],
            "usage": {"steps": 1, "retries": 0, "seconds": 0, "money": 0}, "tick": 1, "revision": "fixture-v1"}
