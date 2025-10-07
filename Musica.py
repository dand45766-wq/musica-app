import streamlit as st
import requests

st.set_page_config(page_title="🎧 Música Deezer", page_icon="🎵", layout="centered")

st.markdown("""
<h1 style='text-align:center; color:#1DB954;'>🎧 Buscador de Música</h1>
<p style='text-align:center; color:gray;'>Escucha una vista previa de tus canciones favoritas con Deezer</p>
<hr style='border:1px solid #ccc;'>
""", unsafe_allow_html=True)

busqueda = st.text_input("🎤 Escribe el nombre de una canción o artista")
buscar = st.button("🔍 Buscar música")

def buscar_musica(termino):
    url = f"https://api.deezer.com/search?q={termino}"
    return requests.get(url)

if buscar and busqueda.strip():
    with st.spinner("🎶 Buscando canciones..."):
        resp = buscar_musica(busqueda)
        if resp.status_code == 200:
            resultados = resp.json().get("data", [])
            if resultados:
                for cancion in resultados[:5]:
                    titulo = cancion["title"]
                    artista = cancion["artist"]["name"]
                    album = cancion["album"]["title"]
                    imagen = cancion["album"]["cover_medium"]
                    preview = cancion["preview"]

                    st.markdown(f"<h3 style='color:#1DB954;'>{titulo}</h3>", unsafe_allow_html=True)
                    col1, col2 = st.columns([1,3])
                    with col1:
                        st.image(imagen, width=120)
                    with col2:
                        st.write(f"🎤 Artista: **{artista}**")
                        st.write(f"💿 Álbum: **{album}**")
                        if preview:
                            st.audio(preview)
                    st.markdown("<hr>", unsafe_allow_html=True)
            else:
                st.warning("⚠️ No se encontraron resultados.")
        else:
            st.error("❌ Error al conectar con Deezer.")
