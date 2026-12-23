import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.ensemble import IsolationForest, RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, mean_absolute_error, mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
import folium
from streamlit_folium import st_folium
from datetime import datetime, timedelta

# ---------------------------- PAGE CONFIG ----------------------------
st.set_page_config(
    page_title="AQUASENSE AI | Water Intelligence",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------- DESIGN ----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root{--ink:#292820;--muted:#817F73;--canvas:#F1EBDD;--surface:#FBF8F1;--line:#D8D0C1;--teal:#74804D;--teal-dark:#59643A;}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}.stApp{background:var(--canvas);color:var(--ink)}
[data-testid="stHeader"]{background:rgba(241,235,221,.94)}.block-container{padding-top:2.2rem;padding-bottom:3rem;max-width:1480px}
h1,h2,h3,h4{font-family:'Manrope',sans-serif!important;color:var(--ink)!important;letter-spacing:-.035em}h1{font-size:2.35rem!important;font-weight:800!important;line-height:1.18!important}
p,li,label,[data-testid="stMarkdownContainer"]{color:var(--ink)}[data-testid="stCaptionContainer"],.muted{color:var(--muted)!important}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#292820,#171813);border-right:1px solid #49483D}[data-testid="stSidebar"] *{color:#F6F1E6!important}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p{color:#C8C1B3!important}[data-testid="stSidebar"] h1{font-size:1.28rem!important;line-height:1.15!important;white-space:nowrap!important;letter-spacing:-.045em!important}[data-testid="stSidebar"] [data-testid="stRadio"] label{padding:9px 12px;border-radius:10px;margin:2px 0}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover{background:#3A3A2D}
[data-testid="stMetric"]{background:var(--surface);border:1px solid var(--line);border-radius:17px;padding:19px 20px;box-shadow:0 5px 18px rgba(41,40,32,.055)}
[data-testid="stMetricLabel"]{color:#817F73!important;font-size:.83rem!important;font-weight:600!important}[data-testid="stMetricValue"]{color:#292820!important;font-family:'Manrope',sans-serif!important;font-weight:800!important}
[data-testid="stPlotlyChart"],[data-testid="stDataFrame"],[data-testid="stTable"]{background:#FBF8F1;border:1px solid var(--line);border-radius:16px;padding:8px}
.stButton>button,.stDownloadButton>button{background:linear-gradient(135deg,#74804D,#59643A);color:#FBF8F1!important;border:0;border-radius:11px;font-weight:700;padding:.62rem 1.05rem;box-shadow:0 5px 12px rgba(89,100,58,.18);transition:transform .18s}
.stButton>button:hover,.stDownloadButton>button:hover{background:linear-gradient(135deg,#59643A,#424A2E);transform:translateY(-1px)}
[data-baseweb="select"]>div,[data-baseweb="input"]>div{border-radius:10px!important;border-color:#CFC7B8!important;background:#FBF8F1!important}
[data-testid="stTabs"] button{color:#777568!important;font-weight:600}[data-testid="stTabs"] button[aria-selected="true"]{color:var(--teal-dark)!important;border-bottom-color:var(--teal)!important}
[data-testid="stAlert"]{border-radius:12px}hr{border-color:var(--line)!important}
.aqua-card{background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:20px 22px;margin:7px 0 14px;box-shadow:0 5px 18px rgba(41,40,32,.055)}
.kicker{color:var(--teal-dark)!important;text-transform:uppercase;letter-spacing:2px;font-size:.70rem;font-weight:800}
.pill{display:inline-flex;align-items:center;border:1px solid #D6DCC2;background:#E8EBD9;color:#59643A;border-radius:30px;padding:6px 11px;font-size:.75rem;font-weight:700;margin:3px 5px 3px 0}
.hero-panel{background:linear-gradient(120deg,#292820 0%,#4D4A3C 58%,#68734A 120%);border-radius:22px;padding:26px 30px;margin:8px 0 20px;box-shadow:0 12px 30px rgba(41,40,32,.13)}
.hero-panel h1,.hero-panel p{color:#FBF8F1!important}.hero-panel p{color:#E5DDCC!important}.hero-panel .pill{color:#59643A!important;background:#E8EBD9!important;border-color:#D6DCC2!important}
@media(max-width:768px){.block-container{padding:1.2rem 1rem 2rem}h1{font-size:1.8rem!important}.hero-panel{padding:22px 20px}}
</style>
""", unsafe_allow_html=True)

# ---------------------------- DATA ----------------------------
STATIONS = pd.DataFrame([
    {"station":"S1 · Upstream","area":"Reference reach","lat":17.4300,"lon":78.3600,"river_order":1,"type":"Reference"},
    {"station":"S2 · Farms","area":"Agricultural reach","lat":17.4210,"lon":78.3750,"river_order":2,"type":"Agriculture"},
    {"station":"S3 · Industry","area":"Industrial reach","lat":17.4110,"lon":78.3900,"river_order":3,"type":"Industry"},
    {"station":"S4 · Residential","area":"Residential reach","lat":17.4000,"lon":78.4050,"river_order":4,"type":"Residential"},
    {"station":"S5 · Sewage","area":"Wastewater reach","lat":17.3890,"lon":78.4200,"river_order":5,"type":"Wastewater"},
    {"station":"S6 · Downstream","area":"Downstream reach","lat":17.3780,"lon":78.4350,"river_order":6,"type":"Downstream"},
])
FEATURES = ["ph","temperature_c","turbidity_ntu","dissolved_oxygen_mg_l","conductivity_us_cm","nitrate_mg_l","phosphate_mg_l"]
DISPLAY = {
    "ph":"pH", "temperature_c":"Temperature (°C)", "turbidity_ntu":"Turbidity (NTU)",
    "dissolved_oxygen_mg_l":"Dissolved oxygen (mg/L)", "conductivity_us_cm":"Conductivity (µS/cm)",
    "nitrate_mg_l":"Nitrate (mg/L)", "phosphate_mg_l":"Phosphate (mg/L)"
}
@st.cache_data(show_spinner=False)
def make_dataset(scenario="Industrial event", seed=24):
    rng = np.random.default_rng(seed)
    rows=[]
    start=datetime.now()-timedelta(days=13)
    for day in range(14):
        for hour in [0,6,12,18]:
            ts=start+timedelta(days=day,hours=hour)
            for i,s in STATIONS.iterrows():
                # Normal seasonal and station-to-station variation
                ph=7.25+rng.normal(0,.16)
                temp=25.5+2*np.sin(day/4)+rng.normal(0,.8)
                turb=8+0.9*i+rng.normal(0,2.0)
                do=7.4-.12*i+rng.normal(0,.35)
                cond=390+22*i+rng.normal(0,24)
                nitrate=1.0+.22*i+rng.normal(0,.22)
                phosphate=.12+.025*i+rng.normal(0,.035)
                event=False
                # A labelled simulated pulse entering at S3 and appearing downstream later
                if scenario=="Industrial event" and day>=10 and i>=2:
                    lag=i-2
                    if day==10+lag//2 and hour>=6:
                        event=True
                        turb += 24+3*i
                        do -= 2.0
                        cond += 260
                        ph -= .35
                elif scenario=="Agricultural runoff" and day>=10 and i>=1:
                    lag=i-1
                    if day==10+lag//2 and hour>=12:
                        event=True
                        nitrate += 5.5
                        phosphate += 1.3
                        turb += 12
                elif scenario=="Sewage overflow" and day>=10 and i>=4:
                    event=True
                    do -= 3.0
                    turb += 18
                    phosphate += .9
                    cond += 140
                rows.append({"timestamp":ts,"station":s["station"],"station_order":i+1,
                             "area":s["area"],"lat":s["lat"],"lon":s["lon"],
                             "source_type":s["type"],"ph":ph,"temperature_c":temp,
                             "turbidity_ntu":max(0,turb),"dissolved_oxygen_mg_l":max(.5,do),
                             "conductivity_us_cm":max(50,cond),"nitrate_mg_l":max(.01,nitrate),
                             "phosphate_mg_l":max(.001,phosphate),"event_label":int(event)})
    df=pd.DataFrame(rows)
    # A small, explicit amount of sensor missingness to test robust preprocessing
    for col in FEATURES:
        mask=rng.random(len(df))<.025
        df.loc[mask,col]=np.nan
    return df

def fit_models(df):
    train=df.dropna(subset=["event_label"]).copy()
    # A normal-only demo still needs a two-class training set; train on a separate
    # labelled synthetic event scenario, then score the selected normal scenario.
    if train["event_label"].nunique() < 2:
        train=make_dataset("Industrial event", seed=24).dropna(subset=["event_label"]).copy()
    X=train[FEATURES]
    y=train["event_label"]
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
    clf=Pipeline([("imputer",SimpleImputer(strategy="median")),("scale",StandardScaler()),
                  ("model",RandomForestClassifier(n_estimators=120,max_depth=8,class_weight="balanced",random_state=42))])
    clf.fit(Xtr,ytr)
    pred=clf.predict(Xte)
    metrics={"Accuracy":accuracy_score(yte,pred),"Precision":precision_score(yte,pred,zero_division=0),
             "Recall":recall_score(yte,pred,zero_division=0),"F1":f1_score(yte,pred,zero_division=0)}
    # Isolation Forest is fitted on observations labelled normal only
    normal=df[df.event_label==0][FEATURES]
    anomaly=Pipeline([("imputer",SimpleImputer(strategy="median")),("scale",StandardScaler()),
                      ("model",IsolationForest(n_estimators=140,contamination=.06,random_state=42))])
    anomaly.fit(normal)
    # Regression target: a transparent composite stress index, not a regulatory water-quality score
    clean=df.dropna(subset=FEATURES).copy()
    clean["stress_index"]=(
        (clean["turbidity_ntu"]/60)*25 +
        (clean["conductivity_us_cm"]/1200)*20 +
        (clean["nitrate_mg_l"]/10)*20 +
        (clean["phosphate_mg_l"]/2)*15 +
        ((8-clean["dissolved_oxygen_mg_l"]).clip(lower=0)/8)*20
    ).clip(0,100)
    Xr=clean[FEATURES]
    yr=clean["stress_index"]
    xrtr,xrte,yrtr,yrte=train_test_split(Xr,yr,test_size=.25,random_state=42)
    reg=Pipeline([("imputer",SimpleImputer(strategy="median")),
                  ("model",RandomForestRegressor(n_estimators=120,max_depth=9,random_state=42))])
    reg.fit(xrtr,yrtr)
    rpred=reg.predict(xrte)
    reg_metrics={"MAE":mean_absolute_error(yrte,rpred),"RMSE":np.sqrt(mean_squared_error(yrte,rpred))}
    return clf,anomaly,reg,metrics,reg_metrics

def add_model_outputs(df, clf, anomaly, reg):
    out=df.copy()
    out["event_probability"]=clf.predict_proba(out[FEATURES])[:,1]
    out["ml_anomaly"]=anomaly.predict(out[FEATURES])==-1
    out["predicted_stress"]=reg.predict(out[FEATURES])
    out["status"]=np.where(out["event_probability"]>=.58,"Critical",
                    np.where(out["ml_anomaly"] | (out["event_probability"]>=.30),"Warning","Normal"))
    return out

def source_ranking(latest, scenario):
    # Transparent evidence score for candidate areas; not source attribution.
    candidates=[]
    for _,s in STATIONS.iloc[1:5].iterrows():
        station_rows=latest[latest.station==s.station]
        if station_rows.empty: continue
        r=station_rows.iloc[0]
        # Candidate priority combines observed change from upstream reference and a scenario-relevant signature.
        ref=latest[latest.station==STATIONS.iloc[0].station].iloc[0]
        delta_t=max(0,(r.turbidity_ntu if pd.notna(r.turbidity_ntu) else 0)-(ref.turbidity_ntu if pd.notna(ref.turbidity_ntu) else 0))
        delta_c=max(0,(r.conductivity_us_cm if pd.notna(r.conductivity_us_cm) else 0)-(ref.conductivity_us_cm if pd.notna(ref.conductivity_us_cm) else 0))
        delta_n=max(0,(r.nitrate_mg_l if pd.notna(r.nitrate_mg_l) else 0)-(ref.nitrate_mg_l if pd.notna(ref.nitrate_mg_l) else 0))
        delta_do=max(0,(ref.dissolved_oxygen_mg_l if pd.notna(ref.dissolved_oxygen_mg_l) else 0)-(r.dissolved_oxygen_mg_l if pd.notna(r.dissolved_oxygen_mg_l) else 0))
        if scenario=="Agricultural runoff":
            evidence=delta_n*8+delta_t*.35
        elif scenario=="Sewage overflow":
            evidence=delta_do*5+delta_t*.35+delta_c*.012
        else:
            evidence=delta_c*.018+delta_t*.4+delta_do*3
        # A modest upstream-candidate prior; ranking is a heuristic evidence score.
        score=max(0,evidence)*(1.12 if s["river_order"]<=4 else .85)
        candidates.append({"Candidate area":s["area"],"Monitoring station":s.station,
                           "Evidence score":score,"Turbidity change vs S1":delta_t,
                           "Conductivity change vs S1":delta_c,"Nitrate change vs S1":delta_n,
                           "DO decrease vs S1":delta_do})
    result=pd.DataFrame(candidates)
    if not result.empty:
        result["Relative priority (%)"]=100*result["Evidence score"]/(result["Evidence score"].sum()+1e-9)
        result=result.sort_values("Evidence score",ascending=False)
    return result

# ---------------------------- SIDEBAR ----------------------------
with st.sidebar:
    st.markdown("<div class='kicker'>Environmental intelligence</div>",unsafe_allow_html=True)
    st.markdown("<div style='font-family:Manrope,sans-serif;font-size:1.28rem;font-weight:800;white-space:nowrap;letter-spacing:-.045em'>💧 AQUASENSE AI</div>",unsafe_allow_html=True)
    st.caption("Water quality • AI investigation")
    # Streamlit's native multipage navigation is used for the feature pages.
    # Keep the root app as the Command Center to avoid duplicate navigation menus.
    page = "Command Center"
    st.markdown("---")
    scenario=st.selectbox("SIMULATION SCENARIO",["Industrial event","Agricultural runoff","Sewage overflow","Normal conditions"])
    st.caption("All measurements in this prototype are simulated.")

# ---------------------------- MODEL PIPELINE ----------------------------
raw=make_dataset(scenario)
clf,anomaly,reg,clf_metrics,reg_metrics=fit_models(raw)
data=add_model_outputs(raw,clf,anomaly,reg)
latest=data.sort_values("timestamp").groupby("station",as_index=False).tail(1).sort_values("station_order")
ranking=source_ranking(latest,scenario)
event_count=int((data.status=="Critical").sum())
warning_count=int((data.status=="Warning").sum())
affected=int(latest.status.isin(["Critical","Warning"]).sum())
latest_time=data.timestamp.max()
avg_stress=float(latest.predicted_stress.mean())

# ---------------------------- HEADER ----------------------------
st.markdown("""<section class="hero-panel">
<div class="kicker" style="color:#C6CE9B!important">AQUASENSE AI · WATER INTELLIGENCE PLATFORM</div>
<h1 style="margin:.55rem 0 .45rem">See the signal. Trace the source. Act earlier.</h1>
<p style="margin:0 0 1rem">Machine-learning-assisted water quality monitoring and pollution source investigation.</p>
<span class="pill">● ML enabled</span><span class="pill">6 monitoring stations</span><span class="pill">14-day simulation</span><span class="pill">Human verification required</span>
</section>""",unsafe_allow_html=True)

# ---------------------------- PAGE: COMMAND CENTER ----------------------------
if page=="Command Center":
    c1,c2,c3,c4=st.columns(4)
    c1.metric("Monitoring stations","06","Across simulated river")
    c2.metric("Stations requiring review",f"{affected:02d}",f"{warning_count} warning · {event_count} critical")
    c3.metric("Latest mean stress index",f"{avg_stress:.1f}/100","Model-derived indicator")
    c4.metric("Observations analysed",f"{len(data):,}","14 days · 4 readings/day")
    st.markdown("### Watershed situation")
    left,right=st.columns([1.55,1])
    with left:
        trend=data.groupby("timestamp",as_index=False).agg(stress=("predicted_stress","mean"),probability=("event_probability","mean"))
        fig=go.Figure()
        fig.add_trace(go.Scatter(x=trend.timestamp,y=trend.stress,name="Mean predicted stress",mode="lines",line=dict(color="#89965C",width=3),fill="tozeroy"))
        fig.update_layout(height=320,margin=dict(l=10,r=10,t=25,b=10),paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font_color="#777568",yaxis_title="Stress index (0–100)",xaxis_title=None,legend=dict(orientation="h",y=1.12))
        st.plotly_chart(fig,use_container_width=True)
    with right:
        st.markdown("<div class='aqua-card'><div class='kicker'>Investigation snapshot</div><h3>Priority review areas</h3>",unsafe_allow_html=True)
        if not ranking.empty:
            for _,r in ranking.head(3).iterrows():
                st.markdown(f"**{r['Candidate area']}**  \n<span class='muted'>{r['Monitoring station']} · evidence score {r['Evidence score']:.1f}</span>",unsafe_allow_html=True)
        st.markdown("<p class='muted'>Rankings are screening leads based on simulated observations, not proof of a pollution source.</p></div>",unsafe_allow_html=True)
    st.markdown("### Latest station status")
    view=latest[["station","area","status","event_probability","predicted_stress","turbidity_ntu","dissolved_oxygen_mg_l"]].copy()
    view.columns=["Station","Area","Status","Event probability","Stress index","Turbidity (NTU)","DO (mg/L)"]
    st.dataframe(view,hide_index=True,use_container_width=True,
                 column_config={"Event probability":st.column_config.ProgressColumn(format="%.0%%",min_value=0,max_value=1),
                                "Stress index":st.column_config.NumberColumn(format="%.1f")})
    st.info("Decision-support prototype: flagged readings should trigger confirmatory sampling. This system does not certify drinking-water safety or identify a polluter.")

# ---------------------------- PAGE: MONITORING ----------------------------
elif page=="Live Monitoring":
    st.subheader("Multi-location water quality")
    param=st.selectbox("Water-quality parameter",FEATURES,format_func=lambda x:DISPLAY[x])
    fig=px.line(data,x="timestamp",y=param,color="station",markers=True,
                color_discrete_sequence=px.colors.qualitative.Bold,
                title=f"{DISPLAY[param]} across six monitoring stations")
    fig.update_layout(height=430,paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font_color="#777568",legend_title_text="Station")
    st.plotly_chart(fig,use_container_width=True)
    st.markdown("### Latest readings")
    st.dataframe(latest[["station","timestamp"]+FEATURES+["status"]],hide_index=True,use_container_width=True)
    st.caption("Sensor gaps are intentionally introduced into the simulated dataset to test missing-data handling. Model pipelines impute missing values.")

# ---------------------------- PAGE: AI DETECTION ----------------------------
elif page=="AI Detection":
    st.subheader("Machine-learning anomaly detection")
    st.markdown("Isolation Forest is trained on simulated normal observations. A separate Random Forest classifier estimates the probability of a labelled simulated event.")
    a,b=st.columns(2)
    a.metric("Isolation Forest anomalies",int(data.ml_anomaly.sum()))
    b.metric("Classifier high-probability events",int((data.event_probability>=.58).sum()))
    st.markdown("### Highest-risk observations")
    flagged=data[(data.ml_anomaly)|(data.event_probability>=.30)].sort_values("event_probability",ascending=False)
    st.dataframe(flagged[["timestamp","station","event_probability","ml_anomaly","status"]+FEATURES].head(25),
                 hide_index=True,use_container_width=True)
    st.markdown("### Event probability by station")
    p=data.groupby("station",as_index=False).event_probability.mean()
    fig=px.bar(p,x="station",y="event_probability",color="event_probability",color_continuous_scale=["#89965C","#B89B65","#9A604A"],range_color=(0,1))
    fig.update_layout(height=300,paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font_color="#777568",yaxis_title="Mean event probability")
    st.plotly_chart(fig,use_container_width=True)

# ---------------------------- PAGE: FORECAST ----------------------------
elif page=="Forecast & Trends":
    st.subheader("Water-quality deterioration assessment")
    st.caption("The regression model estimates a composite stress indicator from sensor variables. It is not a regulatory water-quality index.")
    chosen=st.selectbox("Select station",STATIONS.station.tolist())
    hist=data[data.station==chosen].sort_values("timestamp").copy()
    fig=go.Figure()
    fig.add_trace(go.Scatter(x=hist.timestamp,y=hist.predicted_stress,mode="lines+markers",name="Estimated stress",line=dict(color="#89965C",width=2)))
    # Simple transparent short-horizon extrapolation from recent fitted stress trend
    recent=hist.tail(8)
    slope=np.polyfit(np.arange(len(recent)),recent.predicted_stress,1)[0] if len(recent)>=2 else 0
    future_x=[hist.timestamp.max()+timedelta(hours=6*(i+1)) for i in range(8)]
    future_y=np.clip([hist.predicted_stress.iloc[-1]+slope*(i+1) for i in range(8)],0,100)
    fig.add_trace(go.Scatter(x=future_x,y=future_y,mode="lines+markers",name="Trend extrapolation (illustrative)",line=dict(color="#fbbf24",dash="dash",width=2)))
    fig.update_layout(height=390,paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font_color="#777568",yaxis_title="Composite stress index")
    st.plotly_chart(fig,use_container_width=True)
    st.warning("The dashed short-horizon trend is an illustrative extrapolation, not a validated time-series forecast. Validate with additional real historical data before operational use.")
    st.markdown("### Model-derived station estimates")
    st.dataframe(latest[["station","predicted_stress","event_probability","status"]],hide_index=True,use_container_width=True)

# ---------------------------- PAGE: SOURCE INVESTIGATION ----------------------------
elif page=="Source Investigation":
    st.subheader("Probable source-area investigation")
    st.markdown("Rankings combine changes from the upstream reference station with scenario-relevant indicators. They are transparent screening scores, not causal proof.")
    if st.button("▶ Run source investigation",use_container_width=False):
        st.session_state["investigation_ran"]=True
    if st.session_state.get("investigation_ran",False):
        if ranking.empty or ranking["Evidence score"].max()<=0:
            st.info("No strong source-area signal is present in this scenario. Continue routine monitoring and collect confirmatory samples.")
        else:
            top=ranking.iloc[0]
            st.success(f"Highest-priority investigation lead: {top['Candidate area']} — {top['Monitoring station']}")
            st.dataframe(ranking,hide_index=True,use_container_width=True)
            st.markdown("### Why this area was ranked")
            st.write(f"The screening score for the leading candidate is {top['Evidence score']:.2f}. It is based on observed changes relative to upstream reference readings and indicators relevant to the selected simulation scenario.")
            st.markdown("**Recommended next steps**")
            st.write("1. Collect confirmatory samples upstream and downstream of the candidate reach. 2. Repeat measurements to rule out sensor error. 3. Check river flow direction and travel-time assumptions. 4. Have an environmental specialist review the evidence.")
    else:
        st.info("Select **Run source investigation** to calculate candidate-area rankings from the current simulated observations.")

# ---------------------------- PAGE: MAP ----------------------------
elif page=="Geospatial Map":
    st.subheader("River network & monitoring stations")
    m=folium.Map(location=[17.405,78.398],zoom_start=12,tiles="CartoDB dark_matter")
    coords=list(zip(STATIONS.lat,STATIONS.lon))
    folium.PolyLine(coords,color="#89965C",weight=5,opacity=.85,tooltip="Simulated river flow: upstream → downstream").add_to(m)
    for _,r in latest.iterrows():
        color={"Normal":"green","Warning":"orange","Critical":"red"}.get(r.status,"blue")
        popup=f"<b>{r.station}</b><br>Area: {r.area}<br>Status: {r.status}<br>Event probability: {r.event_probability:.1%}<br>Predicted stress: {r.predicted_stress:.1f}"
        folium.CircleMarker([r.lat,r.lon],radius=10,color=color,fill=True,fill_color=color,fill_opacity=.9,
                            popup=folium.Popup(popup,max_width=260),tooltip=f"{r.station}: {r.status}").add_to(m)
    st_folium(m,use_container_width=True,height=560,returned_objects=[])
    st.caption("Illustrative coordinates represent a fictional watershed layout. They are not actual monitoring locations.")

# ---------------------------- PAGE: ALERTS ----------------------------
elif page=="Alerts & Recommendations":
    st.subheader("Investigation alerts")
    alerts=latest[latest.status!="Normal"].copy().sort_values("event_probability",ascending=False)
    if alerts.empty:
        st.success("No stations currently meet the alert threshold in this simulation.")
    else:
        for _,r in alerts.iterrows():
            icon="🔴" if r.status=="Critical" else "🟠"
            st.markdown(f"""<div class='aqua-card'><div class='kicker'>{icon} {r.status} · {r.station}</div>
            <h3>{r.area}</h3><p>Event probability: <b>{r.event_probability:.1%}</b> &nbsp; | &nbsp; Estimated stress: <b>{r.predicted_stress:.1f}/100</b></p>
            <p class='muted'>Recommended action: inspect sensor health and collect confirmatory samples at this station and adjacent upstream/downstream locations.</p></div>""",unsafe_allow_html=True)
    st.download_button("⬇ Download current station alerts (CSV)",alerts.to_csv(index=False).encode("utf-8"),"aquasense_alerts.csv","text/csv")

# ---------------------------- PAGE: EVALUATION ----------------------------
elif page=="Model Evaluation":
    st.subheader("Held-out model evaluation")
    st.caption("Metrics are computed from a held-out split of the generated synthetic dataset. They are not evidence of real-world field performance.")
    cols=st.columns(4)
    for c,(k,v) in zip(cols,clf_metrics.items()):
        c.metric(k,f"{v:.3f}")
    st.markdown("### Regression evaluation")
    c1,c2=st.columns(2)
    c1.metric("MAE",f"{reg_metrics['MAE']:.3f}")
    c2.metric("RMSE",f"{reg_metrics['RMSE']:.3f}")
    st.markdown("### Evaluation notes")
    st.write("- Classification metrics are calculated on held-out labelled synthetic observations.")
    st.write("- Isolation Forest is fitted only on observations labelled normal.")
    st.write("- Regression predicts a defined composite stress indicator, not a laboratory-certified water-quality score.")
    st.write("- Performance on synthetic data does not establish accuracy in a real river.")
    st.write("- Next validation step: evaluate against independently collected, quality-controlled field measurements.")

# ---------------------------- FOOTER ----------------------------
st.markdown("---")
st.markdown("<p class='muted'>AQUASENSE AI · INVENTRA 2026 PS-01 prototype · Simulated data · Decision support only</p>",unsafe_allow_html=True)
