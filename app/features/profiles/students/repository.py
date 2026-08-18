from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.features.profiles.students.models import StudentProfile
from app.features.profiles.students.schema import StudentProfileCreate


def get(db: Session, profile_id: int) -> StudentProfile | None:
    return db.get(StudentProfile, profile_id)


def get_by_user(db: Session, user_id: int) -> StudentProfile | None:
    return db.scalar(select(StudentProfile).where(StudentProfile.user_id == user_id))


def list_profiles(db: Session, search: str | None = None) -> list[StudentProfile]:
    statement = select(StudentProfile).order_by(StudentProfile.id.desc())
    if search:
        term = f"%{search}%"
        statement = statement.where(or_(StudentProfile.university_name.ilike(term), StudentProfile.field_of_study.ilike(term)))
    return list(db.scalars(statement).all())


def create(db: Session, data: StudentProfileCreate) -> StudentProfile:
    profile = StudentProfile(**data.model_dump())
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile
