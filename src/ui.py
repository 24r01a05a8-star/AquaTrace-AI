import streamlit as st

def apply_page_style():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
    :root{--ink:#292820;--line:#D8D0C1}
    html,body,[class*="css"]{font-family:'DM Sans',sans-serif}.stApp{background:#F1EBDD;color:var(--ink)}
    [data-testid="stHeader"]{background:rgba(241,235,221,.94)}.block-container{max-width:1380px;padding-top:2.2rem;padding-bottom:3rem}
    h1,h2,h3{font-family:'Manrope',sans-serif!important;color:#292820!important;letter-spacing:-.03em}h1{font-size:2.25rem!important;font-weight:800!important}
    [data-testid="stSidebar"]{background:linear-gradient(180deg,#292820,#171813)}[data-testid="stSidebar"] *{color:#F6F1E6!important}
    [data-testid="stMetric"]{background:#FBF8F1;border:1px solid var(--line);border-radius:16px;padding:18px;box-shadow:0 5px 18px rgba(41,40,32,.055)}
    [data-testid="stMetricLabel"]{color:#817F73!important}[data-testid="stMetricValue"]{color:#292820!important;font-family:'Manrope',sans-serif!important;font-weight:800!important}
    [data-testid="stDataFrame"],[data-testid="stPlotlyChart"]{background:#FBF8F1;border:1px solid var(--line);border-radius:15px;padding:7px}
    .stButton>button,.stDownloadButton>button{background:linear-gradient(135deg,#74804D,#59643A);color:#FBF8F1!important;border:0;border-radius:10px;font-weight:700}
    [data-testid="stAlert"]{border-radius:12px}.aqua-hero{background:linear-gradient(120deg,#292820,#4D4A3C 62%,#68734A);border-radius:20px;padding:23px 27px;margin:5px 0 20px}
    .aqua-hero h1,.aqua-hero p{color:#FBF8F1!important}.aqua-hero p{color:#E5DDCC!important;margin-bottom:0}
    </style>""",unsafe_allow_html=True)

def page_header(title,subtitle):
    st.markdown(f'<div class="aqua-hero"><div style="color:#C6CE9B;font-size:.72rem;font-weight:800;letter-spacing:1.8px">AQUASENSE AI · WATER INTELLIGENCE</div><h1>{title}</h1><p>{subtitle}</p></div>',unsafe_allow_html=True)
