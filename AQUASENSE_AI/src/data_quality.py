"""Transparent sensor-data quality checks for the AQUASENSE AI prototype."""
from __future__ import annotations
import pandas as pd

RANGE_RULES = {
    "ph": (0.0, 14.0),
    "temperature_c": (-5.0, 60.0),
    "turbidity_ntu": (0.0, 10000.0),
    "dissolved_oxygen_mg_l": (0.0, 25.0),
    "conductivity_us_cm": (0.0, 100000.0),
    "nitrate_mg_l": (0.0, 1000.0),
    "phosphate_mg_l": (0.0, 500.0),
}


def assess_data_quality(frame: pd.DataFrame) -> dict:
    """Return transparent completeness/range/duplicate checks (not a certified score)."""
    if frame.empty:
        return {"score": 0.0, "missing_pct": 0.0, "invalid_pct": 0.0,
                "duplicate_rows": 0, "parameter_summary": pd.DataFrame(),
                "invalid_counts": pd.DataFrame(), "total_rows": 0}

    available = [c for c in RANGE_RULES if c in frame.columns]
    total_cells = max(1, len(frame) * max(1, len(available)))
    missing_cells = int(frame[available].isna().sum().sum()) if available else 0
    missing_pct = 100.0 * missing_cells / total_cells

    rows = []
    invalid_total = 0
    for column in available:
        low, high = RANGE_RULES[column]
        series = pd.to_numeric(frame[column], errors="coerce")
        invalid = int(((series < low) | (series > high)).sum())
        invalid_total += invalid
        rows.append({"Parameter": column.replace("_", " ").title(),
                     "Missing readings": int(series.isna().sum()),
                     "Missing (%)": round(100 * series.isna().mean(), 2),
                     "Out-of-range readings": invalid,
                     "Allowed screening range": f"{low:g} to {high:g}"})

    invalid_pct = 100.0 * invalid_total / total_cells
    duplicate_rows = int(frame.duplicated(subset=[c for c in ["timestamp", "station"] if c in frame.columns]).sum()) if {"timestamp", "station"}.issubset(frame.columns) else 0
    duplicate_pct = 100.0 * duplicate_rows / max(1, len(frame))
    # A simple transparent prototype indicator; it is not an industry standard.
    score = max(0.0, 100.0 - 0.65 * missing_pct - 0.25 * invalid_pct - 0.10 * duplicate_pct)
    return {
        "score": round(score, 1),
        "missing_pct": round(missing_pct, 2),
        "invalid_pct": round(invalid_pct, 2),
        "duplicate_rows": duplicate_rows,
        "total_rows": int(len(frame)),
        "parameter_summary": pd.DataFrame(rows),
        "invalid_counts": pd.DataFrame(rows)[["Parameter", "Out-of-range readings"]] if rows else pd.DataFrame(),
    }
