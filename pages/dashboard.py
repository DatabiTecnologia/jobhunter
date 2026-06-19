import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(page_title="Dashboard Vagas", layout="wide")

conn = sqlite3.connect("vagas.db")

df = pd.read_sql("SELECT * FROM vagas", conn)

conn.close()

st.title("🚀 Radar de Vagas BI")

# FILTROS
col1, col2, col3 = st.columns(3)

with col1:
    min_score = st.slider("Score mínimo", 0, 100, 70)

with col2:
    plataforma = st.selectbox(
        "Plataforma",
        ["Todas"] + list(df["plataforma"].unique())
    )

with col3:
    status = st.selectbox(
        "Status",
        ["Todos"] + list(df["status"].unique())
    )

# FILTRAGEM
df_filtered = df[df["score"] >= min_score]

if plataforma != "Todas":
    df_filtered = df_filtered[df_filtered["plataforma"] == plataforma]

if status != "Todos":
    df_filtered = df_filtered[df_filtered["status"] == status]

# MÉTRICAS
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total de Vagas", len(df))
col2.metric("Filtradas", len(df_filtered))
col3.metric("Score médio", round(df["score"].mean(), 1))
col4.metric("Top (90+)", len(df[df["score"] >= 90]))

st.divider()

# TABELA
st.dataframe(
    df_filtered.sort_values("score", ascending=False),
    use_container_width=True
)