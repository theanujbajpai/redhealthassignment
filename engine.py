import json
from typing import List, Dict, Any


# Optional weights configuration (can also be made dynamic)
WEIGHTS = {
    "performanceScore": 0.4,
    "seniorityMonths": 0.2,
    "targetAchievedPercent": 0.3,
    "activeClients": 0.1
}


def normalize(values: List[float]) -> List[float]:
    min_val = min(values)
    max_val = max(values)
    if min_val == max_val:
        return [1.0 for _ in values]  # all same, treat equally
    return [(v - min_val) / (max_val - min_val) for v in values]


def generate_justification(agent: Dict[str, Any]) -> str:
    parts = []
    if agent["performanceScore"] > 80:
        parts.append("high performance")
    if agent["seniorityMonths"] > 12:
        parts.append("long-term contribution")
    if agent["targetAchievedPercent"] > 75:
        parts.append("strong target achievement")
    if agent["activeClients"] > 10:
        parts.append("high workload")

    if not parts:
        return "average contribution"
    return " and ".join(parts).capitalize()


def allocate_discounts(siteKitty: float, salesAgents: List[Dict[str, Any]]) -> Dict[str, Any]:
    # Extract attribute lists
    ps = [a["performanceScore"] for a in salesAgents]
    sm = [a["seniorityMonths"] for a in salesAgents]
    tp = [a["targetAchievedPercent"] for a in salesAgents]
    ac = [a["activeClients"] for a in salesAgents]

    # Normalize
    ps_n = normalize(ps)
    sm_n = normalize(sm)
    tp_n = normalize(tp)
    ac_n = normalize(ac)

    # Calculate weighted score
    weighted_scores = []
    for i in range(len(salesAgents)):
        score = (
            ps_n[i] * WEIGHTS["performanceScore"]
            + sm_n[i] * WEIGHTS["seniorityMonths"]
            + tp_n[i] * WEIGHTS["targetAchievedPercent"]
            + ac_n[i] * WEIGHTS["activeClients"]
        )
        weighted_scores.append(score)

    total_score = sum(weighted_scores)

    # Final allocation
    allocations = []
    for i, agent in enumerate(salesAgents):
        if total_score == 0:
            assigned = siteKitty / len(salesAgents)
        else:
            assigned = (weighted_scores[i] / total_score) * siteKitty
        assigned = round(assigned, 2)

        allocations.append({
            "id": agent["id"],
            "assignedDiscount": assigned,
            "justification": generate_justification(agent)
        })

    return {"allocations": allocations}
