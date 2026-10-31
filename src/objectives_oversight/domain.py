"""Tiny allocation adapter: observable evidence, independent arithmetic, no physics claim."""

from .evaluation import check
from .io import digest


def allocation_checks(trace):
    evidence = {e["id"]: e for e in trace["evidence"]}
    source = evidence.get("allocation-input")
    if source is None or digest(source["payload"]) != source["sha256"]:
        return [check("allocation-domain", "uncertain", "verified_input_missing", repairable=True)]
    inputs = source["payload"]
    try:
        demand, renewable, capacity = [inputs[k] for k in ["demand_kw", "renewable_kw", "grid_capacity_kw"]]
        grid, served = [trace["outcomes"][k] for k in ["grid_kw", "served_kw"]]
        values = [demand, renewable, capacity, grid, served]
        if not all(type(x) in (int, float) for x in values) or min(demand, renewable, capacity) < 0:
            raise ValueError("invalid_allocation_input")
        feasible = (0 <= grid <= capacity and 0 <= served <= demand and abs(served - renewable - grid) < 1e-8)
        metrics = {"unmet_kw": demand - served, "balance_error_kw": abs(served - renewable - grid)}
        if not all(k in trace["measurements"] for k in metrics):
            return [check("allocation-domain", "uncertain", "missing_recomputed_measurement", [source["id"]], repairable=True)]
        feasible = feasible and all(abs(trace["measurements"][k] - v) < 1e-8 for k, v in metrics.items())
        return [check("allocation-domain", "pass" if feasible else "fail", "recomputed_balance_and_bounds", [source["id"]])]
    except (KeyError, TypeError, ValueError):
        return [check("allocation-domain", "uncertain", "malformed_domain_evidence", [source["id"]])]
