from src.prompts import qa_prompt
from src.retriever import get_retriever
from src.vectorstore import load_vectorstore

retriever = get_retriever(load_vectorstore())

question = "How does the interviewer prepare for an interview?"   # change to your own
docs = retriever.invoke(question)
context = "\n\n".join(doc.page_content for doc in docs)

messages = qa_prompt.format_messages(context=context, question=question)

for message in messages:
    print(f"=== {message.type.upper()} ===")
    print(message.content[:800])
    print()