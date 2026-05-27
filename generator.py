import streamlit as st
from groq import Groq
from PIL import Image
import io
import base64
from config import PERFIL, HABILIDADES, EXPERIENCIA, EDUCACION, IDIOMAS, PROMPT_SISTEMA

def get_client():
    return Groq(api_key=st.secrets["GROQ_API_KEY"])


def imagen_a_base64(imagen: Image.Image) -> str:
    buffer = io.BytesIO()
    imagen.save(buffer, format="PNG")
    return base64.b64encode(buffer.getvalue()).decode("utf-8")


def extraer_texto_de_imagen(imagen: Image.Image) -> str:
    client = get_client()
    img_b64 = imagen_a_base64(imagen)
    respuesta = client.chat.completions.create(
        model="llama-3.2-11b-vision-preview",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/png;base64,{img_b64}"},
                    },
                    {
                        "type": "text",
                        "text": "Extrae y transcribe todo el texto visible en esta imagen de oferta de trabajo. Incluye el nombre del puesto, empresa, requisitos y descripcion.",
                    },
                ],
            }
        ],
        max_tokens=1024,
    )
    return respuesta.choices[0].message.content


def generar_carta(descripcion_puesto: str, info_adicional: str = "") -> str:
    client = get_client()

    contacto = f"""
- Email: {PERFIL['email']}
- Telefono: {PERFIL['telefono']}
- LinkedIn: {PERFIL['linkedin']}
- GitHub: {PERFIL['github']}"""

    if PERFIL.get("portfolio"):
        contacto += f"\n- Portfolio: {PERFIL['portfolio']}"

    prompt = f"""
{PROMPT_SISTEMA}

DATOS DE CONTACTO DEL CANDIDATO (incluir al final de la carta):
{contacto}

OFERTA DE TRABAJO:
{descripcion_puesto}
"""
    if info_adicional.strip():
        prompt += f"\nINFORMACION ADICIONAL DEL CANDIDATO:\n{info_adicional}"

    prompt += "\n\nEscribe la carta de presentacion ahora:"

    respuesta = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1500,
    )
    return respuesta.choices[0].message.content
