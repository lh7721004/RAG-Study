from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.mysql import get_db
from app.dto.study.query_dto import (
    StudySearchRequest,
    StudySearchResponse,
)
from app.services.study.query_service import search_studies

router = APIRouter(prefix="/rag", tags=["rag"])


@router.get("/health")
def rag_health():
    return {"status": "ok"}


@router.post("/search", response_model=StudySearchResponse)
def search_api(payload: StudySearchRequest, db: Session = Depends(get_db)):
    return search_studies(db, payload)