import streamlit as st

# -------------------- Configuración general --------------------
st.set_page_config(
    page_title="Encuesta sobre estilo de vida",
    page_icon="📋",
    layout="centered"
)

# --------- Configuración editable ----------
TITULO_ENCUESTA = "Encuesta sobre estilo de vida"
SUBTITULO_ENCUESTA = (
    "Esta breve encuesta nos ayuda a entender mejor algunos hábitos cotidianos. "
    "Son solo unas pocas preguntas."
)

TITULO_REVEAL = "✨ Sorpresa ✨"
MENSAJE_REVEAL = """
Te ganaste una cena conmigo el miercoles en Kansas. Feliz cumple, te amo💕  
"""

DIA_REGALE = "miércoles"

# ------- Paths a fotos (PLACEHOLDERS) -------
# Podés cambiarlos por las fotos reales que te dé el cliente.
FOTO_RESTAURANTE_PATH = "fotos/restaurante.jpg"  # dejar así o comentar si no hay foto
FOTO_PAREJA_PATH = "fotos/pareja.jpg"            # dejar así o comentar si no hay foto


# -------------------- Estado de sesión --------------------
if "current_step" not in st.session_state:
    st.session_state.current_step = 1  # 1 a 5

if "mostrar_regalo" not in st.session_state:
    st.session_state.mostrar_regalo = False

if "warning_no_si" not in st.session_state:
    st.session_state.warning_no_si = False


# -------------------- Callbacks --------------------
def avanzar_a_paso(paso_minimo: int):
    if st.session_state.current_step < paso_minimo:
        st.session_state.current_step = paso_minimo

def on_q1_change(): avanzar_a_paso(2)
def on_q2_change(): avanzar_a_paso(3)
def on_q3_change(): avanzar_a_paso(4)
def on_q4_change(): avanzar_a_paso(5)

def on_q5_change():
    st.session_state.current_step = 5
    respuesta = st.session_state.q_miercoles
    if respuesta == "Sí":
        st.session_state.mostrar_regalo = True
        st.session_state.warning_no_si = False
    else:
        st.session_state.mostrar_regalo = False
        st.session_state.warning_no_si = True


# -------------------- Estilos --------------------
st.markdown(
    """
    <style>
    .encuesta-container {
        max-width: 700px;
        margin: 0 auto;
        padding: 16px 24px 40px 24px;
        background: #ffffff;
        border-radius: 16px;
        border: 1px solid #e5e5e5;
        box-shadow: 0 2px 10px rgba(0,0,0,0.03);
    }
    .pregunta-titulo {
        font-weight: 600;
        margin-top: 12px;
        margin-bottom: 4px;
        font-size: 16px;
    }
    .big-reveal {
        padding: 24px 28px;
        border-radius: 18px;
        border: 2px solid #ff4b4b;
        background: #fff0f0;
        font-size: 22px;
        font-weight: 700;
        text-align: center;
        line-height: 1.4;
        color: #7A0000;
        margin-top: 12px;
    }
    .reveal-title {
        font-size: 26px;
        font-weight: 800;
        text-align: center;
        margin-bottom: 6px;
        color: #ff4b4b;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------- Contenido principal --------------------

st.title(TITULO_ENCUESTA)
st.write(SUBTITULO_ENCUESTA)

st.markdown('<div class="encuesta-container">', unsafe_allow_html=True)

# Paso 1
if st.session_state.current_step == 1:
    st.markdown("### Sección 1 · Rutinas diarias")
    st.markdown(
        '<div class="pregunta-titulo">1. ¿Cómo describirías tu nivel de actividad física?</div>',
        unsafe_allow_html=True
    )
    st.radio(
        label="",
        options=[
            "Sedentario/a (poco movimiento diario)",
            "Activo/a moderado/a",
            "Muy activo/a"
        ],
        key="q_actividad",
        index=None,
        on_change=on_q1_change
    )

# Paso 2
elif st.session_state.current_step == 2:
    st.markdown("### Sección 1 · Rutinas diarias")
    st.markdown(
        '<div class="pregunta-titulo">2. ¿Cuántas horas dormís, en promedio, por noche?</div>',
        unsafe_allow_html=True
    )
    st.radio(
        label="",
        options=[
            "Menos de 6 horas",
            "Entre 6 y 8 horas",
            "Más de 8 horas"
        ],
        key="q_sueno",
        index=None,
        on_change=on_q2_change
    )

# Paso 3
elif st.session_state.current_step == 3:
    st.markdown("### Sección 1 · Rutinas diarias")
    st.markdown(
        '<div class="pregunta-titulo">3. ¿Qué medio de transporte usás con más frecuencia?</div>',
        unsafe_allow_html=True
    )
    st.radio(
        label="",
        options=[
            "Transporte público",
            "Auto / moto",
            "Bicicleta / caminando",
            "Trabajo remoto (casi no me muevo)"
        ],
        key="q_transporte",
        index=None,
        on_change=on_q3_change
    )

# Paso 4
elif st.session_state.current_step == 4:
    st.markdown("### Sección 2 · Hábitos de ocio")
    st.markdown(
        '<div class="pregunta-titulo">4. ¿Cuántas veces por semana salís a comer?</div>',
        unsafe_allow_html=True
    )
    st.radio(
        label="",
        options=[
            "Casi nunca",
            "1 vez por semana",
            "2–3 veces por semana",
            "Más de 3 veces por semana"
        ],
        key="q_salidas_comer",
        index=None,
        on_change=on_q4_change
    )

# Paso 5 (trampa)
elif st.session_state.current_step == 5:
    st.markdown("### Pregunta final")
    st.markdown(
        '<div class="pregunta-titulo">5. Y para terminar, una pregunta puntual...</div>',
        unsafe_allow_html=True
    )
    st.radio(
        label=f"¿Te gustaría salir a comer el {DIA_REGALE}?",
        options=["Sí", "No entendi", "Prefiero otro día"],
        key="q_miercoles",
        index=None,
        on_change=on_q5_change
    )

    if st.session_state.warning_no_si:
        st.warning("boluda pone que si")

# -------------------- Reveal --------------------
if st.session_state.mostrar_regalo:
    st.balloons()
    st.markdown("---")
    st.markdown(f'<div class="reveal-title">{TITULO_REVEAL}</div>', unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="big-reveal">
        {MENSAJE_REVEAL}
        
        """,
        unsafe_allow_html=True
    )

    # ----------- FOTO DEL RESTAURANTE (opcional) -----------
    try:
        st.image(FOTO_RESTAURANTE_PATH, caption="Lugar de la cena 🍽️", use_container_width=True, width=150)
    except:
        pass

    # ----------- FOTO DE LA PAREJA (opcional) -----------
    try:
        st.image(FOTO_PAREJA_PATH, caption="Ustedes 💕", use_container_width=True, width=150)
    except:
        pass

#st.markdown('</div>', unsafe_allow_html=True)
