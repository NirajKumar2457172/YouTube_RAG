from langchain_core.tools import tool

from src.retriever import get_retriever


def build_tools(vectorstore, video_id):
    retriever = get_retriever(vectorstore)

    @tool
    def search_video(query: str) -> str:
        """Search the video transcript for passages related to the query."""
        docs = retriever.invoke(query)
        return "\n\n".join(doc.page_content for doc in docs)

    @tool
    def get_video_link() -> str:
        """Get the YouTube link of the video."""
        return f"https://youtu.be/{video_id}"

    @tool
    def get_video_stats() -> str:
        """Get how many chunks the video transcript was split into."""
        count = len(vectorstore.get()["documents"])
        return f"The transcript is stored as {count} chunks."

    return [search_video, get_video_link, get_video_stats]