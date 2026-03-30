from typing import Optional
from sqlalchemy.orm import Session
from app.models.db_models import StudyGroup


def create_study(
    db: Session,
    title: str,
    description: str,
    category: str,
    location: str,
    meeting_time: str,
    max_members: int,
    is_open: bool
) -> StudyGroup:
    study = StudyGroup(
        title=title,
        description=description,
        category=category,
        location=location,
        meeting_time=meeting_time,
        max_members=max_members,
        is_open=is_open
    )
    db.add(study)
    db.commit()
    db.refresh(study)
    return study


def update_study_open_status(db: Session, study_id: int, is_open: bool) -> Optional[StudyGroup]:
    study = db.get(StudyGroup, study_id)
    if not study:
        return None

    study.is_open = is_open
    db.commit()
    db.refresh(study)
    return study


def delete_study(db: Session, study_id: int) -> bool:
    study = db.get(StudyGroup, study_id)
    if not study:
        return False

    db.delete(study)
    db.commit()
    return True