from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict


class StudyDetailResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    category: str
    location: str
    meeting_time: str
    max_members: int
    is_open: bool
    created_at: datetime


class StudyListItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    category: str
    location: str
    meeting_time: str
    is_open: bool
    created_at: datetime


class StudySearchRequest(BaseModel):
    query: str
    top_k: int = Field(default=5, ge=1, le=10)
    category: Optional[str] = None
    location: Optional[str] = None
    only_open: bool = True


class StudySearchItemResponse(BaseModel):
    id: int
    title: str
    category: str
    location: str
    meeting_time: str
    description: str
    score: float


class StudySearchResponse(BaseModel):
    answer: str
    items: List[StudySearchItemResponse]