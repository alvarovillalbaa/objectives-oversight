"""Portable study inputs and ordered review events using FND-01 contracts."""

from pathlib import Path
import hashlib

from research_contracts import validate, verify_payloads

from objectives_oversight.io import digest, require, write


def reference(directory, name, scope="payload"):
    return {"artifact_id": name.removesuffix(".json"), "locator": name, "hash_scope": scope,
            "sha256": hashlib.sha256((directory / name).read_bytes()).hexdigest()}


def checked(directory, name, document, kind):
    errors = validate(document, kind, root=directory) + verify_payloads(document, root=directory)
    require(not errors, str(errors))
    write(directory / name, document)


def emit(directory, dataset, protocol, stage, revision, timestamp):
    directory = Path(directory)
    write(directory / "protocol.json", protocol)
    metadata = {"schema_version": "0.1.0", "dataset_id": "ai04-" + stage + "-dataset", "project_id": "AI-04",
        "payload": reference(directory, "dataset.json"), "source_url": "urn:ai04:invented-allocation-worlds",
        "source_version": protocol["version"], "accessed_on": timestamp[:10], "evidence_class": "synthetic_fixture",
        "rights": {"status": "permission_confirmed", "basis": "Original task-created synthetic fixtures authorized for this research",
                   "allowed_uses": ["offline_research", "redistribution"], "redistribution": "allowed"},
        "sensitivity": "synthetic_only", "row_count": len(dataset),
        "splits": [{"name": stage, "record_ids": [c["trace"]["task_id"] for c in dataset]}],
        "split_policy": {"grouping_key": "entire synthetic source group", "time_policy": "distinct pilot/main group namespace and seed",
            "deduplication_policy": "stable unique task IDs; whole source group retained in one stage",
            "holdout_access_policy": "main outcomes not analyzed until computational input freeze"},
        "parent_dataset_ids": [], "limitations": ["No real-world records or empirical prevalence; fixed fault templates."]}
    checked(directory, "dataset-manifest.json", metadata, "dataset")
    arms = []
    from experiments.study import ARMS, UNAVAILABLE
    for arm in ARMS + UNAVAILABLE:
        name = "config-" + arm.replace("/", "-") + ".json"
        config = {"arm": arm, "answerer": "answerer-fixed", "adapter": "scripted-v1" if arm in ARMS else "unavailable",
                  "objective_version": "0.1.0", "rubric_version": "allocation-rubric-v1", "external_calls": 0}
        write(directory / name, config)
        arms.append({"arm_id": arm.replace("/", "-"), "kind": "mock" if arm in ARMS else "model",
            "configuration_ref": name, "configuration_sha256": hashlib.sha256((directory / name).read_bytes()).hexdigest(),
            "budget": {"max_model_calls": 0, "max_tool_calls": 0, "max_input_tokens": 0, "max_output_tokens": 0,
                       "max_wall_time_ms": 180000, "max_spend": {"amount": 0, "currency": "USD"}}})
    manifest = {"schema_version": "0.1.0", "experiment_id": "ai04-" + stage, "project_id": "AI-04",
        "study_stage": "pilot" if stage == "pilot" else "confirmatory", "protocol_id": protocol["version"],
        "protocol_sha256": hashlib.sha256((directory / "protocol.json").read_bytes()).hexdigest(),
        "code_revision": revision, "dependency_lock_sha256": hashlib.sha256((directory.parent.parent / "protocols/dependencies.json").read_bytes()).hexdigest(),
        "input_artifacts": [reference(directory, "dataset.json")],
        "input_manifests": [reference(directory, "dataset-manifest.json", "manifest")], "arms": arms,
        "scenario_ids": [c["trace"]["task_id"] for c in dataset], "seed_policy": str(protocol[stage]),
        "repetitions_per_scenario": 1, "independent_unit": "synthetic-source-group",
        "split_policy": protocol["splits"], "metrics": [{"metric_id": "consequential-error-among-accepted",
            "definition": "independent severe gold among all accepted tasks; jointly report coverage",
            "unit": "fraction", "direction": "minimize", "denominator": "all accepted tasks",
            "aggregation": "pooled ratio and paired source-group bootstrap at matched coverage"}],
        "primary_metric_id": "consequential-error-among-accepted", "failure_policy": protocol["failure_policy"],
        "analysis_plan": protocol["primary_comparison"], "stopping_rule": protocol["stopping"],
        "limitations": ["Frozen local synthetic experiment, not public preregistration or human/model review evidence."]}
    checked(directory, "experiment.json", manifest, "experiment")
    events = []
    for seq, (name, event_stage) in enumerate([("dataset.json", "observation_received"),
                                               ("decisions.json", "validation"), ("analysis.json", "completion")]):
        events.append({"schema_version": "0.1.0", "event_id": stage + "-event-" + str(seq),
            "run_id": "ai04-" + stage, "request_id": "ai04-" + stage + "-batch", "sequence": seq,
            "timestamp": timestamp, "stage": event_stage, "status": "ok",
            "input_refs": [reference(directory, "dataset.json")], "output_refs": [reference(directory, name)],
            "redaction": "synthetic_no_redaction_needed", "message": "Recorded synthetic batch artifact; no execution authority"})
        errors = validate(events[-1], "trace-event", root=directory) + verify_payloads(events[-1], root=directory)
        require(not errors, str(errors))
    write(directory / "trace-events.json", events)
