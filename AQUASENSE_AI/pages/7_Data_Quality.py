import streamlit as st
import plotly.express as px
from src.page_helpers import setup_page, get_page_data
from src.data_quality import assess_data_quality

scenario = setup_page("Data Quality & Sensor Health", "Check missing readings, plausible ranges and duplicate sensor records before interpreting model outputs.")
raw, scored, models = get_page_data(scenario)
quality = assess_data_quality(raw)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Prototype quality indicator", f"{quality['score']:.1f}/100")
c2.metric("Missing readings", f"{quality['missing_pct']:.2f}%")
c3.metric("Out-of-range readings", f"{int(quality['parameter_summary']['Out-of-range readings'].sum()) if not quality['parameter_summary'].empty else 0}")
c4.metric("Duplicate station-time rows", quality["duplicate_rows"])

st.info("The quality indicator is a simple prototype calculation based on completeness, broad plausibility ranges and duplicate records. It is not a certified sensor-quality standard.")
if not quality["parameter_summary"].empty:
    left, right = st.columns([1.15, 1])
    with left:
        fig = px.bar(quality["parameter_summary"], x="Parameter", y="Missing (%)", title="Missing readings by parameter")
        fig.update_layout(height=360, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.subheader("Screening checks")
        st.dataframe(quality["parameter_summary"], hide_index=True, use_container_width=True)

st.subheader("Data quality workflow")
st.markdown("1. Check sensor calibration and maintenance history.\n2. Review missing or out-of-range readings.\n3. Check duplicate timestamps and station identifiers.\n4. Repeat questionable measurements.\n5. Only then interpret anomaly and source-screening results.")
st.download_button("Download data-quality summary", quality["parameter_summary"].to_csv(index=False).encode("utf-8"), "aquasense_data_quality.csv", "text/csv")
