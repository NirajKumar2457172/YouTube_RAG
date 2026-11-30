from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from src.llm import get_llm
from src.prompts import qa_prompt
from src.schemas import VideoAnswer
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


def build_chain(retriever):
    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | qa_prompt
        | get_llm()
        | StrOutputParser()
    )
    return chain
def build_structured_chain(retriever):
    llm = get_llm().with_structured_output(VideoAnswer)
    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | qa_prompt
        | llm
    )
    return chain