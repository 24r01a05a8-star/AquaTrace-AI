import streamlit as st
import plotly.express as px
from src.page_helpers import setup_page, get_page_data, latest_by_station
scenario = setup_page("Water Quality Prediction", "Estimate a composite water-stress indicator from sensor measurements.")
raw, scored, models = get_page_data(scenario)
latest = latest_by_station(scored)
a,b,c = st.columns(3)
a.metric("Mean predicted stress", f"{latest.predicted_stress.mean():.1f}/100")
b.metric("Highest station estimate", f"{latest.predicted_stress.max():.1f}/100")
c.metric("Stations assessed", latest.station.nunique())
trend = scored.groupby("timestamp", as_index=False).agg(estimated_stress=("predicted_stress","mean"))
fig = px.line(trend, x="timestamp", y="estimated_stress", markers=True, title="Model-estimated composite stress over time")
fig.update_layout(height=420, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", yaxis_title="Composite stress (0–100)")
st.plotly_chart(fig, use_container_width=True)
st.subheader("Latest station estimates")
st.dataframe(latest[["station","area","predicted_stress","event_probability","status"]], hide_index=True, use_container_width=True)
st.warning("This is an estimate of a defined composite indicator, not a validated future forecast or regulatory water-quality score.")
with st.expander("Try a sensor reading"):
    with st.form("manual_prediction"):
        values = {}
        defaults = {"ph":7.2,"temperature_c":26.0,"turbidity_ntu":12.0,"dissolved_oxygen_mg_l":7.0,"conductivity_us_cm":450.0,"nitrate_mg_l":1.5,"phosphate_mg_l":0.2}
        cols = st.columns(2)
        for i,(name,default) in enumerate(defaults.items()):
            with cols[i%2]: values[name] = st.number_input(name.replace("_"," "), value=default, format="%.3f")
        submitted = st.form_submit_button("Estimate water stress")
    if submitted:
        import pandas as pd
        estimate = float(models[2].predict(pd.DataFrame([values]))[0])
        st.success(f"Estimated composite stress: {estimate:.1f}/100")
        st.caption("Illustrative model output. Confirm measurements with calibrated instruments and laboratory testing.")
