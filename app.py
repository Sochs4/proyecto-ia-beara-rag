import streamlit as st
import time
from rag import create_chain
from streamlit_chat import message

# =========================
# CONFIG
# =========================

st.set_page_config(
    page_title="Beara",
    page_icon="🐻",
    layout="wide"
)

# =========================
# CSS
# =========================

st.markdown("""
<style>

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

.stApp {
    background:
    linear-gradient(
        180deg,
        #003f88 0px,
        #005bbb 75px,
        #eef7ff 76px,
        #ffffff 100%
    );
}

.block-container {
    padding-top: 1.2rem;
    max-width: 1450px;
}

/* HEADER */

.header-card {
    background: linear-gradient(135deg, #ffffff, #eef8ff);
    padding: 24px 32px;
    border-radius: 28px;
    box-shadow: 0 10px 35px rgba(0,65,140,0.18);
    border: 2px solid #cde9ff;
    margin-bottom: 25px;
}

.title {
    font-size: 60px;
    font-weight: 900;
    color: #003f88;
    margin: 0;
    line-height: 1;
}

.subtitle {
    font-size: 22px;
    color: #005bbb;
    margin-top: 8px;
}

/* CHAT */

.chat-container {
    background: linear-gradient(180deg, #ffffff, #f8fcff);
    border-radius: 28px;
    padding: 28px;
    border: 2px solid #d9efff;
    box-shadow: 0 10px 35px rgba(0,65,140,0.10);
    min-height: 450px;
}

/* INPUT */

.stChatInput textarea {
    border: 2px solid #0077e6 !important;
    border-radius: 20px !important;
    background: #f8fcff !important;
}

/* BOTON */

.stButton button {
    background: linear-gradient(135deg, #005bbb, #003f88);
    color: white;
    border-radius: 16px;
    border: none;
    font-weight: bold;
    padding: 12px 24px;
}

.stButton button:hover {
    background: linear-gradient(135deg, #0077e6, #004ca8);
    color: white;
}

</style>
""", unsafe_allow_html=True)

# =========================
# IA
# =========================

retriever, llm = create_chain()

if "historial" not in st.session_state:
    st.session_state.historial = []

# =========================
# HEADER
# =========================

st.markdown('<div class="header-card">', unsafe_allow_html=True)

col_logo, col_texto = st.columns([1, 7])

with col_logo:
    st.image("assets/beara_logo.jpeg", width=180)

with col_texto:
    st.markdown(
        '<p class="title">Beara</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Sistema Inteligente de Trazabilidad de Software</p>',
        unsafe_allow_html=True
    )

st.markdown('</div>', unsafe_allow_html=True)

# =========================
# CHAT
# =========================

st.markdown('<div class="chat-container">', unsafe_allow_html=True)

for i, chat in enumerate(st.session_state.historial):

    message(
        chat["pregunta"],
        is_user=True,
        key=f"user_{i}"
    )

    message(
        chat["respuesta"],
        key=f"bot_{i}"
    )

query = st.chat_input(
    "Pregúntale a Beara..."
)

# =========================
# RESPUESTA
# =========================

if query:

    inicio = time.time()

    with st.spinner("Beara está pensando..."):

        # SOLO 4 documentos = MÁS RÁPIDO
        docs = retriever.invoke(query)[:4]

        # CONTEXTO MÁS PEQUEÑO
        context = "\n\n".join([
            doc.page_content[:1200]
            for doc in docs
        ])

        historial_texto = "\n".join([
            f"Usuario: {h['pregunta']}\nBeara: {h['respuesta']}"
            for h in st.session_state.historial[-2:]
        ])

        # PROMPT MÁS SIMPLE = MÁS VELOCIDAD
        prompt = f"""
Eres Beara.

Usa SOLO el contexto.
No inventes información.

Historial:
{historial_texto}

Contexto:
{context}

Pregunta:
{query}

Responde corto, claro y profesional.
"""

        response = llm.invoke(prompt)

    fin = time.time()

    tiempo = round(fin - inicio, 2)

    fuentes = "\n".join([
        f"📄 {doc.metadata.get('source', 'sin fuente')}"
        for doc in docs
    ])

    respuesta_final = f"""
{response.content}

---

🔎 Fuentes:
{fuentes}

⏱️ {tiempo} segundos
"""

    st.session_state.historial.append({
        "pregunta": query,
        "respuesta": respuesta_final
    })

    st.rerun()

# =========================
# LIMPIAR
# =========================

if st.button("🗑️ Limpiar conversación"):
    st.session_state.historial = []
    st.rerun()

st.markdown('</div>', unsafe_allow_html=True)