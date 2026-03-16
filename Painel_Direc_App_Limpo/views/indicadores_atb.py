import streamlit as st
from utils.data_mock import indicadores_atb_list

def render():
    st.title("Indicadores ATB")
    st.markdown("<p style='color: gray;'>Gerenciamento dos Indicadores ATB</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([8, 2])
    with col2:
        st.button("+ Novo Indicador ATB", type="primary", use_container_width=True)

    st.write("---")

    # Group in rows of 3
    num_cols = 3
    cols = st.columns(num_cols)
    
    for i, ind in enumerate(indicadores_atb_list):
        col = cols[i % num_cols]
        with col:
            with st.container(border=True):
                # Header row
                h_col1, h_col2, h_col3 = st.columns([6, 1, 1], vertical_alignment="center")
                with h_col1:
                    st.markdown(f"<span style='font-weight: 700; color: #012970; font-size: 0.95rem;'>📶 {ind['nome']}</span>", unsafe_allow_html=True)
                with h_col2:
                    st.markdown("📈" if ind['tendencia'] == "up" else "📉")
                with h_col3:
                    st.markdown("<span style='font-size: 13px; cursor: pointer; color: gray;'>📝</span>", unsafe_allow_html=True)
                
                # Bottom row
                st.write("")
                b_col1, b_col2 = st.columns([1, 1], vertical_alignment="center")
                with b_col1:
                    st.markdown("<span style='color: #899BBD; font-size: 0.9rem; font-weight: 500;'>Último resultado:</span>", unsafe_allow_html=True)
                with b_col2:
                    color = "#4154F1" if ind['valor'] > 0 else "#FF5252"
                    bg_color = "#E5E8FF" if ind['valor'] > 0 else "#FFE5E5"
                    
                    st.markdown(f"<div style='color: {color}; background-color: {bg_color}; padding: 4px 10px; border-radius: 12px; font-weight: 700; font-size: 0.95rem; display: inline-block; text-align: center; width: 100%;'>{ind['valor']}</div>", unsafe_allow_html=True)
                st.write("") # spacing
