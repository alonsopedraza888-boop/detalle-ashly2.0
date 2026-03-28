import streamlit as st
import time

# Configuración de la página con colores Turquesa y Plata
st.set_page_config(page_title="Para una modelo especial", page_icon="💎")

# Aplicar estilo Turquesa/Plata con CSS personalizado
# Usamos Turquesa (#00C7C7) y Plata/Gris claro (#E0E0E0)
st.markdown("""
    <style>
    /* Fondo principal: Gris muy claro (Plata) */
    .stApp {
        background-color: #E0E0E0;
        color: #333333; /* Texto oscuro para que se lea bien */
    }
    
    /* Botones: Turquesa */
    .stButton>button {
        background-color: #00C7C7;
        color: white;
        border-radius: 20px;
        border: 2px solid #009999;
        width: 100%;
        font-weight: bold;
    }
    
    /* Botones al pasar el mouse: Turquesa más oscuro */
    .stButton>button:hover {
        background-color: #00A3A3;
        border: 2px solid #00C7C7;
    }
    
    /* Encabezados y textos */
    h1, h2, h3, p {
        color: #008080 !important; /* Turquesa oscuro para contraste */
    }
    </style>
    """, unsafe_allow_html=True)

# --- LÓGICA DE LAS DIAPOSITIVAS ---

if 'paso_ashly' not in st.session_state:
    st.session_state.paso_ashly = 1

# DIAPOSITIVA 1: Bienvenida
if st.session_state.paso_ashly == 1:
    st.title("💎 Un mensaje para ti...")
    st.subheader("Hola Ashly, ¿cómo estás aparte de guapa? 😊")
    
    if st.button("Siguiente"):
        st.session_state.paso_ashly = 2
        st.rerun()

# DIAPOSITIVA 2: La pregunta de modelo
elif st.session_state.paso_ashly == 2:
    st.title("📸 Una duda...")
    st.subheader("¿A ti te gustaría ser modelo?")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Sí"):
            st.session_state.paso_ashly = 3
            st.rerun()
    with col2:
        if st.button("No"):
            st.warning("⚠️ ¿Segura? Yo creo que tienes todo para serlo...")

# DIAPOSITIVA 3: La propuesta de flores
elif st.session_state.paso_ashly == 3:
    st.title("💖 Lo sabía...")
    st.subheader("Yo sé que serías la más guapa de todas...")
    st.write("Pero... me gustaría que modeles para mí unas flores. 💐")
    st.subheader("¿Aceptarías?")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Sí"):
            st.session_state.paso_ashly = 4
            st.rerun()
    with col2:
        if st.button("No"):
            st.error("🚨 ¿Segura? Piénsalo bien, sería un detalle muy bonito.")

# DIAPOSITIVA 4: El final (con globos)
elif st.session_state.paso_ashly == 4:
    st.balloons() # ¡Globos de celebración!
    st.title("❤️ ¡Gracias por esto!")
    st.subheader("Recuerda que siempre me vas a gustar como modelo o sin serlo...")
    st.write("Ya duérmete y no te hagas pis. 😂💤")
    
    if st.button("Ver otra vez"):
        st.session_state.paso_ashly = 1
        st.rerun()