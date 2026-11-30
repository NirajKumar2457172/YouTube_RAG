from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


def get_embeddings():
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")


def create_vectorstore(chunks):
    return Chroma.from_documents(chunks, get_embeddings(), persist_directory="chroma_db")


def load_vectorstore():
    return Chroma(embedding_function=get_embeddings(), persist_directory="chroma_db")

def create_memory_vectorstore(chunks):
    return Chroma.from_documents(chunks, get_embeddings())