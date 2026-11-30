import streamlit as st

from src.agent import run_agent
from src.chains import build_structured_chain
from src.loader import load_video
from src.retriever import get_retriever
from src.splitter import split_docs
from src.tools import build_tools
from src.vectorstore import create_memory_vectorstore

st.set_page_config(page_title="YouTube RAG", page_icon="🎬")
st.title("🎬 Chat with a YouTube video")

# ---- Step 1: process the video ----
url = st.text_input("YouTube URL")

if st.button("Process video"):
    try:
        with st.spinner("Loading, splitting and embedding..."):
            docs = load_video(url)
            chunks = split_docs(docs)
            st.session_state.vectorstore = create_memory_vectorstore(chunks)
            st.session_state.video_id = docs[0].metadata["video_id"]
        st.success(f"Done! The video was split into {len(chunks)} chunks.")
    except Exception as e:
        st.error(f"Could not process this video: {e}")

# ---- Step 2: ask questions ----
if "vectorstore" in st.session_state:
    video_id = st.session_state.video_id
    st.video(f"https://youtu.be/{video_id}")

    mode = st.radio("Answer mode", ["Structured answer", "Agent with tools"])
    question = st.text_input("Ask a question about the video")

    if st.button("Ask") and question:
        try:
            with st.spinner("Thinking..."):
                if mode == "Structured answer":
                    retriever = get_retriever(st.session_state.vectorstore)
                    chain = build_structured_chain(retriever)
                    result = chain.invoke(question)

                    st.subheader("Answer")
                    st.write(result.answer)
                    for point in result.key_points:
                        st.markdown(f"- {point}")
                    st.caption(f"Confidence: {result.confidence}")
                else:
                    tools = build_tools(st.session_state.vectorstore, video_id)
                    answer, used_tools = run_agent(question, tools)

                    st.subheader("Answer")
                    st.write(answer)
                    st.caption(f"Tools used: {used_tools}")
        except Exception as e:
            st.error(f"Something went wrong: {e}")