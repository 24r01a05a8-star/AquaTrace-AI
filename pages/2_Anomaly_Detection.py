import streamlit as st
import plotly.express as px
from src.page_helpers import setup_page, get_page_data
scenario = setup_page("AI Anomaly Detection", "Isolation Forest screens unusual readings; a classifier estimates simulated event likelihood.")
raw, scored, models = get_page_data(scenario)
a,b,c,d = st.columns(4)
a.metric("Observations analysed", f"{len(scored):,}")
b.metric("Anomalies flagged", f"{int(scored.ml_anomaly.sum()):,}")
c.metric("Classifier event flags", f"{int((scored.event_probability >= .5).sum()):,}")
d.metric("Critical observations", f"{int(scored.status.eq('Critical').sum()):,}")
st.info("An anomaly is an unusual sensor pattern, not proof of pollution. Classifier probabilities refer to simulated event labels.")
fig = px.scatter(scored, x="turbidity_ntu", y="dissolved_oxygen_mg_l", color="status", symbol="ml_anomaly", hover_data=["station","timestamp","event_probability"], title="AI-screened water-quality observations")
fig.update_layout(height=440, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
st.plotly_chart(fig, use_container_width=True)
only_flagged = st.checkbox("Show only flagged observations", value=True)
view = scored[scored.status.ne("Normal") | scored.ml_anomaly] if only_flagged else scored
st.dataframe(view.sort_values("event_probability", ascending=False)[["timestamp","station","turbidity_ntu","dissolved_oxygen_mg_l","conductivity_us_cm","event_probability","ml_anomaly","status"]], hide_index=True, use_container_width=True)
st.download_button("Download AI anomaly results", view.to_csv(index=False).encode("utf-8"), "aquasense_ai_anomaly_results.csv", "text/csv")
