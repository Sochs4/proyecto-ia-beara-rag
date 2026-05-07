# Componentes extraídos del XML Draw.io - Arquitectura Beara

El archivo arquitectura_beara.xml representa el diagrama de arquitectura del sistema Beara.

Componentes identificados:
- Usuario
- Interfaz Streamlit
- Motor RAG Beara
- ChromaDB Vector Store
- Ollama / Llama 3
- Repositorio Git / Código Fuente
- Diccionario de Datos Excel
- Documentación Técnica PDF / Markdown
- Diagramas Draw.io / Mermaid
- Archivos de Infraestructura Docker
- Respuesta con Fuentes

Relaciones principales:
- Usuario se comunica con Interfaz Streamlit.
- Interfaz Streamlit envía preguntas al Motor RAG Beara.
- Motor RAG Beara consulta ChromaDB Vector Store.
- ChromaDB contiene información de código fuente, Excel, documentación, diagramas e infraestructura.
- Motor RAG Beara envía el contexto recuperado a Ollama / Llama 3.
- Ollama / Llama 3 genera una respuesta.
- La respuesta vuelve al Motor RAG Beara.
- Beara muestra una respuesta con fuentes en la Interfaz Streamlit.