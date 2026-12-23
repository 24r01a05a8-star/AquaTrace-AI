import streamlit as st
import plotly.express as px
from src.page_helpers import setup_page, get_page_data, latest_by_station, feature_labels
scenario = setup_page("Live Water Quality Monitoring", "Explore sensor readings and model-assessed station conditions.")
raw, scored, models = get_page_data(scenario)
labels = feature_labels()
parameter = st.selectbox("Water-quality parameter", list(labels), format_func=lambda x: labels[x])
fig = px.line(raw, x="timestamp", y=parameter, color="station", markers=True,
              title=f"{labels[parameter]} across monitoring stations")
fig.update_layout(height=430, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
st.plotly_chart(fig, use_container_width=True)
latest = latest_by_station(scored)
a,b,c = st.columns(3)
a.metric("Stations monitored", latest.station.nunique())
b.metric("Stations flagged", int(latest.status.ne("Normal").sum()))
c.metric("Mean estimated stress", f"{latest.predicted_stress.mean():.1f}/100")
st.subheader("Latest readings with AI assessment")
st.dataframe(latest[["station","area","ph","turbidity_ntu","dissolved_oxygen_mg_l","event_probability","ml_anomaly","predicted_stress","status"]], hide_index=True, use_container_width=True)
st.caption("All readings are synthetic demonstration data, not live sensor measurements.")
