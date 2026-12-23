import streamlit as st
import plotly.express as px
from src.page_helpers import setup_page, get_page_data, feature_labels
from src.explainability import feature_importance

scenario = setup_page("Explainable AI", "Inspect which sensor variables influence the tree models globally.")
raw, scored, models = get_page_data(scenario)
labels = feature_labels()
classifier_importance = feature_importance(models[0], list(labels), labels)
regressor_importance = feature_importance(models[2], list(labels), labels)

tab1, tab2 = st.tabs(["Pollution-event classifier", "Composite stress regressor"])
with tab1:
    st.subheader("Global classifier feature importance")
    fig = px.bar(classifier_importance.sort_values("Importance"), x="Importance", y="Parameter", orientation="h", title="Relative contribution to Random Forest splits")
    fig.update_layout(height=390, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(classifier_importance, hide_index=True, use_container_width=True)
with tab2:
    st.subheader("Global regression feature importance")
    fig = px.bar(regressor_importance.sort_values("Importance"), x="Importance", y="Parameter", orientation="h", title="Relative contribution to Random Forest splits")
    fig.update_layout(height=390, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(regressor_importance, hide_index=True, use_container_width=True)

st.warning("Feature importance describes how a model used variables across its training data. It does not explain an individual prediction, establish causation, or prove a pollution source.")
combined = classifier_importance.rename(columns={"Importance": "Classifier importance", "Importance (%)": "Classifier importance (%)"}).merge(regressor_importance.rename(columns={"Importance": "Regressor importance", "Importance (%)": "Regressor importance (%)"}), on="Parameter", how="outer")
st.download_button("Download feature-importance report", combined.to_csv(index=False).encode("utf-8"), "aquasense_feature_importance.csv", "text/csv")
