import streamlit as st
import plotly.express as px
from src.page_helpers import setup_page, get_page_data, latest_by_station
from src.model_service import rank_candidate_areas
scenario = setup_page("Pollution Source Investigation", "Prioritise candidate reaches for field verification using upstream-relative evidence.")
raw, scored, models = get_page_data(scenario)
latest = latest_by_station(scored)
ranked = rank_candidate_areas(latest, scenario)
st.info("The ranking is an evidence-screening aid based on synthetic readings. It does not prove causation or identify a polluter.")
if not ranked.empty:
    fig = px.bar(ranked, x="Candidate area", y="Evidence score", color="Relative priority (%)", title="Candidate-area investigation priority")
    fig.update_layout(height=390, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(ranked, hide_index=True, use_container_width=True)
    st.download_button("Download investigation evidence", ranked.to_csv(index=False).encode("utf-8"), "aquasense_source_investigation.csv", "text/csv")
st.subheader("Recommended verification workflow")
st.markdown("1. Check sensor calibration and data quality.\n2. Collect repeat samples upstream and downstream.\n3. Compare results with accredited laboratory measurements.\n4. Review discharge records and site conditions with environmental specialists.\n5. Update the investigation only when independent evidence supports it.")
