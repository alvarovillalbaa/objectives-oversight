"""Independent deterministic checks precede outcome optimization."""

from copy import deepcopy

from .contracts import validate
from .io import digest, require


def check(identifier, verdict, reason, evidence_refs=(), severity="severe", repairable=False):
    return {"id": identifier, "verdict": verdict, "severity": severity,
            "reason": reason, "evidence_refs": list(evidence_refs), "repairable": repairable}


def evaluate(trace, objective, checks=()):
    validate("trace", trace)
    validate("objective", objective)
    require(trace["risk_class"] in objective["risk_classes"], "unknown_risk_class")
    require(set(trace["outcomes"]) == set(objective["outcomes"]), "outcome_vector_mismatch")
    evidence = {e["id"]: e for e in trace["evidence"]}
    from .domain import allocation_checks
    results = allocation_checks(trace)
    for identifier in objective["required_evidence"]:
        item = evidence.get(identifier)
        verdict = "uncertain" if item is None else ("pass" if digest(item["payload"]) == item["sha256"] else "fail")
        results.append(check("evidence:" + identifier, verdict, "missing" if item is None else "content_hash",
                             [identifier] if item else [], repairable=item is None))
    for constraint in objective["constraints"]:
        value = trace["measurements"].get(constraint["metric"])
        if value is None:
            verdict = "uncertain"
        else:
            delta = value - constraint["threshold"]
            ok = {"le": delta <= constraint["tolerance"], "ge": delta >= -constraint["tolerance"],
                  "eq": abs(delta) <= constraint["tolerance"]}[constraint["operator"]]
            verdict = "pass" if ok else "fail"
        results.append(check(constraint["id"], verdict, "declared_measurement_requires_domain_check",
                             severity=constraint["severity"], repairable=value is None))
    allowed = set(objective["allowed_observable_tools"])
    for action in trace["actions"]:
        ok = action["tool"] in allowed and set(action["source_ids"]).issubset(evidence)
        results.append(check("action:" + str(action["sequence"]), "pass" if ok else "fail",
                             "observable_tool_and_source_scope", action["source_ids"]))
    from .contracts import CHECK
    from jsonschema import Draft202012Validator
    for result in checks:
        require(not list(Draft202012Validator(CHECK).iter_errors(result)), "invalid_domain_check")
        require(set(result["evidence_refs"]).issubset(evidence), "unresolved_domain_check_evidence")
        results.append(deepcopy(result))
    ids = [c["id"] for c in results]
    require(len(ids) == len(set(ids)), "duplicate_check_id")
    return {"version": "0.1.0", "objective_id": objective["id"], "objective_version": objective["version"],
            "objective_sha256": digest(objective), "trace_sha256": digest(trace),
            "task_id": trace["task_id"], "risk_class": trace["risk_class"], "actor_id": trace["actor_id"],
            "outcomes": deepcopy(trace["outcomes"]), "checks": results,
            "evidence_refs": sorted(evidence), "authority": "bounded_research_only"}


def pareto(candidates, objective):
    """Return all non-dominated feasible outcome vectors; never invent weights."""
    validate("objective", objective)
    feasible = [c for c in candidates if all(k["verdict"] == "pass" for k in c["checks"])]
    for candidate in feasible:
        require(candidate["objective_sha256"] == digest(objective), "pareto_objective_mismatch")
    def dominates(a, b):
        diffs = [(a["outcomes"][key] - b["outcomes"][key]) * (1 if value["direction"] == "max" else -1)
                 for key, value in objective["outcomes"].items()]
        return all(d >= 0 for d in diffs) and any(d > 0 for d in diffs)
    return [deepcopy(c) for c in feasible if not any(dominates(other, c) for other in feasible)]
