from typing import Literal

from pydantic import BaseModel, Field


class VideoAnswer(BaseModel):
    answer: str = Field(description="Direct answer to the question")
    key_points: list[str] = Field(description="2 to 4 short supporting points from the video")
    confidence: Literal["high", "medium", "low"] = Field(description="How well the video supports the answer")
    found_in_video: bool = Field(description="False if the video does not contain the answer")