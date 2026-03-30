from typing import Optional, List
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.db_models import StudyGroup


def get_study_by_id(db: Session, study_id: int) -> Optional[StudyGroup]:
    return db.get(StudyGroup, study_id)


def list_studies(db: Session) -> List[StudyGroup]:
    stmt = select(StudyGroup).order_by(StudyGroup.id.desc())
    return list(db.scalars(stmt).all())


def get_studies_by_ids(
    db: Session,
    ids: List[int],
    category: Optional[str] = None,
    location: Optional[str] = None,
    only_open: bool = True
) -> List[StudyGroup]:
    if not ids:
        return []

    stmt = select(StudyGroup).where(StudyGroup.id.in_(ids))

    if category:
        stmt = stmt.where(StudyGroup.category == category)

    if location:
        stmt = stmt.where(StudyGroup.location.contains(location))

    if only_open:
        stmt = stmt.where(StudyGroup.is_open.is_(True))

    return list(db.scalars(stmt).all())