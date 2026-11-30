from src.chains import build_chain
from src.retriever import get_retriever
from src.vectorstore import load_vectorstore

retriever = get_retriever(load_vectorstore())
chain = build_chain(retriever)

print(chain.invoke("What is this video about?"))
print()
print(chain.invoke("How does the interviewer prepare for an interview?"))
print()
print(chain.invoke("What is the recipe for pasta?"))   # not in the video