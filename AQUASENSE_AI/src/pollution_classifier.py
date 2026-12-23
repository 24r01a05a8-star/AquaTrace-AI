from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

def train_classifier(data, features):
    model=Pipeline([("imputer",SimpleImputer(strategy="median")),("scale",StandardScaler()),("model",RandomForestClassifier(n_estimators=120,max_depth=8,class_weight="balanced",random_state=42))])
    model.fit(data[features],data.event_label); return model
