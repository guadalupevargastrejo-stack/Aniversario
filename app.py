import streamlit as st
import base64
import os

# 1. Configuración básica de la página (título en la pestaña y ancho)
st.set_page_config(page_title="Feliz Aniversario mi amor", page_icon="❤️", layout="centered")


# 2. Función para convertir imágenes y audios a base64 (necesario para incrustarlos en HTML/CSS)
def get_base64(file_path):
    if os.path.exists(file_path):
        with open(file_path, "rb") as f:
            data = f.read()
        return base64.b64encode(data).decode()
    return None


# 3. CSS personalizado para fondo romántico y animaciones del texto
st.markdown("""
<style>
/* Color de fondo degradado romántico */
.stApp {
    background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 99%, #fecfef 100%);
}
/* Animación de latido para el título */
.titulo-corazon {
    text-align: center;
    color: #d63384;
    font-family: 'Comic Sans MS', cursive, sans-serif;
    animation: latido 1.5s infinite;
    text-shadow: 2px 2px 4px #ffb3c6;
}
@keyframes latido {
    0% { transform: scale(1); }
    50% { transform: scale(1.05); }
    100% { transform: scale(1); }
}
.mensaje-bonito {
    text-align: center;
    font-size: 20px;
    color: #333;
    font-style: italic;
    margin-bottom: 30px;
}
</style>
""", unsafe_allow_html=True)

# 4. Encabezado de la página
st.markdown("<h1 class='titulo-corazon'>¡Feliz Primer Aniversario, Mi Amor! ❤️</h1>", unsafe_allow_html=True)
st.markdown(
    "<p class='mensaje-bonito'>Este ha sido el mejor año de mi vida. Haz clic en las fotos para recordar nuestros momentos mágicos con nuestra música...</p>",
    unsafe_allow_html=True)


# 5. Función que crea la foto con animación al pasar el mouse y reproduce música al hacer clic
def crear_foto_musical(img_path, audio_path, audio_id):
    img_b64 = get_base64(img_path)
    audio_b64 = get_base64(audio_path)

    if img_b64 and audio_b64:
        # Detectar el formato de la imagen
        tipo_img = "png" if img_path.lower().endswith(".png") else "jpeg"

        # HTML y CSS inyectado para la interactividad
        html_code = f"""
        <style>
        .foto-animada {{
            width: 100%;
            border-radius: 15px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
            border: 4px solid white;
            transition: transform 0.4s ease, box-shadow 0.4s ease;
            cursor: pointer;
        }}
        .foto-animada:hover {{
            transform: scale(1.05) rotate(-2deg); /* Efecto de acercamiento e inclinación */
            box-shadow: 0 12px 24px rgba(255, 105, 180, 0.7); /* Brillo rosado */
        }}
        </style>

        <!-- Imagen que al darle clic reproduce el audio -->
        <img src="data:image/{tipo_img};base64,{img_b64}" class="foto-animada" onclick="document.getElementById('{audio_id}').play()">

        <!-- Etiqueta de audio oculta -->
        <audio id="{audio_id}" src="data:audio/mp3;base64,{audio_b64}"></audio>
        """
        st.markdown(html_code, unsafe_allow_html=True)
    else:
        st.warning(f"No se encontró el archivo: {img_path} o {audio_path}. Asegúrate de que estén en la misma carpeta.")


# 6. Crear columnas para acomodar las fotos como una galería
col1, col2 = st.columns(2)

with col1:
    # Vinculamos la primera foto con la primera canción
    crear_foto_musical("foto1.jpg", "cancion1.mp3", "audio1")
    st.markdown("<p style='text-align:center; font-weight:bold;'>Gracias por quererme tanto /p>",
                unsafe_allow_html=True)

with col2:
    # Vinculamos la segunda foto con la segunda canción
    crear_foto_musical("foto2.jpg", "cancion2.mp3", "audio2")
    st.markdown("<p style='text-align:center; font-weight:bold;'>Un día muy especial 🌟</p>", unsafe_allow_html=True)

st.write("---")
st.markdown("<h2 class='titulo-corazon'>¡Te amo muchísimo! Por muchos años más a tu lado. 🥰</h2>",
            unsafe_allow_html=True)