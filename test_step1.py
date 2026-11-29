from src.loader import load_video

docs = load_video("https://youtu.be/8pOrQi74Yd4?si=Qb_KFjWsLv4P_Xp1")
print("Number of documents:", len(docs))
print("Characters:", len(docs[0].page_content))
print(docs[0].page_content[:300])