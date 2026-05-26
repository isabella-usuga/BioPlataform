"""Streamlit page for managing projects and uploading sequences."""
import pandas as pd
import streamlit as st
from utils.api_client import post, get

st.title("📁 Gestión de Proyectos y Secuencias")
t1, t2 = st.tabs(["Proyectos", "Secuencias & Upload"])

with t1:
    projs = get("seq/projects/") or []
    if projs:
        st.dataframe(pd.DataFrame(projs), use_container_width=True)
    with st.form("new_proj"):
        name = st.text_input("Nombre")
        desc = st.text_area("Descripción")
        if st.form_submit_button("Crear Proyecto") and name:
            post("seq/projects/", {"name": name, "description": desc})
            st.rerun()

with t2:
    seqs = get("seq/") or []
    if seqs:
        st.dataframe(pd.DataFrame(seqs), use_container_width=True)
    with st.form("upload"):
        proj_options = [(p['id'], p['name']) for p in get("seq/projects/") or []]
        proj = st.selectbox("Proyecto", options=proj_options)
        uploaded_file = st.file_uploader("Cargar .fasta o .txt", type=["fasta", "txt"])
        seq_type = st.selectbox("Tipo", ["DNA", "RNA"])
        is_ref = st.checkbox("Marcar como Referencia")
        if st.form_submit_button("Subir") and uploaded_file:
            post(
                "seq/upload/",
                {"type": seq_type, "project_id": proj[0] if proj else None, "is_reference": is_ref},
                files={"file": uploaded_file},
            )
            st.success("Cargado")
            st.rerun()
