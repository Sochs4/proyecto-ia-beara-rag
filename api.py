from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import time

from rag import create_chain

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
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
    query = request.pregunta
    inicio = time.time()

    docs = retriever.invoke(query)[:12]

    context = "\n\n".join([
        doc.page_content[:1200]
        for doc in docs
    ])

    prompt = f"""
Eres Beara, un Arquitecto de Software Senior virtual.

Usa SOLO el contexto proporcionado.
No inventes información.
Responde claro, técnico y profesional.

Contexto:
{context}

Pregunta:
{query}

Respuesta:
"""

    response = llm.invoke(prompt)

    fuentes = "\n".join([
        f"📄 {doc.metadata.get('source', 'sin fuente')}"
        for doc in docs
    ])

    tiempo = round(time.time() - inicio, 2)

    return {
        "respuesta": f"""{response.content}

---

🔎 Fuentes:
{fuentes}

⏱️ {tiempo} segundos"""
    }