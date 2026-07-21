"""Transparent demo risk scoring, not a vulnerability assessment."""

WEIGHTS = {21: 5, 23: 5, 22: 2, 554: 3, 80: 1, 443: 1, 8080: 2}


def analyze_risk(open_ports: list[int]) -> dict[str, int | str]:
    score = sum(WEIGHTS.get(port, 0) for port in open_ports)
    severity = "High" if score >= 7 else "Medium" if score >= 3 else "Low"
    return {"risk_score": score, "severity": severity}
