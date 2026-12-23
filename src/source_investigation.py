import pandas as pd

def rank_candidate_areas(latest, stations, scenario="Industrial event"):
    if latest.empty: return pd.DataFrame()
    reference=latest[latest.station==stations.iloc[0].station]
    if reference.empty: return pd.DataFrame()
    ref=reference.iloc[0]; rows=[]
    for _,s in stations.iloc[1:5].iterrows():
      match=latest[latest.station==s.station]
      if match.empty: continue
      r=match.iloc[0]
      def delta(a,b): return max(0,(a if pd.notna(a) else 0)-(b if pd.notna(b) else 0))
      turb=delta(r.turbidity_ntu,ref.turbidity_ntu); cond=delta(r.conductivity_us_cm,ref.conductivity_us_cm); nitrate=delta(r.nitrate_mg_l,ref.nitrate_mg_l); do=delta(ref.dissolved_oxygen_mg_l,r.dissolved_oxygen_mg_l)
      score=(nitrate*8+turb*.35) if scenario=="Agricultural runoff" else ((do*5+turb*.35+cond*.012) if scenario=="Sewage overflow" else cond*.018+turb*.4+do*3)
      rows.append({"Candidate area":s.area,"Monitoring station":s.station,"Evidence score":score,"Turbidity change vs S1":turb,"Conductivity change vs S1":cond,"Nitrate change vs S1":nitrate,"DO decrease vs S1":do})
    result=pd.DataFrame(rows)
    if not result.empty:
      total=result["Evidence score"].sum(); result["Relative priority (%)"]=100*result["Evidence score"]/(total+1e-9); result=result.sort_values("Evidence score",ascending=False)
    return result
