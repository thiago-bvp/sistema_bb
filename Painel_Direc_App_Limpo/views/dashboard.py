import streamlit as st
import plotly.express as px
from utils.data_mock import dashboard_metrics, status_counts, top_10_initiatives

def render():
    st.title("Painel Estratégico Direc")
    st.markdown("<p style='color: gray;'>Diretoria de Clientes — Visão consolidada</p>", unsafe_allow_html=True)
    
    st.write("---")

    # Top Metrics Row
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        with st.container(border=True):
            st.metric("Indicadores PD", dashboard_metrics["indicadores_pd"])
    with col2:
        with st.container(border=True):
            st.metric("Indicadores ATB", dashboard_metrics["indicadores_atb"])
    with col3:
        with st.container(border=True):
            st.metric("KRs", dashboard_metrics["krs"])
    with col4:
        with st.container(border=True):
            st.metric("Iniciativas", dashboard_metrics["iniciativas"])
    with col5:
        with st.container(border=True):
            st.metric("Progresso Médio", f"{dashboard_metrics['progresso_medio']}%")

    st.write("---")

    # Secondary Metrics Row
    col1, col2, col3, col4, col5, col6 = st.columns(6)
    with col1:
        with st.container(border=True):
            st.metric("Mercados", dashboard_metrics["mercados"])
    with col2:
        with st.container(border=True):
            st.metric("Nichos", dashboard_metrics["nichos"])
    with col3:
        with st.container(border=True):
            st.metric("SubNichos", dashboard_metrics["subnichos"])
    with col4:
        with st.container(border=True):
            st.metric("Executivos", dashboard_metrics["executivos"])
    with col5:
        with st.container(border=True):
            st.metric("Gerentes", dashboard_metrics["gerentes"])
    with col6:
        with st.container(border=True):
            st.metric("Diretorias", dashboard_metrics["diretorias"])


    st.write("---")

    # Charts Row
    col_chart1, col_chart2 = st.columns(2)

    with col_chart1:
        with st.container(border=True):
            st.subheader("Iniciativas por Status")
            fig_donut = px.pie(
                status_counts, 
                values='Count', 
                names='Status', 
                hole=0.6,
                color='Status',
                color_discrete_map={row['Status']: row['Color'] for index, row in status_counts.iterrows()}
            )
            fig_donut.update_layout(
                showlegend=True, 
                legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5),
                margin=dict(t=20, b=20, l=10, r=10),
                height=350,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(family="sans-serif", color="#012970")
            )
            fig_donut.update_traces(hoverinfo='label+percent', textfont_size=14,
                                    marker=dict(line=dict(color='#FFFFFF', width=2)))
            st.plotly_chart(fig_donut, use_container_width=True)

    with col_chart2:
        with st.container(border=True):
            st.subheader("Top 10 Iniciativas (por % conclusão)")
            fig_bar = px.bar(
                top_10_initiatives, 
                x='Progresso', 
                y='Nome', 
                orientation='h',
                color_discrete_sequence=['#4154F1']
            )
            fig_bar.update_layout(
                xaxis_title="", 
                yaxis_title="", 
                margin=dict(l=10, r=20, t=20, b=20),
                height=350,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(family="sans-serif", color="#012970")
            )
            fig_bar.update_xaxes(range=[0, 100], showgrid=False, zeroline=False)
            fig_bar.update_yaxes(showgrid=False, zeroline=False)
            st.plotly_chart(fig_bar, use_container_width=True)
