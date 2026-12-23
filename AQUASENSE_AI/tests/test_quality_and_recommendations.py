import pandas as pd
from src.data_quality import assess_data_quality
from src.recommendations import build_action_plan


def test_quality_flags_missing_and_duplicate_records():
    frame = pd.DataFrame({
        "timestamp": ["2026-01-01", "2026-01-01"],
        "station": ["S1", "S1"],
        "ph": [7.0, None],
        "temperature_c": [25.0, 25.0],
        "turbidity_ntu": [5.0, 5.0],
        "dissolved_oxygen_mg_l": [7.0, 7.0],
        "conductivity_us_cm": [400.0, 400.0],
        "nitrate_mg_l": [1.0, 1.0],
        "phosphate_mg_l": [0.1, 0.1],
    })
    result = assess_data_quality(frame)
    assert result["missing_pct"] > 0
    assert result["duplicate_rows"] == 1
    assert 0 <= result["score"] <= 100


def test_action_plan_has_verification_steps():
    frame = pd.DataFrame({
        "status": ["Warning"], "ml_anomaly": [True], "event_probability": [0.7]
    })
    plan = build_action_plan(frame, "Industrial event")
    assert len(plan) >= 3
    assert plan["Verification"].str.len().gt(0).all()
