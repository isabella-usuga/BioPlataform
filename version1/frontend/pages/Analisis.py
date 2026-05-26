"""Streamlit page for executing bioinformatics analyses on sequences."""
import pandas as pd
import streamlit as st
from utils.api_client import post, get
from utils.export import to_csv, to_pdf


def build_dataframe(data):
    """Build a DataFrame from the analysis result data."""
    if "aa_mutations" in data:
        return pd.DataFrame(data["aa_mutations"])
    if "locations" in data:
        return pd.DataFrame(data["locations"])
    if "protein" in data:
        st.code(data["protein"])
        return pd.DataFrame([{
            "longitud": data["length"],
            "tiene_stop": data["has_stop"],
        }])
    return pd.DataFrame([data] if not isinstance(data, list) else data)


def show_results(tool, res):
    """Display analysis results with download buttons and project selector."""
    st.success("✅ Completado")
    df = build_dataframe(res["data"])

    c1, c2, _ = st.columns(3)
    c1.download_button("📥 CSV", to_csv(df), f"{tool}.csv", "text/csv")
    c2.download_button("📥 PDF", to_pdf(df, tool), f"{tool}.pdf", "application/pdf")

    proj_options = [(p['id'], p['name']) for p in get("seq/projects/") or []]
    proj = st.selectbox("Guardar en proyecto", options=proj_options, index=0)
    if proj:
        st.success(
            f"Resultado registrado. Asócialo al proyecto '{proj[1]}' desde Historial."
        )


def main():
    """Render the analysis execution page."""
    st.title("🧬 Ejecutar Análisis")

    tool = st.session_state.get("tool", "translation")
    seqs = get("seq/") or []
    refs = [s for s in seqs if s.get('is_reference')]

    with st.form("analisis_form"):
        ref_opt = None
        if tool == "mutational":
            ref_opt = st.selectbox(
                "Secuencia Referencia",
                options=[(s['id'], s['name']) for s in refs],
                format_func=lambda x: x[1],
            )
            if not refs:
                st.warning("Crea una secuencia y márcala como referencia primero.")
        seq = st.text_area("Ingresa secuencia (ADN/ARN)", height=150)
        frame = st.selectbox("Marco de Lectura", [0, 1, 2]) if tool == "translation" else 0
        run = st.form_submit_button("🔬 Ejecutar")

    if run:
        if not seq:
            st.warning("Ingresa una secuencia")
        else:
            payload = {"type": tool, "sequence": seq, "frame": frame}
            if tool == "mutational" and refs and ref_opt:
                payload["reference_sequence_id"] = ref_opt[0]
            with st.spinner("Procesando..."):
                res = post("analysis/execute/", payload)
                if res:
                    show_results(tool, res)


main()
