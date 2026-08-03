import streamlit as st

score = st.Page(
    "pages/app.py", title="Marketing Campaign Dashboard (1º Painel)", icon="💳"
)
modelo = st.Page("pages/machine.py", title="Machine Learning (2º Painel)", icon="📊")


if __name__ == "__main__":
    pg = st.navigation([score, modelo])
    pg.run()