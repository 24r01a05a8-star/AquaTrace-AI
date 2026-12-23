from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

def add_stress_target(df):
    out=df.dropna(subset=["turbidity_ntu","conductivity_us_cm","nitrate_mg_l","phosphate_mg_l","dissolved_oxygen_mg_l"]).copy()
    out["stress_index"]=((out.turbidity_ntu/60)*25+(out.conductivity_us_cm/1200)*20+(out.nitrate_mg_l/10)*20+(out.phosphate_mg_l/2)*15+((8-out.dissolved_oxygen_mg_l).clip(lower=0)/8)*20).clip(0,100)
    return out

def train_prediction_model(data, features):
    model=Pipeline([("imputer",SimpleImputer(strategy="median")),("model",RandomForestRegressor(n_estimators=120,max_depth=9,random_state=42))])
    model.fit(data[features],data.stress_index); return model
