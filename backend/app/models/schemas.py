from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict


class StudyCreate(BaseModel):
    title: str = Field(..., max_length=200)
    description: str
    category: str = Field(..., max_length=100)
    location: str = Field(..., max_length=100)
    meeting_time: str = Field(..., max_length=100)
    max_members: int = Field(..., ge=1)
    is_open: bool = True


class StudyResponse(BaseModel):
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


class SearchRequest(BaseModel):
    query: str
    top_k: int = Field(default=5, ge=1, le=10)
    category: Optional[str] = None
    location: Optional[str] = None
    only_open: bool = True


class SearchItem(BaseModel):
    id: int
    title: str
    category: str
    location: str
    meeting_time: str
    description: str
    score: float


class SearchResponse(BaseModel):
    answer: str
    items: List[SearchItem]