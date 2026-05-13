# Tecnologías utilizadas por Beara

Beara es un sistema de Generación Aumentada por Recuperación (RAG) desarrollado para actuar como un Arquitecto de Software Senior virtual.

## Lenguaje principal

Beara está desarrollado en Python.

## Interfaz de usuario

Beara utiliza Streamlit como interfaz web para el chat inteligente.

## Motor RAG

Beara utiliza LangChain para orquestar el flujo RAG, incluyendo recuperación de documentos, generación de respuestas y conexión con modelos de lenguaje.

## Modelo de lenguaje

Beara utiliza Groq como proveedor cloud de inferencia rápida.

El modelo configurado es llama-3.3-70b-versatile.

## Embeddings

Beara utiliza Ollama Embeddings con el modelo nomic-embed-text para convertir documentos en vectores.

## Base vectorial

Beara utiliza ChromaDB como base de datos vectorial local.

## Procesamiento de archivos

Beara procesa archivos TXT, CS, MD, XML, DRAWIO, PDF, XLSX e imágenes PNG/JPG/JPEG.

## OCR

Beara utiliza Tesseract OCR mediante pytesseract para extraer texto de imágenes y diagramas.

## Variables de entorno

Beara utiliza un archivo .env para proteger la variable GROQ_API_KEY.

## Infraestructura

Beara puede ejecutarse con Docker, docker-compose y Kubernetes.

## Memoria conversacional

Beara utiliza session_state de Streamlit para mantener historial de conversación.

## Fuentes consultadas

Beara muestra las fuentes recuperadas desde los metadatos de los documentos indexados.

## Tiempo de respuesta

Beara calcula el tiempo de respuesta usando el módulo time de Python.