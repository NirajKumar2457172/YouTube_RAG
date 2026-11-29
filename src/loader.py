from langchain_core.documents import Document
from youtube_transcript_api import YouTubeTranscriptApi


def load_video(url):
    if "youtu.be/" in url:
        video_id = url.split("youtu.be/")[1][:11]
    else:
        video_id = url.split("v=")[1][:11]

    transcript = YouTubeTranscriptApi().fetch(video_id)
    text = " ".join(line.text for line in transcript)
    return [Document(page_content=text, metadata={"video_id": video_id})]