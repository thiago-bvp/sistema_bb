import streamlit as st
import pandas as pd
from utils.data_mock import iniciativas_list

def render():
    st.title("Iniciativas")
    st.markdown("<p style='color: gray;'>89 iniciativas cadastradas</p>", unsafe_allow_html=True)
    
    st.write("---")

    # Filter
    status_filter = st.selectbox(
        "Filtrar status:",
        ["Todos", "A Iniciar", "Em Andamento", "Atrasada", "Concluída"]
    )

    st.write("---")

    # Filter the list
    filtered_list = iniciativas_list
    if status_filter != "Todos":
        filtered_list = [item for item in iniciativas_list if item["status"] == status_filter]

    # Render List
    col_btn = st.columns([8, 2])
    with col_btn[1]:
        st.button("+ Nova Iniciativa", type="primary", use_container_width=True)

    st.write("") # spacing

    for item in filtered_list:
        with st.container(border=True):
            col1, col2, col3, col4, col5 = st.columns([4, 2, 1, 1, 1], vertical_alignment="center")
            
            with col1:
                st.markdown(f"<span style='font-weight: 600; color: #012970;'>🚀 {item['nome']}</span>", unsafe_allow_html=True)
            
            with col2:
                # Progress bar
                st.progress(item["progresso"] / 100)
            
            with col3:
                # Status Badge imitation
                color = "gray"
                bg_color = "#f0f0f0"
                if item["status"] == "Atrasada":
                    color = "#FF5252"
                    bg_color = "#FFE5E5"
                elif item["status"] == "Em Andamento":
                    color = "#4154F1"
                    bg_color = "#E5E8FF"
                
                st.markdown(f"<div style='color: {color}; font-size: 13px; font-weight: 600; background-color: {bg_color}; padding: 4px 10px; border-radius: 20px; text-align: center;'>{item['status']}</div>", unsafe_allow_html=True)

            with col4:
                st.markdown(f"<span style='font-weight: 700; color: #012970;'>{item['progresso']}%</span>", unsafe_allow_html=True)
            
            with col5:
                # Actions (Edit/Delete icons mock)
                st.markdown("<div style='text-align: right; cursor: pointer;'>📝 &nbsp; 🗑️</div>", unsafe_allow_html=True)
