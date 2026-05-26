"""Main Streamlit app entry point with authentication and navigation."""
import streamlit as st
from utils.api_client import post, get 

st.set_page_config(page_title="BioPlatform", page_icon="🧬", layout="wide")

if 'token' not in st.session_state:
    st.session_state['token'] = None

if not st.session_state['token']:
    st.title("🧬 Acceso a BioPlatform")
    tab = st.tabs(["Iniciar Sesión", "Registrarse"])[0]
    with tab:
        em = st.text_input("Email")
        pw = st.text_input("Contraseña", type="password")
        if st.button("Entrar") and em and pw:
            res = post("auth/login/", {"email": em, "password": pw})
            if res and 'access' in res:
                st.session_state['token'] = res['access']
                st.rerun()
            else:
                st.error("Credenciales inválidas")
else:
    with st.sidebar:
        st.success(f"👤 {get('auth/features/') and 'Sesión Activa'}")
        if st.button("🚪 Cerrar Sesión"):
            del st.session_state['token']
            st.rerun()
        st.page_link("pages/1_📊_Catalogo.py", label="📊 Catálogo")
        st.page_link("pages/2_🧬_Analisis.py", label="🧬 Análisis")
        st.page_link("pages/3_📁_Proyectos.py", label="📁 Proyectos")
        st.page_link("pages/4_📈_Reportes.py", label="📈 Reportes")
