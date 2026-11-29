from src.retriever import get_retriever
from src.vectorstore import load_vectorstore

vectorstore = load_vectorstore()
retriever = get_retriever(vectorstore)

question = "How does the interviewer prepare for an interview?"   # change to your own
docs = retriever.invoke(question)

print("Chunks retrieved:", len(docs))
for i, doc in enumerate(docs, 1):
    print(f"--- Chunk {i} ---")
    print(doc.page_content[:300])