# AQUASENSE AI — Earth-tone prototype

A Streamlit prototype for machine-learning-assisted water-quality screening and investigation using **synthetic demonstration data**.

## Run locally (Windows)

```powershell
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
streamlit run app.py
```

## Train and save the models

The multipage views train the shared models once per Streamlit session and save them under `models/`:

```powershell
python -m src.train_models
```

## Test

```powershell
python -m pytest -q
```

## AI components

- Random Forest classifier: estimates the probability of a simulated pollution-event label.
- Isolation Forest: screens unusual observations relative to simulated normal observations.
- Random Forest regressor: estimates a transparent composite water-stress indicator (0–100).
- Source investigation: ranks candidate reaches using upstream-relative changes in relevant indicators. It is an evidence-screening heuristic, not causal attribution.

The model training data combines four generated scenarios with distinct random seeds. Evaluation metrics are calculated on a held-out split of synthetic observations. Because the data is synthetic and generated from programmed scenarios, these metrics do **not** establish real-world accuracy or generalisation.

## Prototype limitations

- No live sensor/IoT integration; all readings and station coordinates are simulated.
- No laboratory-validated water-quality or pollution labels.
- The composite stress indicator is illustrative and is not a regulatory water-quality index or drinking-water safety assessment.
- Source rankings are investigation leads, not proof of a pollution source or polluter.
- Forecasting into the future is not validated by this prototype.

For real deployment, validate with calibrated field sensors, accredited laboratory measurements, domain-expert review, and independently collected data.

## Additional decision-support modules

- **Data Quality & Sensor Health**: checks missing readings, broad plausibility ranges and duplicate station/timestamp records. Its score is a transparent prototype indicator, not a certified standard.
- **Explainable AI**: displays global Random Forest feature importance for the event classifier and composite-stress regressor. Importance is not causal explanation or proof for an individual observation.
- **Environmental Action Center**: converts screening outputs into a human-verification checklist and exportable action plan. It does not issue regulatory instructions or confirm contamination.

The additional modules use the same generated scenario data and shared trained models as the existing pages. All results remain synthetic demonstration outputs.
