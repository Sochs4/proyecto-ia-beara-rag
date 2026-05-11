# Diagrama de Arquitectura Beara

```mermaid
flowchart TD
A[Usuario] --> B[Interfaz Streamlit]
B --> C[Beara - Motor RAG]
C --> D[ChromaDB Vector Store]
D --> E[Documentos PDF]
D --> F[Diccionario Excel]
D --> G[Codigo Fuente .cs]
D --> H[Diagramas Draw.io]
C --> I[Ollama - Llama 3]
I --> C
C --> J[Respuesta I nteligente]
J --> B 
```