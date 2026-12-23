from sklearn.ensemble import IsolationForest
from .preprocessing import build_preprocessor

def train_anomaly_model(normal_data, features):
    model=build_preprocessor(IsolationForest(n_estimators=140,contamination=.06,random_state=42))
    model.fit(normal_data[features]); return model

def detect_anomalies(model, data, features):
    return model.predict(data[features]) == -1
