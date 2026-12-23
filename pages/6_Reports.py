import streamlit as st
import pandas as pd
from src.page_helpers import setup_page, get_page_data
scenario = setup_page("Model Evaluation & Reports", "Review held-out synthetic evaluation metrics and export model outputs.")
raw, scored, models = get_page_data(scenario)
class_metrics, regression_metrics = models[3], models[4]
st.subheader("Random Forest event classifier — held-out test set")
cols = st.columns(4)
for col,(name,value) in zip(cols,class_metrics.items()): col.metric(name, f"{value:.1%}")
st.subheader("Random Forest stress regressor — held-out test set")
a,b = st.columns(2)
a.metric("MAE", f"{regression_metrics['MAE']:.3f}")
b.metric("RMSE", f"{regression_metrics['RMSE']:.3f}")
st.caption("Metrics are measured on held-out synthetic observations. They are not evidence of performance on real river data.")
st.subheader("Current scenario model outputs")
st.dataframe(scored, hide_index=True, use_container_width=True)
st.download_button("Download scored observations", scored.to_csv(index=False).encode("utf-8"), "aquasense_scored_observations.csv", "text/csv")
summary = pd.DataFrame([{"Metric":k,"Value":v} for k,v in {**class_metrics,**regression_metrics}.items()])
st.download_button("Download evaluation metrics", summary.to_csv(index=False).encode("utf-8"), "aquasense_model_metrics.csv", "text/csv")
