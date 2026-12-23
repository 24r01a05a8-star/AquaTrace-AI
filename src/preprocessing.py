from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

def build_preprocessor(model):
    return Pipeline([("imputer",SimpleImputer(strategy="median")),("scale",StandardScaler()),("model",model)])
