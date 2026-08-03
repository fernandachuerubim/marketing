# Marketing Campaign Dashboard

Dashboard interativo para análise de desempenho de campanhas de marketing e previsão de cliques com Machine Learning.

## Estrutura do Projeto
```
rev/
├── home.py                          # Página inicial com navegação
├── pages/
│   ├── app.py                       # 1º Painel - Campanhas de Marketing
│   └── machine.py                   # 2º Painel - Machine Learning
├── dataset/
│   └── Marketing campaign dataset.csv
├── parametros/
│   └── pipeline.joblib
├── notebook/
│   └── revisao.ipynb
├── pyproject.toml
└── README.md
```

## Funcionalidades

### 1º Painel - Análise de Desempenho (`pages/app.py`)

**KPIs Principais**
- Impressões, cliques e CTR médio
- Custo total e CPA médio

**Análises Temporais**
- Série temporal de impressões, cliques e custo diário
- Comparativo semana vs fim de semana

**Análises Comparativas**
- Desempenho por canal e rede
- Top 10 search tags e keywords
- Performance por search tag category
- Performance por template e canal

**Análises de Eficiência**
- CTR e CPA médio 
- Distribuição de CTR por canal


**Análises Avançadas**
- Matriz de correlação entre métricas
- Scatter CTR vs CPC por canal
- Heatmap de cliques por dia da semana e mês
- Top/bottom 10 dias por cliques


### 2º Painel - Machine Learning (`pages/machine.py`)

- Previsão de cliques com pipeline scikit-learn
- Inputs interativos: dias, anunciante, rede, orçamento, canal, moeda, custo médio, keyword
- Modelo carregado de `parametros/pipeline.joblib`

## Como executar
```bash
streamlit run home.py
```

## Dados

Dataset: `dataset/Marketing campaign dataset.csv`

## Tecnologias

- Python 3.13+
- Streamlit
- Pandas
- Plotly
- Scikit-learn
- NumPy
- SciPy