import streamlit as st
from src.page_helpers import setup_page, get_page_data
scenario = setup_page("Alerts & Recommendations", "Review model-flagged observations and recommended follow-up actions.")
raw, scored, models = get_page_data(scenario)
alerts = scored[scored.status.ne("Normal") | scored.ml_anomaly].copy()
a,b,c = st.columns(3)
a.metric("Observations requiring review", f"{len(alerts):,}")
b.metric("Critical", int(alerts.status.eq("Critical").sum()))
c.metric("Warning", int(alerts.status.eq("Warning").sum()))
if alerts.empty:
    st.success("No observations were flagged in this simulated scenario. Continue routine monitoring.")
else:
    st.dataframe(alerts.sort_values("event_probability", ascending=False)[["timestamp","station","area","event_probability","ml_anomaly","predicted_stress","status"]], hide_index=True, use_container_width=True)
    st.download_button("Download review alerts", alerts.to_csv(index=False).encode("utf-8"), "aquasense_review_alerts.csv", "text/csv")
st.subheader("Suggested response")
st.markdown("- Verify sensor status and repeat the measurement.\n- Compare upstream and downstream readings.\n- Collect a confirmatory sample where appropriate.\n- Escalate to the responsible environmental team after verification.")
st.caption("Model alerts are screening signals, not confirmed environmental incidents.")
