from sqlalchemy.orm import Session

from app.core.exception import NotFoundError
from app.features.profiles.startups import repository
from app.features.profiles.startups.schema import StartupProfileCreate


def create_profile(db: Session, data: StartupProfileCreate):
    return repository.create(db, data)


def get_profile(db: Session, profile_id: int):
    profile = repository.get(db, profile_id)
    if profile is None:
        raise NotFoundError("Startup profile not found")
    return profile


def list_profiles(db: Session, search: str | None = None):
    return repository.list_profiles(db, search)
