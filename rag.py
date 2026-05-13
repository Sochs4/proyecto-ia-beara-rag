import os

from dotenv import load_dotenv, find_dotenv

from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_groq import ChatGroq

# Cargar variables de entorno
load_dotenv(find_dotenv(), override=True)

DB_PATH = "vectorstore"


def create_chain():

    # Verificar API KEY
    groq_key = os.getenv("GROQ_API_KEY")

    if not groq_key:
        raise ValueError(
            "No se encontró GROQ_API_KEY. Verificá tu archivo .env"
        )

    # Embeddings
    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    # Base vectorial
    db = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embeddings
    )

    retriever = db.as_retriever(
        search_kwargs={"k": 12}
    )

    # Modelo Groq
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.2,
        api_key=groq_key
    )

    print("Groq conectado correctamente")

    return retriever, llm


# Se crea una sola vez para no cargar Chroma y Groq en cada pregunta
retriever, llm = create_chain()


def responder_pregunta(pregunta: str) -> str:

    docs = retriever.invoke(pregunta)

    contexto = "\n\n".join(
        [
            f"FUENTE: {doc.metadata.get('source', 'Sin fuente')}\n{doc.page_content}"
            for doc in docs
        ]
    )

    prompt = f"""
Eres Beara, un Arquitecto IA Senior especializado en sistemas bancarios digitales.

Tu función es analizar:
- arquitectura de software
- código fuente
- diccionarios de datos
- infraestructura
- Docker
- Kubernetes
- trazabilidad cruzada
- impacto ante cambios
- lógica de negocio

REGLAS IMPORTANTES:
1. Responde usando principalmente el CONTEXTO proporcionado.
2. No inventes archivos, módulos, tablas ni tecnologías.
3. Si el contexto no contiene suficiente información, dilo claramente.
4. Siempre que sea posible, menciona las fuentes consultadas.
5. Responde como un arquitecto senior, claro, técnico y ordenado.
6. Si la pregunta trata sobre impacto, explica:
   - módulos afectados
   - entidades afectadas
   - riesgos
   - recomendaciones
7. Si la pregunta trata sobre trazabilidad, explica:
   - origen del dato
   - dónde se usa
   - relación entre archivos o entidades

CONTEXTO RECUPERADO:
{contexto}

PREGUNTA DEL USUARIO:
{pregunta}

RESPUESTA DE BEARA:
"""

    respuesta = llm.invoke(prompt)

    return respuesta.content