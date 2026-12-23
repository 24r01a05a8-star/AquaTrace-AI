import pandas as pd

def create_alerts(data, probability_threshold=.58):
    out=data.copy(); out["status"]="Normal"
    out.loc[out.event_probability>=.30,"status"]="Warning"
    out.loc[out.event_probability>=probability_threshold,"status"]="Critical"
    return out[out.status!="Normal"].sort_values("event_probability",ascending=False)
