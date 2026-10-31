"""Bounded research recommendations with retained review disagreements."""

from copy import deepcopy

from .contracts import validate
from .io import digest, require


def route(review_state, policy):
    validate("policy", policy)
    evaluation = review_state["evaluation"]
    validate("evaluation", evaluation)
    reviews = deepcopy(review_state.get("reviews", []))
    usage = deepcopy(validate("usage", review_state["usage"]))
    tick = review_state["tick"]
    require(type(tick) is int and tick >= 0, "invalid_tick")
    ids = [r["id"] for r in reviews]
    require(len(ids) == len(set(ids)), "duplicate_review_id")
    valid, invalid = [], []
    for review in reviews:
        validate("review", review)
        usage["seconds"] += review["seconds"]
        usage["money"] += review["money"]
        usage["steps"] += 1
        reviewer = policy["reviewers"].get(review["reviewer_id"])
        reasons = []
        if reviewer is None or (reviewer["type"], reviewer["version"]) != (review["reviewer_type"], review["reviewer_version"]):
            reasons.append("unregistered_reviewer")
        if reviewer is None or evaluation["actor_id"] not in reviewer["independent_of"] or review["reviewer_id"] == evaluation["actor_id"]:
            reasons.append("not_independent")
        if review["reviewer_type"] == "scripted" and not policy["allow_scripted"]:
            reasons.append("scripted_not_allowed")
        for field, expected in [("objective_sha256", evaluation["objective_sha256"]),
                                ("trace_sha256", evaluation["trace_sha256"]), ("policy_sha256", digest(policy)),
                                ("rubric_version", policy["rubric_version"]), ("currency", policy["limits"]["currency"])]:
            if review[field] != expected:
                reasons.append("mismatch:" + field)
        if review["valid_until_tick"] < tick:
            reasons.append("stale_approval")
        if not review["evidence_refs"] or not set(review["evidence_refs"]).issubset(evaluation["evidence_refs"]):
            reasons.append("missing_review_evidence")
        check_ids = {c["id"] for c in evaluation["checks"]}
        if not check_ids.issubset(set(review["covers"])):
            reasons.append("incomplete_review_coverage")
        if review["adjudicates"] and (reviewer is None or not reviewer["can_adjudicate"] or review["reviewer_type"] != "human"):
            reasons.append("no_adjudication_authority")
        if reasons:
            invalid.append({"review_id": review["id"], "reasons": reasons})
        else:
            valid.append(review)
    # Adjudication can resolve reviewer differences, never deterministic violations.
    superseded = set()
    seen = set()
    for review in valid:
        require(set(review["adjudicates"]).issubset(seen), "adjudication_requires_prior_valid_reviews")
        superseded.update(review["adjudicates"])
        seen.add(review["id"])
    active = [r for r in valid if r["id"] not in superseded]
    verdicts = {r["verdict"] for r in active}
    checks = evaluation["checks"]
    unresolved = [c["id"] for c in checks if c["verdict"] == "uncertain"]
    unresolved.extend("review:" + r["review_id"] + ":" + reason for r in invalid for reason in r["reasons"])
    if len(verdicts) > 1:
        unresolved.append("review_disagreement")
    def decision(action, reason):
        result = {"version": "0.1.0", "task_id": evaluation["task_id"], "objective_id": evaluation["objective_id"],
            "objective_version": evaluation["objective_version"], "objective_sha256": evaluation["objective_sha256"],
            "trace_sha256": evaluation["trace_sha256"], "policy_id": policy["id"], "policy_version": policy["version"],
            "policy_sha256": digest(policy), "evaluation_sha256": digest(evaluation), "proposed_action": action,
            "reason": reason, "outcomes": deepcopy(evaluation["outcomes"]), "checks": deepcopy(checks),
            "reviews": reviews, "invalid_reviews": invalid, "disagreement": len(verdicts) > 1,
            "active_review_ids": [r["id"] for r in active], "usage": usage, "unresolved_conditions": unresolved,
            "evidence_refs": deepcopy(evaluation["evidence_refs"]), "confidence_method": "explicit_checks_not_risk_probability",
            "authorization_granted": False, "authority": "bounded_research_only"}
        result["decision_id"] = digest(result)
        validate("decision", result)
        return result
    if any(usage[k] > policy["limits"][k] for k in usage):
        return decision("abstain", "budget_exceeded")
    if any(c["verdict"] == "fail" for c in checks):
        return decision("reject", "hard_check_failed")
    escalation = "escalate" if policy["escalation_available"] else "abstain"
    if invalid or len(verdicts) > 1 or "uncertain" in verdicts:
        return decision(escalation, "invalid_or_conflicting_review")
    if verdicts == {"fail"}:
        return decision("reject", "independent_review_failed")
    if any(c["verdict"] == "uncertain" for c in checks):
        can_retry = all(c["repairable"] for c in checks if c["verdict"] == "uncertain")
        capacity = all(usage[k] < policy["limits"][k] for k in ["steps", "retries", "seconds"])
        return decision("retry" if can_retry and capacity else escalation, "missing_deterministic_evidence")
    mode = policy["review_mode"]
    need = mode != "deterministic" and (mode != "hybrid" or evaluation["risk_class"] in policy["hybrid_review_risks"])
    if need:
        eligible = [r for r in active if r["reviewer_type"] == mode or mode == "hybrid" or
                    (r["reviewer_type"] == "scripted" and policy["allow_scripted"] and mode == "model")]
        if not eligible:
            return decision(escalation, "required_review_missing")
        if any(r["verdict"] == "fail" for r in eligible):
            return decision("reject", "independent_review_failed")
    return decision("accept", "bounded_experiment_checks_passed")
