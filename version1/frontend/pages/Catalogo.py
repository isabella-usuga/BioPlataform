"""Streamlit page displaying the catalogue of available bioinformatics tools."""
import streamlit as st
from utils.api_client import get

st.title("📊 Catálogo de Herramientas Bioinformáticas")
st.caption("Selecciona una opción para iniciar un análisis")

features = get("auth/features/") or []
if not features:
    st.info("No hay herramientas activas actualmente.")
    st.stop()

cols = st.columns(3)
for i, feature in enumerate(features):
    with cols[i % 3]:
        st.metric(label=f"{feature['icon']} {feature['name']}", value="✅ Disponible")
        st.caption(feature['description'])
        if st.button("Usar →", key=f"b_{i}"):
            st.session_state['tool'] = feature['name']
            st.switch_page("pages/2_🧬_Analisis.py")
