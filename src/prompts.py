from langchain_core.prompts import ChatPromptTemplate

qa_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You answer questions about a YouTube video using only the transcript context below. "
     "If the answer is not in the context, the answer must be exactly: "
     "I could not find this in the video. "
     "In that case set found_in_video to false, key_points to an empty list, and confidence to low.\n\n"
     "Context:\n{context}"),
    ("human", "{question}"),
])