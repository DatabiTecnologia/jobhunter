import streamlit as st
import sqlite3
import pandas as pd

st.title("🏆 Ranking de Vagas")

conn = sqlite3.connect("vagas.db")

df = pd.read_sql("""
SELECT
empresa,
cargo,
localizacao,
score,
status
FROM vagas
ORDER BY score DESC
""", conn)

conn.close()

st.dataframe(
    df,
    use_container_width=True
)