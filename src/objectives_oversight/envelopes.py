"""FND-01 artifact, result and trace exchange without live runtime coupling."""

from pathlib import Path
import hashlib

from research_contracts import validate, verify_payloads

from .io import require, write


def artifact(directory, name, payload, revision, created_at):
    directory = Path(directory)
    path = directory / (name + ".json")
    write(path, payload, compact=True)
    document = {"schema_version": "0.1.0", "artifact_id": name, "project_id": "AI-04",
        "artifact_type": name, "producer_version": "0.1.0", "payload_path": path.name,
        "payload_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "payload_schema": "urn:ai04:" + name + ":0.1.0", "evidence_class": "synthetic_fixture",
        "units": {"time": "s", "counts": "tasks", "allocation": "kW"},
        "provenance": {"source_refs": ["urn:ai04:synthetic-study"], "created_at": created_at,
                       "producer_revision": revision, "parent_artifact_ids": []},
        "limitations": ["Synthetic evidence; no human-review, provider, operational or safety guarantee."]}
    errors = validate(document, "artifact", root=directory) + verify_payloads(document, root=directory)
    require(not errors, str(errors))
    write(directory / (name + "-artifact.json"), document)
    return document
