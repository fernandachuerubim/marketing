import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Marketing Companing Dashboard", layout="wide")
col1, col2 = st.columns(2, border=True)
col1.page_link(
    "pages/app.py", label="Marketing Campaign Dashboard (1º Painel)", icon="💳"
)
col2.page_link(
    "pages/machine.py", label="Machine Learning (2º Painel)", icon="📊"
)

data_path = "dataset/Marketing campaign dataset.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(data_path)
    df["time"] = pd.to_datetime(df["time"])
    df["approved_budget"] = df["approved_budget"].fillna(df["approved_budget"].median())
    df = df.sort_values("time")

    return df

df = load_data()

st.title("Dashboard da Campanha de Marketing")
st.subheader("Análise de Desempenho das Campanhas de Marketing")

st.sidebar.header("Filtro")
min_date = df["time"].min().date()
max_date = df["time"].max().date()

date_range_min, date_range_max = st.sidebar.date_input(
    label="Período",
    min_value=min_date,
    max_value=max_date,
    value=(min_date,max_date)
)

channels = st.sidebar.multiselect(
    label="Canal [channel_name]",
    options=sorted(df["channel_name"].unique()),
    default=sorted(df["channel_name"].unique())
)

networks = st.sidebar.multiselect(
    label="Rede [ext_service_name]",
    options=sorted(df["ext_service_name"].unique()),
    default=sorted(df["ext_service_name"].unique())
)

advertisers = st.sidebar.multiselect(
    label="Anunciante [advertiser_name]",
    options=sorted(df["advertiser_name"].unique()),
    default=sorted(df["advertiser_name"].unique())
)

filtro = df[
    (df["time"].dt.date >= date_range_min) & (df["time"].dt.date <= date_range_max) 
    & (df["channel_name"].isin(channels))
    & (df["ext_service_name"].isin(networks))
    & (df["advertiser_name"].isin(advertisers))
].copy()

# st.dataframe(filtro) #isso é pra testar os filtros do sidebar se está funcionando

if filtro.empty: # verifica se está vazio
    st.warning("Nem um filtro disponível")
    st.stop()

filtro["ctr"] = filtro.apply(
    lambda row: (row['clicks'] / row['impressions'] if row ['impressions']> 0 else 0), 
    axis='columns')

filtro["cpa"] = filtro.apply(
    lambda row: (row['media_cost_usd'] / row['clicks'] if row ['clicks']> 0 else 0), 
    axis='columns')

st.header("KPIs Principais")

col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    st.metric(
        label="Impressões",
        value=f"{filtro['impressions'].sum():,.0f}".replace(",", "."),
    )

with col2:
    st.metric(
        label="Cliques",
        value=f"{filtro['clicks'].sum():,.0f}".replace(",", "."),
    )

with col3:
    st.metric(label="CTR Médio",value=f"{filtro['ctr'].mean():,.2%}")

with col4:
    st.metric(
        label="Custo Total (USD)",
        value=f"{filtro['media_cost_usd'].sum():,.0f}".replace(",", "."),
    )

with col5:
    st.metric(
        label="CPA Médio",
        value=f"{filtro['cpa'].sum():,.0f}".replace(",", "."),
    )

st.header("Desempenho Impressões x Cliques")

daily = (
    filtro.groupby("time")
    .agg({"impressions": "sum", "clicks": "sum", "media_cost_usd": "sum"})
    .reset_index()
)

fig = go.Figure()
fig.add_trace(
    go.Scatter(
        x=daily['time'],
        y=daily['impressions'],
        mode='lines',
        name="impressões"
    )
)

fig.add_trace(
    go.Scatter(
        x=daily['time'],
        y=daily['clicks'],
        mode='lines',
        name="cliques"
    )
)

fig.update_layout(xaxis_title="Data",yaxis_title="Volume")

st.plotly_chart(fig, use_container_width=True)

st.header("Custo por Dia")

fig_bar = px.bar(
    daily, 
    x="time", 
    y="media_cost_usd",
    labels={"media_cost_usd": "Custo (USD)", "time": "Data"})

st.plotly_chart(fig_bar, use_container_width=True)

st.header("Semana x Fim de Semana")

weekday_data = (
    filtro.groupby("weekday_cat").agg({"impressions": "sum", "clicks": "sum" }).reset_index()
)

fig_weekday = px.bar(
    weekday_data,
    x="weekday_cat",
    y=["impressions", "clicks"],
    labels={"weekday_cat": "Semana", "value": "Volume"},
    barmode="group"
)

st.plotly_chart(fig_weekday, use_container_width=True)

col1, col2 = st.columns(2)

with col1:
    channel_data = (
        filtro.groupby("channel_name").agg({"impressions": "sum", "clicks": "sum"}).reset_index()
    )

    fig_channel = px.bar(
        channel_data,
        x="channel_name",
        y="clicks",
        title="Cliques por Canal",
        color="channel_name",
        labels={"channel_name": "Canal", "clicks": "cliques"}
    )

    st.plotly_chart(fig_channel, use_container_width=True)

with col2:
    ext_service_name_data = (
        filtro.groupby("ext_service_name").agg({"impressions": 'sum', "clicks": 'sum', "media_cost_usd": 'sum'}). reset_index()
    )

    fig_ext_service_name = px.pie(
        ext_service_name_data,
        values="media_cost_usd",
        names="ext_service_name",
        title="Distribuição de Custo por Rede"
    )

    st.plotly_chart(fig_ext_service_name, use_container_width=True)

col1, col2 = st.columns(2)

with col1:
    search_data = (
        filtro.groupby("search_tags").agg({"impressions": "sum", "clicks": "sum"})
        .sort_values(by="clicks", ascending=True)
        .head(10)
        .reset_index()
    )

    fig_search_tag = px.bar(
        search_data,
        x="clicks",
        y="search_tags",
        title="Top 10 Search Tags",
        color="clicks",
        labels={"search_tags": "Busca por tags", "clicks": "cliques"}
    )

    st.plotly_chart(fig_search_tag, use_container_width=True)

with col2:
    keyword_data = (
        filtro.groupby("keywords")
        .agg({"impressions": "sum", "clicks": "sum"})
        .sort_values("clicks", ascending=True)
        .head(10)
        .reset_index()
    )

    fig_keyword = px.bar(
        keyword_data,
        x="clicks",
        y="keywords",
        title="Top 10 keywords",
        color="clicks",
        labels={"keywords": "palavra chave", "clicks": "cliques"}
    )

    st.plotly_chart(fig_keyword, use_container_width=True)