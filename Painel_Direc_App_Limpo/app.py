import streamlit as st
import os

# --- Page Config & Custom CSS ---
st.set_page_config(page_title="Painel Estratégico Direc", page_icon="🏦", layout="wide")

# Custom CSS to mimic Banco do Brasil's visual identity and add modern UI/UX
st.markdown("""
<style>
    /* Main Sidebar Color */
    [data-testid="stSidebar"] {
        background-color: #4154F1;
    }
    /* Sidebar Text Color */
    [data-testid="stSidebar"] * {
        color: white !important;
    }
    
    /* Remove padding to look more like a native app */
    .block-container {
        padding-top: 2rem !important;
        padding-bottom: 2rem !important;
        max-width: 1400px;
    }
    
    /* Style the header of the sidebar */
    .sidebar-header {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 5px 15px;
        margin-bottom: 20px;
        background: rgba(255,255,255,0.1);
        border-radius: 8px;
    }
    .sidebar-header h3 {
        margin: 0;
        font-size: 1.2rem;
        font-weight: 700;
        letter-spacing: 0.5px;
    }
    
    /* Style Streamlit Containers to look like modern Cards */
    [data-testid="stVerticalBlockBorderWrapper"] {
        border: none !important;
        border-radius: 12px !important;
        background-color: white !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05) !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease !important;
    }
    
    /* Card Hover Effect */
    [data-testid="stVerticalBlockBorderWrapper"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 16px rgba(0, 0, 0, 0.08) !important;
    }
    
    /* Style Metrics Label */
    [data-testid="stMetricLabel"] {
        font-weight: 600 !important;
        color: #899BBD !important;
        font-size: 0.95rem !important;
    }
    
    /* Style Metrics Value */
    [data-testid="stMetricValue"] {
        font-weight: 700 !important;
        color: #012970 !important;
        font-size: 1.8rem !important;
    }

    /* Primary buttons */
    .stButton>button {
        border-radius: 8px !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
    }
    
    /* Titles and subheaders */
    h1 {
        color: #012970 !important;
        font-weight: 700 !important;
    }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("""
    <div class="sidebar-header">
        <h3 style="color: #FFD700 !important;">🏦 Banco do Brasil</h3>
    </div>
    <div style="margin-left: 15px; margin-top: -15px; margin-bottom: 25px;">
        <p style="font-size:0.85em; color: rgba(255,255,255,0.7); font-weight: 500;">Painel Estratégico Direc</p>
    </div>
    """, unsafe_allow_html=True)


# --- Navigation Setup ---
import views.dashboard as v_dashboard
import views.iniciativas as v_iniciativas
import views.indicadores_atb as v_indicadores_atb
import views.exportar as v_exportar

def placeholder():
    st.title("Em Construção")
    st.info("Página em desenvolvimento baseada nos protótipos.")

pages = {
    "Menu Principal": [
        st.Page(v_dashboard.render, title="Dashboard", icon="📊", url_path="dashboard", default=True),
        st.Page(placeholder, title="Plano Diretor", icon="🎯", url_path="plano_diretor"),
        st.Page(v_indicadores_atb.render, title="Indicadores ATB", icon="📈", url_path="indicadores_atb"),
        st.Page(placeholder, title="KRs", icon="🚩", url_path="krs"),
        st.Page(placeholder, title="Mercado", icon="🏢", url_path="mercado"),
        st.Page(placeholder, title="Nicho", icon="🎯", url_path="nicho"),
        st.Page(placeholder, title="SubNicho", icon="🧩", url_path="subnicho"),
        st.Page(v_iniciativas.render, title="Iniciativas", icon="🚀", url_path="iniciativas"),
        st.Page(placeholder, title="Executivo", icon="👤", url_path="executivo"),
        st.Page(placeholder, title="Diretoria", icon="🏛️", url_path="diretoria"),
        st.Page(placeholder, title="Projetos", icon="🏗️", url_path="projetos"),
        st.Page(placeholder, title="Gantt", icon="📅", url_path="gantt"),
        st.Page(v_exportar.render, title="Exportar", icon="📥", url_path="exportar")
    ]
}

pg = st.navigation(pages)
pg.run()
