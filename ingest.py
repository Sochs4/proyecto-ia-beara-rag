import os
import pandas as pd
from langchain_core.documents import Document
from langchain_community.document_loaders import TextLoader, PyPDFLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings
from dotenv import load_dotenv

load_dotenv()

DATA_PATH = "data"
DB_PATH = "vectorstore"

def load_documents():
    documents = []

    loader = DirectoryLoader(DATA_PATH, glob="**/*.txt", loader_cls=TextLoader)
    documents.extend(loader.load())

    cs_loader = DirectoryLoader(DATA_PATH, glob="**/*.cs", loader_cls=TextLoader)
    documents.extend(cs_loader.load())

    md_loader = DirectoryLoader(DATA_PATH, glob="**/*.md", loader_cls=TextLoader)
    documents.extend(md_loader.load())

    xml_loader = DirectoryLoader(DATA_PATH, glob="**/*.xml", loader_cls=TextLoader)
    documents.extend(xml_loader.load())

    drawio_loader = DirectoryLoader(DATA_PATH, glob="**/*.drawio", loader_cls=TextLoader)
    documents.extend(drawio_loader.load())

    pdf_loader = DirectoryLoader(DATA_PATH, glob="**/*.pdf", loader_cls=PyPDFLoader)
    documents.extend(pdf_loader.load())

    excel_path = "data/diccionario/diccionario_datos.xlsx"

    if os.path.exists(excel_path):
        df = pd.read_excel(excel_path)

        for _, row in df.iterrows():
            content = f"""
            Tabla: {row['Tabla']}
            Campo: {row['Campo']}
            Tipo: {row['Tipo']}
            Descripción: {row['Descripción']}
            """

            documents.append(
                Document(
                    page_content=content,
                    metadata={
                        "source": "diccionario_datos.xlsx",
                        "tipo": "excel"
                    }
                )
            )

    return documents

def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    return splitter.split_documents(documents)

def create_vectorstore(chunks):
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