import streamlit as st
from src.page_helpers import setup_page, get_page_data
from src.recommendations import build_action_plan

scenario = setup_page("Environmental Action Center", "Turn model-screening signals into a documented human-verification workflow.")
raw, scored, models = get_page_data(scenario)
plan = build_action_plan(scored, scenario)
flagged = scored[scored["status"].isin(["Warning", "Critical"]) | scored["ml_anomaly"]]

c1, c2, c3 = st.columns(3)
c1.metric("Observations to review", len(flagged))
c2.metric("Highest event probability", f"{scored['event_probability'].max():.1%}")
c3.metric("Scenario", scenario)

st.subheader("Recommended review plan")
for _, item in plan.iterrows():
    with st.container(border=True):
        st.markdown(f"**{item['Priority']} priority · {item['Signal to review']}**")
        st.write(item["Suggested action"])
        st.caption("Verification: " + item["Verification"])

st.subheader("Flagged observations")
if flagged.empty:
    st.success("No observations crossed the current screening thresholds in this simulation.")
else:
    st.dataframe(flagged.sort_values("event_probability", ascending=False)[["timestamp", "station", "area", "event_probability", "ml_anomaly", "predicted_stress", "status"]], hide_index=True, use_container_width=True)

st.warning("This page provides review suggestions for a simulated prototype. It does not issue regulatory instructions, confirm contamination, or identify a responsible party.")
st.download_button("Download action plan", plan.to_csv(index=False).encode("utf-8"), "aquasense_action_plan.csv", "text/csv")
