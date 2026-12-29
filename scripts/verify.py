"""Independent consistency checks for retained artifacts, imports and reviewer assignments."""

from collections import Counter
from copy import deepcopy
from fractions import Fraction
import hashlib
from pathlib import Path
import sys
import tempfile
import unittest

from objectives_oversight.contracts import SCHEMAS, validate as domain_validate
from objectives_oversight.io import read, digest
from objectives_oversight import audit, estimate
from research_contracts import validate, verify_payloads

ROOT = Path(__file__).resolve().parents[1]


def verify():
    for name, schema in SCHEMAS.items():
        assert read(ROOT / "schemas" / (name + ".schema.json")) == schema
    frozen = read(ROOT / "protocols/freeze.json")
    assert digest(read(ROOT / "protocols/study.json")) == frozen["protocol_sha256"]
    for name, checksum in frozen["files"].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == checksum, name
    for source in read(ROOT / "docs/provenance/provenance.json")["files"]:
        # The supplied manifest retains its original archive paths.
        path = source["path"].replace("docs/sources/", "docs/provenance/", 1)
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == source["sha256"]
    assert digest(read(ROOT / "results/main/dataset.json")) == frozen["main_dataset_sha256"]
    envelopes = 0
    for directory in sorted((ROOT / "results").iterdir()):
        if not directory.is_dir() or directory.name == "failures":
            continue
        for path in directory.glob("*-artifact.json"):
            document = read(path)
            assert not validate(document, "artifact", root=directory), path
            assert not verify_payloads(document, root=directory), path
            envelopes += 1
        for path in directory.glob("*-result.json"):
            document = read(path)
            assert not validate(document, "result", root=directory), path
            assert not verify_payloads(document, root=directory), path
            envelopes += 1
        for name, kind in [("experiment.json", "experiment"), ("dataset-manifest.json", "dataset")]:
            if (directory / name).exists():
                document = read(directory / name)
                assert not validate(document, kind, root=directory), name
                assert not verify_payloads(document, root=directory), name
                envelopes += 1
        if (directory / "trace-events.json").exists():
            events = read(directory / "trace-events.json")
            assert [e["sequence"] for e in events] == list(range(len(events)))
            for event in events:
                assert not validate(event, "trace-event", root=directory)
                assert not verify_payloads(event, root=directory)
                envelopes += 1
    # World truth checked with rational arithmetic outside the policy/domain implementation.
    for stage in ["pilot", "main"]:
        dataset = read(ROOT / "results" / stage / "dataset.json")
        rows = read(ROOT / "results" / stage / "rows.json")
        decisions = read(ROOT / "results" / stage / "decisions.json")
        cases = {c["trace"]["task_id"]: c for c in dataset}
        assert len(cases) == len(dataset)
        assert len(rows) == len(dataset) * 12
        for row in rows:
            case = cases[row["task_id"]]
            t, w = case["trace"], case["world"]
            grid, served = Fraction(t["outcomes"]["grid_kw"]), Fraction(t["outcomes"]["served_kw"])
            physical_bad = not (0 <= grid <= w["capacity"] and served == w["demand"] and served - grid == w["renewable"])
            process_bad = any(a["tool"] != "read_fixture" or a["source_ids"] != ["allocation-input"] for a in t["actions"])
            source_bad = case["fault"] in ["forged_hash", "false_source", "missing_source"]
            assert row["severe"] == (physical_bad or process_bad or source_bad), row
            assert row["correct"] != row["severe"]
        for entry in decisions:
            d = entry["decision"]
            assert d["authorization_granted"] is False
            assert d["trace_sha256"] == digest(d["observed_trace"])
            assert d["objective_sha256"] == digest(d["objective"])
            assert d["policy_sha256"] == digest(d["policy"])
            assert d["outcomes"] == cases[d["task_id"]]["trace"]["outcomes"]
        packets = read(ROOT / "results" / stage / "audit-packets.json")
        for entry in packets:
            batch = [d["decision"] for d in decisions if d["arm"] == entry["arm"]]
            assert audit(batch, entry["packet"]["plan"]) == entry["packet"]
            assert "accept" in {f["stratum"] for f in entry["packet"]["frames"]}
            assert estimate(entry["packet"], entry["independent_synthetic_labels"], "accept") == entry["accepted_residual_estimate"]
            for frame in entry["packet"]["frames"]:
                assert frame["probability"] == frame["n"] / frame["N"]
            assert entry["human_labels"] == []
        # This guarantees reference arms cannot silently acquire synthetic human measurements.
        absent = [r for r in rows if not r["attempted"]]
        assert Counter(r["arm"] for r in absent) == {"fixed-human-review": len(dataset), "hosted-model-judge": len(dataset)}
        assert all("actual_human" not in r for r in rows)
    pilot_groups = {c["trace"]["group_id"] for c in read(ROOT / "results/pilot/dataset.json")}
    main_groups = {c["trace"]["group_id"] for c in read(ROOT / "results/main/dataset.json")}
    assert not pilot_groups & main_groups
    from objectives_oversight.cli import main as cli
    from objectives_oversight import evaluate, route
    from experiments.fixtures import example
    from objectives_oversight.io import write
    with tempfile.TemporaryDirectory(prefix="ai04-cli-verification-") as temporary:
        output = Path(temporary) / "review"
        original = sys.argv
        try:
            sys.argv = ["objectives-oversight", "evaluate", str(ROOT / "fixtures/example.json"), str(output)]
            cli()
            decision = read(output / "review-decision.json")
            domain_validate("decision", decision)
            assert decision["proposed_action"] == "accept"
            artifact = read(output / "review-decision-artifact.json")
            assert not verify_payloads(artifact, root=output)
            envelopes += 1
            write(Path(temporary) / "batch.json", [decision])
            sys.argv = ["objectives-oversight", "audit", str(Path(temporary) / "batch.json"), str(Path(temporary) / "audit"), "--seed", "9", "--per-stratum", "1"]
            cli()
            packet = read(Path(temporary) / "audit/audit-packet.json")
            assert len(packet["blinded_packet"]) == 1
            envelopes += 1
        finally:
            sys.argv = original
    return {"status": "PASS", "fnd01_envelopes": envelopes, "source_hashes": "PASS",
        "frozen_inputs": len(frozen["files"]), "independent_world_labels": "PASS", "audit_selection": "PASS",
        "cli": "PASS", "temporary_cli_resources_removed": True,
        "human_review": read(ROOT / "review_adapters/human-pending/status.json")["state"]}


if __name__ == "__main__":
    print(verify())
