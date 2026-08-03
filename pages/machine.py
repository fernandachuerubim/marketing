import streamlit as st
import joblib
from pages.app import load_data
import pandas as pd

st.set_page_config(page_title="Machine Learning", layout="wide")
col1, col2 = st.columns(2, border=True)
col1.page_link("pages/app.py", label="Marketing Campaign Dashboard (1º Painel)", icon="💳")
col2.page_link(
    "pages/machine.py", label="Machine Learning (2º Painel)", icon="📊"
)

df = load_data()

st.subheader("Selecione as opções abaixo para gerar o Modelo Machine Learning")


no_of_days = st.slider(
    label="Opção 1 - Número de Dias",
    min_value=df["no_of_days"].min(),
    max_value=df["no_of_days"].max(),
    value=30
    )

advertiser_name = st.selectbox(
    label="Opção 2 - Nome do Anunciante",
    options=df["ext_service_name"].unique()
)

ext_service_name = st.selectbox(
    label='Opção 3 - Nome do Serviço Externo',
    options=df["ext_service_name"].unique()
)

approved_budget = st.number_input(
    label="Opção 4 - Orçamento Aprovado",
    min_value=df["approved_budget"].min(),
    max_value=df["approved_budget"].max(),
    step=100.0
)

channel_name = st.selectbox(
    label="Opção 5 - Canal",
    options=df["channel_name"].unique(),
)

campaign_budget_usd = st.number_input(
    label="Opção 6 - Orçamento da Campanha em Dólar",
    min_value=100.0,
    max_value=df["campaign_budget_usd"].max(),
    step=100.0,
    value=15_000.0
)

currency_code = st.selectbox(
    label="Opção 7 - Código da Moeda",
    options=df["currency_code"].unique(),
    index=1
)

media_cost_usd = st.number_input(
    label="Opção 8 - Custo Médio em Dólar",
    min_value=100.0,
    max_value=df["media_cost_usd"].max(),
    step=100.0
)
    
keywords = st.selectbox(
    label="Opção 9 - Palavra Chave",
    options=df["keywords"].unique()
)

st.markdown("# ANÁLISE PREDITIVA", text_alignment="center")
predict_btn = st.button(
    "⏳Rodar Previsão 👈 clique aqui", use_container_width=True
)

if predict_btn:
    payload = {
        'no_of_days': [no_of_days], 
        'ext_service_name': [ext_service_name], 
        'advertiser_name': [advertiser_name], 
        'approved_budget': [approved_budget],
       'channel_name': [channel_name], 
       'campaign_budget_usd': [campaign_budget_usd], 
       'currency_code': [currency_code],
       'media_cost_usd': [media_cost_usd], 
       'keywords': [keywords]
    }

    data = pd.DataFrame(payload)

    model = joblib.load("parametros/pipeline.joblib")

    pred = model.predict(data)

    data["pred"] = model.predict(data)

    st.dataframe(
        data[["no_of_days", "advertiser_name", "channel_name", "pred"]].rename(
            columns={
                "no_of_days": "Dias",
                "advertiser_name": "Nome do Anunciante",
                "channel_name": "Canal",
                "pred": "Predição de Cliques",
            }
        )
    )

    