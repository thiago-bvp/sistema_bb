import streamlit as st
from utils.data_mock import get_mock_csv

def render():
    st.title("Exportar para Power BI")
    st.markdown("<p style='color: gray;'>Baixe os dados em CSV (separador ;) compatível com Power BI</p>", unsafe_allow_html=True)
    
    col_bt1, col_bt2 = st.columns([8, 2])
    with col_bt2:
        st.button("Exportar Excel (.xlsx)", use_container_width=True)
        st.button("📄 Exportar CSVs", use_container_width=True)

    st.write("---")
    
    # Instructions Box
    st.info("""
    **Instruções para Power BI**
    1. Clique em "Exportar Tudo" ou baixe individualmente cada tabela.
    2. No Power BI Desktop, clique em **Obter Dados → Texto/CSV**.
    3. Selecione o arquivo CSV e configure o **delimitador como ponto e vírgula (;)**.
    4. Crie relacionamentos entre as tabelas usando os campos de ID.
    
    **Relacionamentos sugeridos:**
    - Projetos ↔ Etapas (Projeto ID)
    - KRs ↔ Indicadores (Indicador IDs)
    - Estrutura Org: Executivo → Gerente → Assessor (IDs hierárquicos)
    - Resultados Mensais ↔ Indicadores/KRs (ID)
    """)

    st.write("---")

    # Download Cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        with st.container(border=True):
            st.markdown("<h4 style='color: #012970; font-weight: 700; margin-bottom: 0;'>📝 Projetos</h4>", unsafe_allow_html=True)
            st.markdown("<p style='font-size: 13px; color: #899BBD; line-height: 1.2;'>Todos os projetos ativos com status, progresso, datas e valores</p>", unsafe_allow_html=True)
            st.download_button(
                label="📥 Baixar CSV",
                data=get_mock_csv("projetos"),
                file_name="projetos.csv",
                mime="text/csv",
                use_container_width=True
            )
            
        with st.container(border=True):
            st.markdown("<h4 style='color: #012970; font-weight: 700; margin-bottom: 0;'>🎯 Resultados Mensais</h4>", unsafe_allow_html=True)
            st.markdown("<p style='font-size: 13px; color: #899BBD; line-height: 1.2;'>Evolução mensal de cada indicador</p>", unsafe_allow_html=True)
            st.download_button(
                label="📥 Baixar CSV",
                data=get_mock_csv("resultados_ind"),
                file_name="resultados_indicadores.csv",
                mime="text/csv",
                use_container_width=True
            )

    with col2:
        with st.container(border=True):
            st.markdown("<h4 style='color: #012970; font-weight: 700; margin-bottom: 0;'>📊 Etapas dos Projetos</h4>", unsafe_allow_html=True)
            st.markdown("<p style='font-size: 13px; color: #899BBD; line-height: 1.2;'>Etapas detalhadas de cada projeto</p>", unsafe_allow_html=True)
            st.download_button(
                label="📥 Baixar CSV",
                data=get_mock_csv("etapas"),
                file_name="etapas.csv",
                mime="text/csv",
                use_container_width=True
            )
            
        with st.container(border=True):
            st.markdown("<h4 style='color: #012970; font-weight: 700; margin-bottom: 0;'>🚩 KRs Direc</h4>", unsafe_allow_html=True)
            st.markdown("<p style='font-size: 13px; color: #899BBD; line-height: 1.2;'>Key Results com vínculos a indicadores e gerentes</p>", unsafe_allow_html=True)
            st.download_button(
                label="📥 Baixar CSV",
                data=get_mock_csv("krs"),
                file_name="krs.csv",
                mime="text/csv",
                use_container_width=True
            )
            
    with col3:
        with st.container(border=True):
            st.markdown("<h4 style='color: #012970; font-weight: 700; margin-bottom: 0;'>📈 Indicadores PD</h4>", unsafe_allow_html=True)
            st.markdown("<p style='font-size: 13px; color: #899BBD; line-height: 1.2;'>Indicadores com conceito e meta</p>", unsafe_allow_html=True)
            st.download_button(
                label="📥 Baixar CSV",
                data=get_mock_csv("indicadores_pd"),
                file_name="indicadores_pd.csv",
                mime="text/csv",
                use_container_width=True
            )
            
        with st.container(border=True):
            st.markdown("<h4 style='color: #012970; font-weight: 700; margin-bottom: 0;'>📉 Resultados - KRs</h4>", unsafe_allow_html=True)
            st.markdown("<p style='font-size: 13px; color: #899BBD; line-height: 1.2;'>Evolução mensal de cada KR</p>", unsafe_allow_html=True)
            st.download_button(
                label="📥 Baixar CSV",
                data=get_mock_csv("resultados_krs"),
                file_name="resultados_krs.csv",
                mime="text/csv",
                use_container_width=True
            )
