from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import time

from rag import create_chain

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # para desarrollo local
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

retriever, llm = create_chain()

class PreguntaRequest(BaseModel):
    pregunta: str

@app.get("/")
def inicio():
    return {"mensaje": "API de Beara funcionando"}

@app.post("/preguntar")
def preguntar(request: PreguntaRequest):
    inicio = time.time()

    query = request.pregunta

    docs = retriever.invoke(query)[:12]

    context = "\n\n".join([
        doc.page_content[:1200]
        for doc in docs
    ])

    prompt = f"""
Eres Beara, un Arquitecto de Software Senior virtual.

Tu objetivo es ayudar a analizar sistemas de software usando RAG.

REGLAS IMPORTANTES:
- Usa SOLO el contexto proporcionado.
- NO inventes información.
- Prioriza el contexto cargado sobre tu conocimiento general.
- Explica de forma profesional y técnica.

- Cuando hables de impacto menciona:
    - módulos afectados
    - entidades afectadas
    - archivos afectados
    - reglas de negocio relacionadas

- Cuando el usuario pregunte por campos como ClienteId, CuentaId, TransferenciaId, UsuarioId o MovimientoId:
    - analiza el diccionario de datos
    - analiza el código fuente
    - busca relaciones técnicas
    - menciona archivos relacionados
    - menciona entidades relacionadas
    - explica la trazabilidad cruzada
    - explica dependencias entre módulos

Contexto:
{context}

Pregunta:
{query}

Respuesta:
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

    return {"respuesta": respuesta_final}