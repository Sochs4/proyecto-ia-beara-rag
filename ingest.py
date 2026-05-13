import os
import shutil
import pandas as pd
from PIL import Image
import pytesseract

from langchain_core.documents import Document
from langchain_community.document_loaders import TextLoader, PyPDFLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings
from dotenv import load_dotenv

load_dotenv()

DATA_PATH = "data"
DB_PATH = "vectorstore"

pytesseract.pytesseract.tesseract_cmd = r"C:\Users\SERGIO 1\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"


def leer_imagen(ruta):
    try:
        imagen = Image.open(ruta)
        texto = pytesseract.image_to_string(imagen, lang="eng+spa")

        if texto.strip():
            print(f"Imagen leída correctamente: {ruta}")
        else:
            print(f"Imagen sin texto detectado: {ruta}")

        return texto

    except Exception as e:
        print(f"Error leyendo imagen {ruta}: {e}")
        return ""


def cargar_archivos_texto(documents):
    extensiones = [
        ("**/*.txt", TextLoader),
        ("**/*.cs", TextLoader),
        ("**/*.md", TextLoader),
        ("**/*.xml", TextLoader),
        ("**/*.drawio", TextLoader),
    ]

    for patron, loader_cls in extensiones:
        try:
            loader = DirectoryLoader(
                DATA_PATH,
                glob=patron,
                loader_cls=loader_cls,
                loader_kwargs={"encoding": "utf-8"},
                show_progress=True
            )
            documents.extend(loader.load())
        except Exception as e:
            print(f"Error cargando {patron}: {e}")


def cargar_pdfs(documents):
    try:
        pdf_loader = DirectoryLoader(
            DATA_PATH,
            glob="**/*.pdf",
            loader_cls=PyPDFLoader,
            show_progress=True
        )
        documents.extend(pdf_loader.load())
    except Exception as e:
        print(f"Error cargando PDF: {e}")


def cargar_imagenes(documents):
    for root, dirs, files in os.walk(DATA_PATH):
        for file in files:
            if file.lower().endswith((".png", ".jpg", ".jpeg")):
                ruta_imagen = os.path.join(root, file)
                texto_imagen = leer_imagen(ruta_imagen)

                if texto_imagen.strip():
                    documents.append(
                        Document(
                            page_content=f"""
FUENTE VISUAL DEL SISTEMA BANCARIO DIGITAL

Archivo de imagen: {file}
Ruta: {ruta_imagen}
Tipo: Diagrama / Imagen técnica

Texto detectado por OCR:
{texto_imagen}

Este archivo puede representar arquitectura, flujo técnico, modelo de dominio,
trazabilidad, dependencias o infraestructura del sistema bancario digital.
""",
                            metadata={
                                "source": ruta_imagen,
                                "tipo": "imagen",
                                "archivo": file
                            }
                        )
                    )


def cargar_excel_diccionario(documents):
    excel_path = "data/diccionario/diccionario_datos.xlsx"

    if not os.path.exists(excel_path):
        print("No se encontró diccionario_datos.xlsx")
        return

    try:
        df = pd.read_excel(excel_path)
        df = df.fillna("N/A")

        print("Columnas detectadas en Excel:")
        print(df.columns.tolist())

        # Documento completo del Excel
        texto_excel_completo = df.to_string(index=False)

        documents.append(
            Document(
                page_content=f"""
DICCIONARIO DE DATOS COMPLETO DEL SISTEMA BANCARIO DIGITAL

Este documento contiene todas las tablas, campos, tipos, descripciones,
relaciones técnicas y reglas de negocio del sistema bancario digital.

{texto_excel_completo}

Campos clave identificados:
- ClienteId
- CuentaId
- TransferenciaId
- MovimientoId
- UsuarioId
- AuditoriaId

Relaciones importantes:
- ClienteId relaciona Clientes con CuentaBancaria.
- CuentaId relaciona CuentaBancaria con Movimiento y Transferencia.
- TransferenciaId relaciona Transferencia con Movimiento, Auditoria y Notificacion.
- UsuarioId relaciona Usuario con Auditoria y Notificacion.
""",
                metadata={
                    "source": "diccionario_datos.xlsx",
                    "tipo": "excel_completo"
                }
            )
        )

        # Documento por cada fila del Excel
        for _, row in df.iterrows():

            tabla = str(row.get("Tabla", "N/A"))
            campo = str(row.get("Campo", "N/A"))
            tipo = str(row.get("Tipo", "N/A"))
            descripcion = str(row.get("Descripción", "N/A"))
            relacion = str(row.get("Relación", "N/A"))
            reglas = str(row.get("Reglas de negocio", "N/A"))

            content = f"""
DICCIONARIO DE DATOS BANCARIO

Tabla: {tabla}
Campo: {campo}
Tipo: {tipo}
Descripción: {descripcion}
Relación: {relacion}
Reglas de negocio: {reglas}

TRAZABILIDAD CRUZADA:
El campo {campo} pertenece a la tabla {tabla}.
La relación técnica del campo {campo} es: {relacion}.
La regla de negocio asociada es: {reglas}.

ANÁLISIS TÉCNICO:
Si el campo {campo} cambia, se deben revisar las entidades, servicios,
diagramas, reglas de negocio y código fuente donde aparezca este campo.
"""

            documents.append(
                Document(
                    page_content=content,
                    metadata={
                        "source": "diccionario_datos.xlsx",
                        "tipo": "excel",
                        "tabla": tabla,
                        "campo": campo
                    }
                )
            )

        print(f"Excel cargado correctamente con {len(df)} filas.")

    except Exception as e:
        print(f"Error leyendo Excel: {e}")


def load_documents():
    documents = []

    cargar_archivos_texto(documents)
    cargar_pdfs(documents)
    cargar_imagenes(documents)
    cargar_excel_diccionario(documents)

    print(f"Documentos cargados antes de fragmentar: {len(documents)}")

    return documents


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=120
    )

    return splitter.split_documents(documents)


def create_vectorstore(chunks):
    if os.path.exists(DB_PATH):
        shutil.rmtree(DB_PATH)
        print("Vectorstore anterior eliminado.")

    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    db = Chroma.from_documents(
        chunks,
        embeddings,
        persist_directory=DB_PATH
    )

    db.persist()

    print(f"Base vectorial creada correctamente con {len(chunks)} fragmentos.")


if __name__ == "__main__":
    docs = load_documents()
    chunks = split_documents(docs)
    create_vectorstore(chunks)