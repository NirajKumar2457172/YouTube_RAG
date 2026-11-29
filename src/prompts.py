from langchain_core.prompts import ChatPromptTemplate

qa_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You answer questions about a YouTube video using only the transcript context below. "
     "If the answer is not in the context, say: I could not find this in the video.\n\n"
     "Context:\n{context}"),
    ("human", "{question}"),
])