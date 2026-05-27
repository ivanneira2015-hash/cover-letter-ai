import streamlit as st
from PIL import Image
from generator import extraer_texto_de_imagen, generar_carta
from config import PERFIL

st.set_page_config(
    page_title="Generador de Cartas - Walter Neira",
    page_icon="✉️",
    layout="centered",
)

st.title("Generador de Cartas de Presentacion")
st.caption(f"Perfil: **{PERFIL['nombre']}** | {PERFIL['profesion']}")

st.divider()

modo = st.radio(
    "Como queres ingresar la oferta de trabajo?",
    ["Pegar texto de la oferta", "Subir imagen de la oferta"],
    horizontal=True,
)

descripcion = ""

if modo == "Pegar texto de la oferta":
    descripcion = st.text_area(
        "Pega aqui la descripcion del puesto",
        height=250,
        placeholder="Empresa XYZ busca desarrollador Full Stack con experiencia en React y Node.js...",
    )

else:
    archivo = st.file_uploader(
        "Subi una captura de pantalla o foto de la oferta",
        type=["png", "jpg", "jpeg", "webp"],
    )
    if archivo:
        imagen = Image.open(archivo)
        st.image(imagen, caption="Imagen cargada", use_column_width=True)

        if st.button("Extraer texto de la imagen", type="secondary"):
            with st.spinner("Leyendo imagen con Ollama..."):
                descripcion = extraer_texto_de_imagen(imagen)
            st.session_state["descripcion_extraida"] = descripcion
            st.success("Texto extraido!")
            st.text_area("Texto detectado (podes editarlo):", value=descripcion, height=200)

        if "descripcion_extraida" in st.session_state:
            descripcion = st.session_state["descripcion_extraida"]

st.divider()

info_adicional = st.text_area(
    "Informacion adicional tuya para esta postulacion (opcional)",
    height=100,
    placeholder="Ej: Tengo 3 anos de experiencia en React, trabaje en startups fintech...",
)

if st.button("Generar Carta de Presentacion", type="primary", disabled=not descripcion.strip()):
    with st.spinner("Generando carta personalizada con Ollama... (puede tardar unos segundos)"):
        carta = generar_carta(descripcion, info_adicional)
    st.session_state["carta"] = carta

if "carta" in st.session_state:
    st.divider()
    st.subheader("Tu carta de presentacion:")
    st.text_area("Carta generada", value=st.session_state["carta"], height=500)

    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            label="Descargar como .txt",
            data=st.session_state["carta"],
            file_name="carta_presentacion.txt",
            mime="text/plain",
        )
    with col2:
        if st.button("Nueva carta"):
            del st.session_state["carta"]
            st.rerun()
