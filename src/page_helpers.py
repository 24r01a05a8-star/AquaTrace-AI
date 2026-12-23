"""Shared helpers used by all Streamlit multipage views."""
from pathlib import Path
import sys
import streamlit as st
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from src.model_service import train_models, get_scenario_data, predict_observations, SCENARIOS
from src.ui import apply_page_style, page_header

@st.cache_resource(show_spinner="Training the prototype's machine-learning models...")
def load_models():
    models = train_models()
    from src.model_service import save_models
    save_models(models)
    return models

@st.cache_data(show_spinner=False)
def load_scenario(scenario):
    return get_scenario_data(scenario)

def get_page_data(scenario):
    models = load_models()
    raw = load_scenario(scenario)
    scored = predict_observations(raw, models)
    return raw, scored, models

def setup_page(title, subtitle):
    st.set_page_config(page_title=f"{title} | AQUASENSE AI", page_icon="💧", layout="wide")
    apply_page_style()
    page_header(title, subtitle)
    return st.sidebar.selectbox("Simulation scenario", SCENARIOS, key=f"scenario_{title}")


def latest_by_station(df):
    return df.sort_values("timestamp").groupby("station", as_index=False).tail(1).sort_values("station_order")


def feature_labels():
    return {"ph":"pH", "temperature_c":"Temperature (°C)", "turbidity_ntu":"Turbidity (NTU)",
            "dissolved_oxygen_mg_l":"Dissolved oxygen (mg/L)",
            "conductivity_us_cm":"Conductivity (µS/cm)", "nitrate_mg_l":"Nitrate (mg/L)",
            "phosphate_mg_l":"Phosphate (mg/L)"}
