import streamlit as st
import time
from rag import create_chain

st.set_page_config(
    page_title="Beara",
    page_icon="🐻",
    layout="centered"
)

st.markdown("""
<style>
.main {
    background-color: #f7f3ee;
}

.block-container {
    padding-top: 2rem;
    max-width: 950px;
}

.header-card {
    background: white;
    padding: 25px;
    border-radius: 25px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.08);
    margin-bottom: 25px;
}

.title {
    font-size: 50px;
    font-weight: 800;
    color: #3b2416;
    margin-bottom: 0;
}

.subtitle {
    font-size: 17px;
    color: #7a6a5f;
}

.chat-card {
    background: white;
    padding: 25px;
    border-radius: 25px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.08);
}

.stButton button {
    background-color: #5b341f;
    color: white;
    border-radius: 12px;
    padding: 10px 25px;
    border: none;
    font-weight: bold;
}

.stButton button:hover {
    background-color: #7a472b;
    color: white;
}
</style>
""", unsafe_allow_html=True)

retriever, llm = create_chain()

if "historial" not in st.session_state:
    st.session_state.historial = []

st.markdown('<div class="header-card">', unsafe_allow_html=True)

col1, col2 = st.columns([1, 4])

with col1:
    st.image("assets/beara_logo.png", width=130)

with col2:
    st.markdown('<p class="title">Beara</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="subtitle">Sistema Inteligente de Trazabilidad de Software</p>',
        unsafe_allow_html=True
    )

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="chat-card">', unsafe_allow_html=True)

st.subheader("Consulta técnica")

query = st.text_input(
    "Escribe tu pregunta:",
    placeholder="Ejemplo: ¿En qué tablas aparece EmpleadoId?"
)

boton = st.button("Preguntar")

if st.button("Limpiar conversación"):
    st.session_state.historial = []
    st.success("Conversación limpiada.")

if boton and query:
    inicio = time.time()

    with st.spinner("Analizando documentos y generando respuesta..."):
        docs = retriever.invoke(query)

        docs = sorted(
    docs,
    key=lambda x:
        0 if "arquitectura" in x.metadata.get("source", "").lower()
        else 1 if x.metadata.get("tipo") == "excel"
        else 2
)
        context = "\n\n".join([
            
                f"FUENTE: {doc.metadata.get('source', 'sin fuente')}\n{doc.page_content}"
                for doc in docs
            ]
        )

        prompt = f"""
Eres Beara, un asistente de arquitectura y trazabilidad de software.

Usa SOLO la información del contexto.
No menciones KOA ni otro sistema que no sea Beara.
No inventes archivos, tablas, tecnologías ni significados.
Si algo no aparece en el contexto, di que no está definido.

Contexto encontrado:
{context}

Pregunta actual:
{query}

Responde claro y directo.
"""




        response = llm.invoke(prompt)

    fin = time.time()
    tiempo = round(fin - inicio, 2)

    st.success(f"Respuesta generada en {tiempo} segundos")

    st.markdown("### Respuesta")
    st.write(response.content)

    st.session_state.historial.append({
        "pregunta": query,
        "respuesta": response.content
    })

    st.markdown("### Fuentes consultadas")
    for doc in docs:
        st.json(doc.metadata)

st.markdown('</div>', unsafe_allow_html=True)