import pandas as pd
import numpy as np

# --- Data Mocking for Dashboard ---

# Dashboard Metrics
dashboard_metrics = {
    "indicadores_pd": 8,
    "indicadores_atb": 23,
    "krs": 2,
    "iniciativas": 89,
    "progresso_medio": 41,
    "mercados": 3,
    "nichos": 4,
    "subnichos": 7,
    "executivos": 4,
    "gerentes": 4,
    "diretorias": 6
}

# Initiatives Status for Donut Chart
status_counts = pd.DataFrame([
    {"Status": "A Iniciar", "Count": 11, "Color": "#1E3B8B"},  # BB Dark Blue variant
    {"Status": "Em Andamento", "Count": 58, "Color": "#00E096"}, # Green variant
    {"Status": "Atrasada", "Count": 14, "Color": "#FFD700"}, # Yellow variant
    {"Status": "Concluída", "Count": 6, "Color": "#FF5252"}  # Red variant
])

# Top 10 Initiatives
top_10_initiatives = pd.DataFrame([
    {"Nome": "Boletim VoC Janeiro 26 - Visão...", "Progresso": 100},
    {"Nome": "Elaboração de Plano de Ação pa...", "Progresso": 100},
    {"Nome": "Diretrizes Normativas para int...", "Progresso": 100},
    {"Nome": "HUB de Beneficios - Portal BB", "Progresso": 100},
    {"Nome": "Show Rural Coopavel", "Progresso": 100},
    {"Nome": "Ferramenta PDI", "Progresso": 100},
    {"Nome": "Inauguração Ponto BB Belém", "Progresso": 90},
    {"Nome": "Primeira Casa Estilo", "Progresso": 90},
    {"Nome": "Indicadores e metas para monit...", "Progresso": 85},
    {"Nome": "Planejamento dos Conselhos de ...", "Progresso": 80}
]).sort_values(by="Progresso", ascending=True)

# --- Data Mocking for Iniciativas ---

iniciativas_list = [
    {"nome": "Parceria com Empresas de Formatura | BBPay", "progresso": 25, "status": "Atrasada"},
    {"nome": "Nova temporada Circuito Rolê que Rende", "progresso": 25, "status": "Atrasada"},
    {"nome": "Banco Imobiliário Agro em parceria com a Estrela", "progresso": 60, "status": "Em Andamento"},
    {"nome": "Marketplace Education Rolê que Rende (MVP Unesp)", "progresso": 25, "status": "Em Andamento"},
    {"nome": "Rentabilização do Onboarding", "progresso": 15, "status": "Em Andamento"},
    {"nome": "Ampliação da Célula de Solução de Dívidas", "progresso": 30, "status": "Em Andamento"},
    {"nome": "Crédito do Trabalhador no Hubb PF", "progresso": 50, "status": "Em Andamento"},
    {"nome": "Ativação de cartão de crédito por atendimento texto", "progresso": 75, "status": "Em Andamento"},
    {"nome": "Novo Site Exclusivo", "progresso": 75, "status": "Em Andamento"},
    {"nome": "Revisão critérios para Encarteiramento", "progresso": 50, "status": "Em Andamento"}
]

# --- Data Mocking for Indicadores ATB ---

indicadores_atb_list = [
    {"nome": "Satisfação do Cliente Externo", "valor": 990, "tendencia": "up"},
    {"nome": "Custo do Crédito", "valor": 700, "tendencia": "up"},
    {"nome": "Margem de Contribuição PF", "valor": 945, "tendencia": "up"},
    {"nome": "Icred 30", "valor": 1175, "tendencia": "up"},
    {"nome": "Principalidade de Clientes Negociais PF", "valor": 980, "tendencia": "down"},
    {"nome": "Churn Clientes PF", "valor": 1500, "tendencia": "down"},
    {"nome": "Clientes Engajados na Plataforma de Benefícios", "valor": 1225, "tendencia": "up"},
    {"nome": "Atração Clientes Jovens", "valor": 920, "tendencia": "up"},
    {"nome": "Rejuvenescimento do Resultado", "valor": 940, "tendencia": "up"},
    {"nome": "Clientes Ativos Rentáveis", "valor": 1100, "tendencia": "up"},
    {"nome": "Liderança na Agricultura Familiar", "valor": 1382.5, "tendencia": "up"},
    {"nome": "Reconquista Cliente Agro", "valor": 0, "tendencia": "up"},
    {"nome": "Prioridades Corporativas", "valor": 1000, "tendencia": "up"},
    {"nome": "Despesas Administrativas", "valor": 0, "tendencia": "down"},
    {"nome": "Diversidade, Equidade e Inclusão - Liderança", "valor": -33.33, "tendencia": "down"},
    {"nome": "Agenda 30 BB", "valor": 0, "tendencia": "up"},
    {"nome": "ECI - Efetividade dos Controles Internos", "valor": 0, "tendencia": "up"},
    {"nome": "IMA - Índice de Maturidade Analítica", "valor": 0, "tendencia": "up"}
]

# --- Mock CSVs for Exportar ---
def get_mock_csv(data_type):
    df = pd.DataFrame()
    if data_type == "projetos":
        df = pd.DataFrame({"ID": [1, 2], "Nome": ["Projeto A", "Projeto B"], "Status": ["Ativo", "Concluído"]})
    elif data_type == "krs":
         df = pd.DataFrame({"ID": [101, 102], "Nome KR": ["Atração Público Jovem", "Rejuvenescimento"], "Meta": [1000, 500]})
    # In a real app, generate all other types...
    else:
         df = pd.DataFrame({"Data": ["Sem registros"]})
    return df.to_csv(index=False, sep=";").encode("utf-8")
