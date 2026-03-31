from typing import Optional
from sqlalchemy.orm import Session
from app.db.chroma import get_collection
from app.dto.study.command_dto import (
    StudyCommandResponse,
    StudyCreateRequest,
)
from app.models.db_models import StudyGroup
from app.repositories.study.command import (
    create_study as create_study_repo,
    delete_study as delete_study_repo,
    update_study_open_status as update_study_open_status_repo,
)
from app.utils.embedding import embed_texts


def _build_document_text(study: StudyGroup) -> str:
    status = "모집중" if study.is_open else "마감"
    return (
        f"제목: {study.title}\n"
        f"설명: {study.description}\n"
        f"카테고리: {study.category}\n"
        f"장소: {study.location}\n"
        f"시간: {study.meeting_time}\n"
        f"정원: {study.max_members}\n"
        f"상태: {status}"
    )


def _upsert_study_vector(study: StudyGroup) -> None:
    collection = get_collection()
    document = _build_document_text(study)
    embedding = embed_texts([document])[0]

    print("\n" + "-" * 60)
    print(f"[Indexing] 벡터 저장 (study_id={study.id})")
    print(f"  [1] Document 텍스트 생성:")
    for line in document.split("\n"):
        print(f"      {line}")
    print(f"  [2] 임베딩 변환: {len(embedding)}차원, 앞 5개 값: {[round(v, 4) for v in embedding[:5]]}")
    print(f"  [3] ChromaDB upsert: id=\"{study.id}\", metadata={{category: \"{study.category}\", location: \"{study.location}\", is_open: {study.is_open}}}")
    print("-" * 60)

    collection.upsert(
        ids=[str(study.id)],
        documents=[document],
        embeddings=[embedding],
        metadatas=[{
            "study_id": study.id,
            "category": study.category,
            "location": study.location,
            "is_open": study.is_open
        }]
    )


def _delete_study_vector(study_id: int) -> None:
    collection = get_collection()
    collection.delete(ids=[str(study_id)])


def create_study(db: Session, payload: StudyCreateRequest) -> StudyCommandResponse:
    study = create_study_repo(
        db=db,
        title=payload.title,
        description=payload.description,
        category=payload.category,
        location=payload.location,
        meeting_time=payload.meeting_time,
        max_members=payload.max_members,
        is_open=payload.is_open
    )
    _upsert_study_vector(study)

    return StudyCommandResponse(
        success=True,
        study_id=study.id,
        message="스터디가 생성되었습니다."
    )


def update_study_open_status(db: Session, study_id: int, is_open: bool) -> Optional[StudyCommandResponse]:
    study = update_study_open_status_repo(db, study_id, is_open)
    if not study:
        return None

    _upsert_study_vector(study)

    return StudyCommandResponse(
        success=True,
        study_id=study.id,
        message="모집 상태가 변경되었습니다."
    )


def delete_study(db: Session, study_id: int) -> Optional[StudyCommandResponse]:
    deleted = delete_study_repo(db, study_id)
    if not deleted:
        return None

    _delete_study_vector(study_id)

    return StudyCommandResponse(
        success=True,
        study_id=study_id,
        message="스터디가 삭제되었습니다."
    )