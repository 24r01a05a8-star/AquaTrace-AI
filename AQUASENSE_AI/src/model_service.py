"""Shared, reproducible ML pipeline for AQUASENSE AI's synthetic prototype."""
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest, RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             mean_absolute_error, mean_squared_error)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from .data_generator import FEATURES, STATIONS, generate_data

SCENARIOS = ["Industrial event", "Agricultural runoff", "Sewage overflow", "Normal conditions"]


def add_stress_target(frame: pd.DataFrame) -> pd.DataFrame:
    """Create a transparent composite indicator (not a regulatory water-quality index)."""
    out = frame.copy()
    out["stress_index"] = (
        (out["turbidity_ntu"] / 60) * 25
        + (out["conductivity_us_cm"] / 1200) * 20
        + (out["nitrate_mg_l"] / 10) * 20
        + (out["phosphate_mg_l"] / 2) * 15
        + ((8 - out["dissolved_oxygen_mg_l"]).clip(lower=0) / 8) * 20
    ).clip(0, 100)
    return out


def build_training_data() -> pd.DataFrame:
    """Combine distinct seeded scenarios so the classifier sees multiple event signatures."""
    frames = [generate_data(scenario, seed=24 + i * 37) for i, scenario in enumerate(SCENARIOS)]
    return pd.concat(frames, ignore_index=True)


def train_models(training_data: pd.DataFrame | None = None):
    data = training_data if training_data is not None else build_training_data()
    data = data.dropna(subset=["event_label"]).copy()
    x_train, x_test, y_train, y_test = train_test_split(
        data[FEATURES], data["event_label"].astype(int), test_size=0.25,
        random_state=42, stratify=data["event_label"].astype(int)
    )
    classifier = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("model", RandomForestClassifier(n_estimators=180, max_depth=10,
            min_samples_leaf=2, class_weight="balanced", random_state=42, n_jobs=-1)),
    ])
    classifier.fit(x_train, y_train)
    class_predictions = classifier.predict(x_test)
    class_metrics = {
        "Accuracy": float(accuracy_score(y_test, class_predictions)),
        "Precision": float(precision_score(y_test, class_predictions, zero_division=0)),
        "Recall": float(recall_score(y_test, class_predictions, zero_division=0)),
        "F1-score": float(f1_score(y_test, class_predictions, zero_division=0)),
    }

    normal_train = x_train.loc[y_train.to_numpy() == 0]
    anomaly_model = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("model", IsolationForest(n_estimators=180, contamination=0.06,
                                   random_state=42, n_jobs=-1)),
    ])
    anomaly_model.fit(normal_train)

    regression_data = add_stress_target(data).dropna(subset=FEATURES + ["stress_index"])
    xr_train, xr_test, yr_train, yr_test = train_test_split(
        regression_data[FEATURES], regression_data["stress_index"],
        test_size=0.25, random_state=42
    )
    regressor = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("model", RandomForestRegressor(n_estimators=180, max_depth=10,
                                        min_samples_leaf=2, random_state=42, n_jobs=-1)),
    ])
    regressor.fit(xr_train, yr_train)
    regression_predictions = regressor.predict(xr_test)
    regression_metrics = {
        "MAE": float(mean_absolute_error(yr_test, regression_predictions)),
        "RMSE": float(np.sqrt(mean_squared_error(yr_test, regression_predictions))),
    }
    return classifier, anomaly_model, regressor, class_metrics, regression_metrics


def save_models(models, directory: str | Path | None = None) -> Path:
    output = Path(directory) if directory else Path(__file__).resolve().parents[1] / "models"
    output.mkdir(parents=True, exist_ok=True)
    names = ["classification_model.pkl", "anomaly_model.pkl", "prediction_model.pkl"]
    for name, model in zip(names, models[:3]):
        joblib.dump(model, output / name)
    return output


def predict_observations(frame: pd.DataFrame, models) -> pd.DataFrame:
    classifier, anomaly_model, regressor = models[:3]
    result = frame.copy()
    x = result[FEATURES]
    result["event_probability"] = classifier.predict_proba(x)[:, 1]
    result["ml_anomaly"] = anomaly_model.predict(x) == -1
    result["predicted_stress"] = np.clip(regressor.predict(x), 0, 100)
    result["status"] = np.select(
        [result["event_probability"] >= 0.65,
         result["ml_anomaly"] | (result["event_probability"] >= 0.35)],
        ["Critical", "Warning"], default="Normal"
    )
    return result


def get_scenario_data(scenario: str, seed: int = 24) -> pd.DataFrame:
    return generate_data(scenario, seed=seed)


def rank_candidate_areas(latest: pd.DataFrame, scenario: str) -> pd.DataFrame:
    """Rank candidate reaches using upstream-relative indicator changes, not causal attribution."""
    if latest.empty:
        return pd.DataFrame()
    upstream = latest[latest["station_order"] == 1]
    if upstream.empty:
        return pd.DataFrame()
    ref = upstream.iloc[0]
    rows = []
    for _, row in latest[latest["station_order"].between(2, 5)].iterrows():
        def delta(column, direction="up"):
            a, b = row[column], ref[column]
            if pd.isna(a) or pd.isna(b):
                return 0.0
            return max(0.0, float(a - b) if direction == "up" else float(b - a))
        turb = delta("turbidity_ntu")
        cond = delta("conductivity_us_cm")
        nitrate = delta("nitrate_mg_l")
        do_drop = delta("dissolved_oxygen_mg_l", "down")
        phosphate = delta("phosphate_mg_l")
        if scenario == "Agricultural runoff":
            score = nitrate * 7 + phosphate * 8 + turb * 0.25
        elif scenario == "Sewage overflow":
            score = do_drop * 5 + phosphate * 7 + turb * 0.25 + cond * 0.01
        elif scenario == "Normal conditions":
            score = turb * 0.2 + cond * 0.008 + nitrate * 1.5 + do_drop * 1.5
        else:
            score = cond * 0.018 + turb * 0.35 + do_drop * 3
        rows.append({"Candidate area": row["area"], "Station": row["station"],
                     "Evidence score": max(0.0, score), "Turbidity change": turb,
                     "Conductivity change": cond, "Nitrate change": nitrate,
                     "Dissolved oxygen decrease": do_drop, "Phosphate change": phosphate})
    ranked = pd.DataFrame(rows).sort_values("Evidence score", ascending=False)
    total = ranked["Evidence score"].sum()
    ranked["Relative priority (%)"] = (ranked["Evidence score"] / total * 100) if total else 0.0
    return ranked.reset_index(drop=True)
