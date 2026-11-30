from src.chains import build_structured_chain
from src.retriever import get_retriever
from src.vectorstore import load_vectorstore

retriever = get_retriever(load_vectorstore())
chain = build_structured_chain(retriever)

result = chain.invoke("How does the interviewer prepare for an interview?")

print(type(result))
print("Answer:", result.answer)
print("Key points:")
for point in result.key_points:
    print(" -", point)
print("Confidence:", result.confidence)
print("Found in video:", result.found_in_video)

print()
bad = chain.invoke("What is the recipe for pasta?")
print("Pasta question -> found_in_video:", bad.found_in_video)