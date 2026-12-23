"""Human-review action suggestions; these do not diagnose or confirm pollution."""
import pandas as pd


def build_action_plan(scored: pd.DataFrame, scenario: str) -> pd.DataFrame:
    if scored.empty:
        return pd.DataFrame(columns=["Priority", "Signal to review", "Suggested action", "Verification"])

    flagged = scored[scored["status"].isin(["Warning", "Critical"]) | scored["ml_anomaly"]]
    count = int(len(flagged))
    max_probability = float(scored["event_probability"].max()) if "event_probability" in scored else 0.0
    actions = [{
        "Priority": "High" if count else "Routine",
        "Signal to review": f"{count} observations are currently flagged by the screening models",
        "Suggested action": "Check sensor calibration, inspect timestamps, and repeat readings at flagged stations.",
        "Verification": "Compare repeat measurements with a calibrated instrument before escalation.",
    }]

    if scenario == "Agricultural runoff":
        actions.append({"Priority": "High" if max_probability >= .35 else "Routine",
            "Signal to review": "Nitrate, phosphate and turbidity pattern",
            "Suggested action": "Prioritise paired upstream/downstream sampling after runoff conditions; review land-use context with local experts.",
            "Verification": "Confirm nutrients through laboratory analysis and record rainfall/flow context."})
    elif scenario == "Sewage overflow":
        actions.append({"Priority": "High" if max_probability >= .35 else "Routine",
            "Signal to review": "Dissolved-oxygen, phosphate and turbidity pattern",
            "Suggested action": "Request environmental-team review of wastewater infrastructure and collect confirmatory samples.",
            "Verification": "Use approved laboratory indicators and documented sampling procedures."})
    elif scenario == "Industrial event":
        actions.append({"Priority": "High" if max_probability >= .35 else "Routine",
            "Signal to review": "Conductivity, turbidity and pH pattern",
            "Suggested action": "Review authorised discharge records and compare repeat samples along the river reach.",
            "Verification": "Confirm readings with calibrated instruments and independent laboratory results."})
    else:
        actions.append({"Priority": "Routine", "Signal to review": "No event-specific scenario selected",
            "Suggested action": "Continue scheduled monitoring and maintain sensor calibration records.",
            "Verification": "Review trends over time and investigate only when repeatable deviations appear."})

    actions.append({"Priority": "Routine", "Signal to review": "Evidence and audit trail",
        "Suggested action": "Save the observation export, station metadata, model version and reviewer notes.",
        "Verification": "Ensure every investigation decision can be traced to its underlying measurements."})
    return pd.DataFrame(actions)
