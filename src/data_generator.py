from datetime import datetime, timedelta
import numpy as np
import pandas as pd

STATIONS = pd.DataFrame([
 {"station":"S1 · Upstream","area":"Reference reach","lat":17.4300,"lon":78.3600,"river_order":1,"type":"Reference"},
 {"station":"S2 · Farms","area":"Agricultural reach","lat":17.4210,"lon":78.3750,"river_order":2,"type":"Agriculture"},
 {"station":"S3 · Industry","area":"Industrial reach","lat":17.4110,"lon":78.3900,"river_order":3,"type":"Industry"},
 {"station":"S4 · Residential","area":"Residential reach","lat":17.4000,"lon":78.4050,"river_order":4,"type":"Residential"},
 {"station":"S5 · Sewage","area":"Wastewater reach","lat":17.3890,"lon":78.4200,"river_order":5,"type":"Wastewater"},
 {"station":"S6 · Downstream","area":"Downstream reach","lat":17.3780,"lon":78.4350,"river_order":6,"type":"Downstream"},
])
FEATURES=["ph","temperature_c","turbidity_ntu","dissolved_oxygen_mg_l","conductivity_us_cm","nitrate_mg_l","phosphate_mg_l"]

def generate_data(scenario="Industrial event", seed=24):
    rng=np.random.default_rng(seed); rows=[]; start=datetime.now()-timedelta(days=13)
    for day in range(14):
      for hour in [0,6,12,18]:
       ts=start+timedelta(days=day,hours=hour)
       for i,s in STATIONS.iterrows():
        ph=7.25+rng.normal(0,.16); temp=25.5+2*np.sin(day/4)+rng.normal(0,.8)
        turb=8+.9*i+rng.normal(0,2); do=7.4-.12*i+rng.normal(0,.35); cond=390+22*i+rng.normal(0,24)
        nitrate=1+.22*i+rng.normal(0,.22); phosphate=.12+.025*i+rng.normal(0,.035); event=False
        if scenario=="Industrial event" and day>=10 and i>=2 and day==10+(i-2)//2 and hour>=6:
         event=True; turb+=24+3*i; do-=2; cond+=260; ph-=.35
        elif scenario=="Agricultural runoff" and day>=10 and i>=1 and day==10+(i-1)//2 and hour>=12:
         event=True; nitrate+=5.5; phosphate+=1.3; turb+=12
        elif scenario=="Sewage overflow" and day>=10 and i>=4:
         event=True; do-=3; turb+=18; phosphate+=.9; cond+=140
        rows.append({"timestamp":ts,"station":s.station,"station_order":i+1,"area":s.area,"lat":s.lat,"lon":s.lon,"source_type":s.type,"ph":ph,"temperature_c":temp,"turbidity_ntu":max(0,turb),"dissolved_oxygen_mg_l":max(.5,do),"conductivity_us_cm":max(50,cond),"nitrate_mg_l":max(.01,nitrate),"phosphate_mg_l":max(.001,phosphate),"event_label":int(event)})
    df=pd.DataFrame(rows)
    for c in FEATURES: df.loc[rng.random(len(df))<.025,c]=np.nan
    return df
