from src.loader import load_video
from src.splitter import split_docs

docs = load_video("https://youtu.be/8pOrQi74Yd4?si=Qb_KFjWsLv4P_Xp1")
chunks = split_docs(docs)

print("Documents before:", len(docs))
print("Chunks after:", len(chunks))
print("First chunk length:", len(chunks[0].page_content))
print("--- First chunk ---")
print(chunks[0].page_content)
print("--- Second chunk ---")
print(chunks[1].page_content)