from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.features.profiles.startups.models import StartupProfile
from app.features.profiles.startups.schema import StartupProfileCreate


def get(db: Session, profile_id: int) -> StartupProfile | None:
    return db.get(StartupProfile, profile_id)


def list_profiles(db: Session, search: str | None = None) -> list[StartupProfile]:
    statement = select(StartupProfile).order_by(StartupProfile.id.desc())
    if search:
        term = f"%{search}%"
        statement = statement.where(or_(StartupProfile.company_name.ilike(term), StartupProfile.description.ilike(term)))
    return list(db.scalars(statement).all())


def create(db: Session, data: StartupProfileCreate) -> StartupProfile:
    profile = StartupProfile(**data.model_dump())
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile
