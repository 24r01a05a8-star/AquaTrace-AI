# AQUASENSE AI
### Intelligent Water Quality Monitoring & Pollution Investigation Platform

AQUASENSE AI is a machine-learning-assisted water-quality screening and investigation prototype designed to support environmental monitoring and pollution investigation.

The platform analyzes water-quality parameters, identifies unusual observations, classifies simulated pollution-event patterns, estimates a composite water-stress indicator, and ranks candidate upstream reaches for further investigation.

**Project type:** AI/ML-powered environmental monitoring prototype  
**Interface:** Streamlit  
**Data:** Synthetic demonstration data

---

## Problem Statement

Water pollution is a growing environmental challenge that affects rivers, lakes, groundwater, aquatic ecosystems, and public health. Traditional water-quality monitoring and pollution investigation often involve collecting samples, conducting laboratory tests, and manually analyzing measurements.

However, several challenges make effective monitoring difficult:

- **Delayed Pollution Detection:** Unusual changes in water-quality parameters may not be identified immediately.
- **Limited Data Analysis:** Large volumes of water-quality observations can be difficult to analyze manually.
- **Difficult Pollution Investigation:** Identifying potentially affected upstream areas requires comparing multiple water-quality indicators across monitoring locations.
- **Lack of Predictive Insights:** Conventional monitoring approaches may provide limited support for identifying unusual patterns and estimating water-stress trends.
- **Fragmented Investigation Process:** Monitoring, anomaly screening, pollution-pattern analysis, and investigation reporting may require separate tools and workflows.

These challenges highlight the need for an intelligent, data-driven platform that can support faster water-quality screening and more systematic pollution investigation.

---

## Proposed Solution

**AQUASENSE AI** proposes an integrated, machine-learning-assisted water-quality monitoring and pollution investigation platform.

The system uses machine-learning techniques and data analysis to examine water-quality observations, identify unusual patterns, estimate pollution-event categories, and prioritize candidate upstream areas for further investigation.

The proposed platform provides the following capabilities:

1. **Intelligent Water Quality Monitoring:** Organizes and analyzes water-quality parameters through an interactive Streamlit dashboard.

2. **AI-Based Anomaly Detection:** Uses the Isolation Forest algorithm to identify unusual water-quality observations that may require attention.

3. **Pollution Pattern Classification:** Applies a Random Forest classifier to estimate probabilities for simulated pollution-event categories.

4. **Water-Stress Estimation:** Uses Random Forest Regression to calculate an illustrative composite water-stress indicator.

5. **Candidate Pollution Source Investigation:** Compares upstream-relative changes in water-quality indicators and ranks candidate reaches for further field investigation.

6. **Explainable AI and Data Quality:** Provides supporting model information and data-quality screening to improve interpretation of results.

7. **Investigation Support:** Presents alerts, recommendations, and action-oriented information to help organize follow-up investigations.

### Expected Impact

AQUASENSE AI aims to support environmental engineers and water-quality monitoring teams by bringing monitoring, anomaly detection, pollution-pattern screening, and candidate-source investigation into one platform.

It can help prioritize locations for further investigation, reduce manual analysis effort, and support more informed environmental monitoring decisions.

**Note:** The current implementation is a prototype using synthetic demonstration data. Its predictions and candidate-source rankings require validation using real sensor readings, accredited laboratory measurements, and field investigations before operational use.

## Key Features

- **Water Quality Monitoring:** View and analyze water-quality parameters and monitoring observations.
- **Anomaly Detection:** Uses Isolation Forest to identify unusual water-quality observations.
- **Pollution Pattern Classification:** Uses a Random Forest classifier to estimate the probability of simulated pollution-event categories.
- **Water Stress Estimation:** Uses Random Forest Regression to estimate an illustrative composite water-stress indicator.
- **Source Investigation:** Ranks candidate upstream reaches using changes in relevant water-quality indicators.
- **Explainable AI:** Provides model-related information to help interpret predictions.
- **Data Quality Analysis:** Supports screening of input-data quality.
- **Action and Alert Support:** Provides investigation-oriented recommendations based on prototype outputs.

---

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| User Interface | Streamlit |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Anomaly Detection | Isolation Forest |
| Classification | Random Forest |
| Regression | Random Forest Regressor |
| Visualization | Plotly |
| Testing | Pytest |

---

## Project Structure

```text
AQUASENSE_AI/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── synthetic_water_data.csv
│
├── models/
│   ├── anomaly_model.pkl
│   ├── classification_model.pkl
│   └── prediction_model.pkl
│
├── pages/
│   ├── 1_Monitoring.py
│   ├── 2_Anomaly_Detection.py
│   ├── 3_Prediction.py
│   ├── 4_Source_Investigation.py
│   ├── 5_Alerts.py
│   ├── 6_Reports.py
│   ├── 7_Data_Quality.py
│   ├── 8_Explainable_AI.py
│   └── 9_Action_Center.py
│
├── src/
│   ├── anomaly_detection.py
│   ├── data_generator.py
│   ├── data_quality.py
│   ├── explainability.py
│   ├── mapping.py
│   ├── pollution_classifier.py
│   ├── preprocessing.py
│   ├── source_investigation.py
│   ├── train_models.py
│   └── water_prediction.py
│
└── tests/
    ├── test_models.py
    └── test_quality_and_recommendations.py
```

---

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/24r01a05a8-star/AquaTrace-AI.git
cd AquaTrace-AI
```

### 2. Create a virtual environment

```powershell
python -m venv venv
```

### 3. Activate the virtual environment

```powershell
venv\Scripts\activate
```

### 4. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 5. Run the application

```powershell
streamlit run app.py
```

The application will open in your browser.

---

## Model Training

To train and save the machine-learning models, run:

```powershell
python -m src.train_models
```

The models are saved under the `models/` directory.

The multipage application also supports shared model initialization within a Streamlit session.

---

## Testing

Run the automated test suite:

```powershell
python -m pytest -q
```

---

## AI and Machine Learning Components

### 1. Random Forest Classifier
Estimates the probability of simulated pollution-event labels based on water-quality features.

### 2. Isolation Forest
Identifies unusual observations relative to simulated normal observations.

### 3. Random Forest Regressor
Estimates an illustrative composite water-stress indicator on a 0–100 scale.

### 4. Candidate Source Investigation
Ranks candidate upstream reaches using upstream-relative changes in relevant water-quality indicators. This is an evidence-screening heuristic, not causal attribution.

### Model Evaluation

The training dataset combines four generated scenarios using distinct random seeds. Evaluation metrics are calculated using a held-out split of synthetic observations.

Since the data is generated from programmed scenarios, these metrics do not establish real-world accuracy or generalisation.

---

## Prototype Limitations and Responsible Use

- No live sensor or IoT integration is currently implemented.
- Water-quality readings and station coordinates are simulated.
- No laboratory-validated water-quality or pollution labels are included.
- The composite water-stress indicator is illustrative and is not an official regulatory water-quality index or drinking-water safety assessment.
- Candidate source rankings are investigation leads, not proof of a pollution source or polluter.
- Future forecasting has not been validated for real-world use.

### Future Scope

- Integration with real-time IoT water-quality sensors.
- Integration of laboratory-validated water-quality datasets.
- GIS-based river monitoring and upstream investigation.
- Improved model validation using independently collected field data.
- Integration with environmental monitoring and reporting workflows.

---

## Disclaimer

AQUASENSE AI is an experimental research and demonstration prototype. Its outputs are intended to support preliminary screening and investigation planning, not replace laboratory testing, regulatory assessment, or professional environmental decisions.

**All demonstration data and associated model evaluation results should be interpreted as synthetic prototype outputs.**

---

## Author and Project

**AQUASENSE AI — AI-powered Water Quality Screening and Pollution Investigation**

GitHub Repository:  
https://github.com/24r01a05a8-star/AquaTrace-AI
