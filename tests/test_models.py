import numpy as np
from src.data_generator import FEATURES, generate_data
from src.model_service import train_models, predict_observations, rank_candidate_areas


def test_synthetic_dataset_shape_and_columns():
    df = generate_data("Industrial event", seed=24)
    assert len(df) == 6 * 14 * 4
    assert set(FEATURES).issubset(df.columns)
    assert df.event_label.isin([0, 1]).all()


def test_model_pipeline_returns_valid_outputs():
    models = train_models()
    assert set(models[3]) == {"Accuracy", "Precision", "Recall", "F1-score"}
    assert all(0 <= value <= 1 for value in models[3].values())
    assert models[4]["MAE"] >= 0 and models[4]["RMSE"] >= 0
    scored = predict_observations(generate_data("Agricultural runoff", seed=77), models)
    assert {"event_probability", "ml_anomaly", "predicted_stress", "status"}.issubset(scored.columns)
    assert scored.event_probability.between(0, 1).all()
    assert scored.predicted_stress.between(0, 100).all()


def test_source_ranking_is_sorted():
    data = generate_data("Sewage overflow", seed=90).sort_values("timestamp").groupby("station", as_index=False).tail(1)
    ranked = rank_candidate_areas(data, "Sewage overflow")
    assert len(ranked) == 4
    assert np.all(np.diff(ranked["Evidence score"].to_numpy()) <= 1e-9)
