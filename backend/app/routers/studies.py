from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.mysql import get_db
from app.dto.study.command_dto import (
    StudyCommandResponse,
    StudyCreateRequest,
    StudyUpdateOpenStatusRequest,
)
from app.dto.study.query_dto import (
    StudyDetailResponse,
    StudyListItemResponse,
)
from app.services.study.command_service import (
    create_study,
    update_study_open_status,
    delete_study,
)
from app.services.study.query_service import (
    get_study_by_id,
    list_studies,
)

router = APIRouter(prefix="/studies", tags=["studies"])


@router.post("", response_model=StudyCommandResponse)
def create_study_api(payload: StudyCreateRequest, db: Session = Depends(get_db)):
    return create_study(db, payload)


@router.patch("/{study_id}/open-status", response_model=StudyCommandResponse)
def update_study_open_status_api(
    study_id: int,
    payload: StudyUpdateOpenStatusRequest,
    db: Session = Depends(get_db)
):
    result = update_study_open_status(db, study_id, payload.is_open)
    if not result:
        raise HTTPException(status_code=404, detail="스터디를 찾을 수 없습니다.")
    return result


@router.delete("/{study_id}", response_model=StudyCommandResponse)
def delete_study_api(study_id: int, db: Session = Depends(get_db)):
    result = delete_study(db, study_id)
    if not result:
        raise HTTPException(status_code=404, detail="스터디를 찾을 수 없습니다.")
    return result


@router.get("", response_model=list[StudyListItemResponse])
def list_studies_api(db: Session = Depends(get_db)):
    return list_studies(db)


@router.get("/{study_id}", response_model=StudyDetailResponse)
def get_study_api(study_id: int, db: Session = Depends(get_db)):
    result = get_study_by_id(db, study_id)
    if not result:
        raise HTTPException(status_code=404, detail="스터디를 찾을 수 없습니다.")
    return result