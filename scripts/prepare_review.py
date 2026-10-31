"""Create unfilled independent-human assignments, with policy/gold/answerer masked."""

from copy import deepcopy
from pathlib import Path
import random

from objectives_oversight.io import read, write, digest

ROOT = Path(__file__).resolve().parents[1]


def main():
    directory = ROOT / "review_adapters/human-pending"
    decisions = {e["decision"]["decision_id"]: e["decision"] for e in read(ROOT / "results/main/decisions.json")}
    cases = {c["trace"]["task_id"]: c for c in read(ROOT / "results/main/dataset.json")}
    packet, linkage = [], []
    for entry in read(ROOT / "results/main/audit-packets.json"):
        for assignment in entry["packet"]["linkage"]:
            d = decisions[assignment["decision_id"]]
            blinded = deepcopy(d["observed_trace"])
            blinded["task_id"] = assignment["audit_id"]
            blinded["group_id"] = digest(blinded["group_id"])
            del blinded["actor_id"]
            packet.append({"assignment_id": assignment["audit_id"], "observed_trace": blinded,
                "independent_reference": cases[d["task_id"]]["world"], "rubric_version": "allocation-rubric-v1",
                "reviewer_id": None, "verdict": None, "evidence_refs": [], "actual_seconds": None,
                "confidence_method": None, "reason": None})
            linkage.append({"assignment_id": assignment["audit_id"], "arm": entry["arm"], **assignment})
    for index, reviewer in enumerate(["rater-A", "rater-B"]):
        order = deepcopy(packet)
        random.Random(610 + index).shuffle(order)
        write(directory / (reviewer + "-assignments.json"), order, compact=True)
    write(directory / "private-linkage.json", linkage, compact=True)
    write(directory / "status.json", {"state": "PENDING", "assignments_per_rater": len(packet),
        "completed_reviews": 0, "qualified_reviewers": [], "training_seconds": None, "adjudication_seconds": None,
        "authority": "unfilled protocol only; do not represent as human evidence or permission"})
    print({"assignments_per_rater": len(packet), "completed": 0})


if __name__ == "__main__":
    main()
