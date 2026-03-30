from pydantic import BaseModel, Field


class StudyCreateRequest(BaseModel):
    title: str = Field(..., max_length=200)
    description: str
    category: str = Field(..., max_length=100)
    location: str = Field(..., max_length=100)
    meeting_time: str = Field(..., max_length=100)
    max_members: int = Field(..., ge=1)
    is_open: bool = True


class StudyUpdateOpenStatusRequest(BaseModel):
    is_open: bool


class StudyCommandResponse(BaseModel):
    success: bool
    study_id: int
    message: str