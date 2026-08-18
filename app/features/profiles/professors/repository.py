from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.features.profiles.professors.models import ProfessorProfile
from app.features.profiles.professors.schema import ProfessorProfileCreate


def get(db: Session, profile_id: int) -> ProfessorProfile | None:
    return db.get(ProfessorProfile, profile_id)


def get_by_user(db: Session, user_id: int) -> ProfessorProfile | None:
    return db.scalar(select(ProfessorProfile).where(ProfessorProfile.user_id == user_id))


def list_profiles(db: Session, search: str | None = None) -> list[ProfessorProfile]:
    statement = select(ProfessorProfile).order_by(ProfessorProfile.id.desc())
    if search:
        term = f"%{search}%"
        statement = statement.where(or_(ProfessorProfile.university_name.ilike(term), ProfessorProfile.department.ilike(term)))
    return list(db.scalars(statement).all())


def create(db: Session, data: ProfessorProfileCreate) -> ProfessorProfile:
    profile = ProfessorProfile(**data.model_dump())
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile
