from pydantic import BaseModel
from typing import Optional, Any
from uuid import UUID

class VideoResponse(BaseModel):
    vid: UUID
    title: str
    language: str
    summary: Optional[str]
    transcript: Optional[str]
    mcq: Optional[Any]

    class Config:
        from_attributes = True
