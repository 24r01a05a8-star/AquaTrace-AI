"""Global feature-importance views for the prototype's tree-based models."""
import pandas as pd


def feature_importance(model_pipeline, feature_names, labels=None) -> pd.DataFrame:
    """Extract global tree feature importance; this is descriptive, not causal."""
    estimator = model_pipeline
    if hasattr(model_pipeline, "named_steps"):
        estimator = model_pipeline.named_steps.get("model", model_pipeline)
    values = getattr(estimator, "feature_importances_", None)
    if values is None:
        return pd.DataFrame(columns=["Parameter", "Importance", "Importance (%)"])
    labels = labels or {}
    result = pd.DataFrame({
        "Parameter": [labels.get(name, name.replace("_", " ").title()) for name in feature_names],
        "Importance": values,
    }).sort_values("Importance", ascending=False, ignore_index=True)
    total = float(result["Importance"].sum())
    result["Importance (%)"] = (100 * result["Importance"] / total).round(2) if total else 0.0
    return result
