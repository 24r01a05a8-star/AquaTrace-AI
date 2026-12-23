import folium
from .data_generator import STATIONS

def create_station_map(data=None):
    m=folium.Map(location=[17.405,78.397],zoom_start=13,tiles="CartoDB dark_matter")
    for _,s in STATIONS.iterrows(): folium.CircleMarker([s.lat,s.lon],radius=7,tooltip=s.station,popup=s.area,color="#89965C",fill=True,fill_opacity=.9).add_to(m)
    return m
