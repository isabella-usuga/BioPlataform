"""Streamlit page for user dashboard and analysis reports."""
import pandas as pd
import plotly.express as px
import streamlit as st
from utils.api_client import get

st.title("📈 Dashboard y Reportes")

rep = get("reports/user/") or {}
if not rep:
    st.warning("Sin datos")
    st.stop()

c1, c2, c3 = st.columns(3)
c1.metric("Secuencias", rep.get("sequences", 0))
c2.metric("Proyectos", rep.get("projects", 0))
c3.metric("Análisis", rep.get("analyses", 0))

st.subheader("Uso por Herramienta")
df = pd.DataFrame(rep.get("by_type", []))
if not df.empty and 'c' in df.columns:
    fig = px.bar(
        df, x="type", y="c",
        title="Cantidad de Análisis",
        color="c",
        color_continuous_scale="Blues",
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("Realiza análisis para ver estadísticas.")
