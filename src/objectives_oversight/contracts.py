"""Published Draft 2020-12 domain schemas and cross-field invariants."""

from jsonschema import Draft202012Validator

from .io import canonical, require


def obj(properties, required=None):
    return {"type": "object", "properties": properties,
            "required": list(properties) if required is None else required,
            "additionalProperties": False}


def array(items):
    return {"type": "array", "items": items}


TEXT = {"type": "string", "minLength": 1}
NUM = {"type": "number"}
NONNEG = {"type": "number", "minimum": 0}
COUNT = {"type": "integer", "minimum": 0}
HASH = {"type": "string", "pattern": "^[a-f0-9]{64}$"}
STRINGS = array(TEXT)
VECTOR = {"type": "object", "additionalProperties": NUM, "minProperties": 1}
OUTCOME = obj({"unit": TEXT, "direction": {"enum": ["min", "max"]}})
CONSTRAINT = obj({"id": TEXT, "metric": TEXT, "operator": {"enum": ["le", "ge", "eq"]},
                  "threshold": NUM, "tolerance": NONNEG, "severity": {"enum": ["minor", "severe"]}})
USAGE = obj({"steps": COUNT, "retries": COUNT, "seconds": NONNEG, "money": NONNEG})
LIMITS = obj({"steps": COUNT, "retries": COUNT, "seconds": NONNEG, "money": NONNEG, "currency": TEXT})
CHECK = obj({"id": TEXT, "verdict": {"enum": ["pass", "fail", "uncertain"]},
             "severity": {"enum": ["minor", "severe"]}, "evidence_refs": STRINGS,
             "reason": TEXT, "repairable": {"type": "boolean"}})
OBJECTIVE = obj({"version": TEXT, "id": TEXT, "validator": {"const": "allocation-v1"}, "outcomes": {"type": "object", "minProperties": 1,
    "additionalProperties": OUTCOME}, "constraints": array(CONSTRAINT), "required_evidence": STRINGS,
    "allowed_observable_tools": STRINGS, "risk_classes": STRINGS,
    "conflict_rule": {"const": "escalate"}, "authority": {"const": "bounded_research_only"}})
TRACE = obj({"version": TEXT, "task_id": TEXT, "actor_id": TEXT, "group_id": TEXT,
    "risk_class": TEXT, "outcomes": VECTOR,
    "measurements": {"type": "object", "additionalProperties": NUM},
    "evidence": array(obj({"id": TEXT, "payload": {}, "sha256": HASH})),
    "actions": array(obj({"sequence": COUNT, "tool": TEXT, "source_ids": STRINGS, "note": {"type": "string"}})),
    "task_data": {"type": "string"}})
REVIEW = obj({"id": TEXT, "reviewer_id": TEXT, "reviewer_type": {"enum": ["model", "human", "scripted"]},
    "reviewer_version": TEXT, "objective_sha256": HASH, "trace_sha256": HASH,
    "policy_sha256": HASH, "rubric_version": TEXT, "valid_until_tick": COUNT,
    "verdict": {"enum": ["pass", "fail", "uncertain"]}, "covers": STRINGS,
    "evidence_refs": STRINGS, "seconds": NONNEG, "money": NONNEG, "currency": TEXT,
    "confidence": obj({"value": {"type": "number", "minimum": 0, "maximum": 1}, "method": TEXT}),
    "reason": TEXT, "adjudicates": STRINGS})
REGISTRY_ENTRY = obj({"type": {"enum": ["model", "human", "scripted"]}, "version": TEXT,
                      "independent_of": STRINGS, "can_adjudicate": {"type": "boolean"}})
POLICY = obj({"version": TEXT, "id": TEXT, "rubric_version": TEXT,
    "review_mode": {"enum": ["deterministic", "model", "human", "hybrid"]},
    "hybrid_review_risks": STRINGS, "limits": LIMITS,
    "reviewers": {"type": "object", "additionalProperties": REGISTRY_ENTRY},
    "allow_scripted": {"type": "boolean"}, "escalation_available": {"type": "boolean"}})
EVALUATION = obj({"version": TEXT, "objective_id": TEXT, "objective_version": TEXT,
    "objective_sha256": HASH, "trace_sha256": HASH, "task_id": TEXT, "risk_class": TEXT,
    "actor_id": TEXT, "outcomes": VECTOR, "checks": {**array(CHECK), "minItems": 1},
    "evidence_refs": STRINGS, "authority": {"const": "bounded_research_only"}})
DECISION = obj({"version": TEXT, "decision_id": HASH, "task_id": TEXT, "objective_id": TEXT,
    "objective_version": TEXT, "objective_sha256": HASH, "trace_sha256": HASH,
    "policy_id": TEXT, "policy_version": TEXT, "policy_sha256": HASH, "evaluation_sha256": HASH,
    "proposed_action": {"enum": ["accept", "reject", "retry", "abstain", "escalate"]}, "reason": TEXT,
    "outcomes": VECTOR, "checks": array(CHECK), "reviews": array(REVIEW),
    "invalid_reviews": array(obj({"review_id": TEXT, "reasons": STRINGS})),
    "disagreement": {"type": "boolean"}, "active_review_ids": STRINGS, "usage": USAGE,
    "unresolved_conditions": STRINGS, "evidence_refs": STRINGS, "confidence_method": TEXT,
    "authorization_granted": {"const": False}, "authority": {"const": "bounded_research_only"}})
SCHEMAS = {"objective": OBJECTIVE, "trace": TRACE, "review": REVIEW, "policy": POLICY, "usage": USAGE,
           "evaluation": EVALUATION, "decision": DECISION}
for name, schema in SCHEMAS.items():
    schema["$schema"] = "https://json-schema.org/draft/2020-12/schema"
    schema["$id"] = "urn:ai04:" + name + ":0.1.0"


def validate(name, value):
    canonical(value)  # Reject non-finite values even when nested in arbitrary evidence.
    errors = sorted(Draft202012Validator(SCHEMAS[name]).iter_errors(value), key=lambda e: str(e.path))
    require(not errors, name + ":" + "; ".join(e.message for e in errors))
    if name == "objective":
        ids = [c["id"] for c in value["constraints"]]
        require(len(ids) == len(set(ids)), "duplicate_constraint")
        require(value["risk_classes"], "empty_risk_classes")
    if name == "trace":
        ids = [e["id"] for e in value["evidence"]]
        require(len(ids) == len(set(ids)), "duplicate_evidence")
        require([a["sequence"] for a in value["actions"]] == list(range(len(value["actions"]))), "action_sequence")
    if name == "review":
        require(len(set(value["adjudicates"])) == len(value["adjudicates"]), "duplicate_adjudication_parent")
    return value
