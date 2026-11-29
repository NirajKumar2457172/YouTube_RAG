from src.loader import load_video
from src.splitter import split_docs
from src.vectorstore import create_vectorstore

docs = load_video("https://youtu.be/8pOrQi74Yd4?si=Qb_KFjWsLv4P_Xp1")
chunks = split_docs(docs)
vectorstore = create_vectorstore(chunks)

question = "What is this video about?"   # change this to anything from your video
results = vectorstore.similarity_search(question, k=3)

for i, doc in enumerate(results, 1):
    print(f"--- Result {i} ---")
    print(doc.page_content[:300])