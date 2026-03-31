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
    print("\n" + "=" * 70)
    print("[ RAG 검색 시작 ]")
    print(f"  사용자 질문: \"{payload.query}\"")
    print(f"  옵션: top_k={payload.top_k}, category={payload.category}, location={payload.location}, only_open={payload.only_open}")
    print("=" * 70)
    result = search_studies(db, payload)
    print("\n" + "=" * 70)
    print("[ RAG 검색 완료 ]")
    print(f"  응답: {result.answer}")
    print("=" * 70 + "\n")
    return result