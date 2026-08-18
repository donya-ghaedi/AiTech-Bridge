from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.exception import ConflictError, NotFoundError
from app.features.profiles.professors import repository
from app.features.profiles.professors.schema import ProfessorProfileCreate
from app.features.users.service import require_any_role


def create_profile(db: Session, data: ProfessorProfileCreate):
    require_any_role(db, data.user_id, get_settings().professor_role_titles, "استاد")
    if repository.get_by_user(db, data.user_id):
        raise ConflictError("Professor profile already exists for this user")
    return repository.create(db, data)


def get_profile(db: Session, profile_id: int):
    profile = repository.get(db, profile_id)
    if profile is None:
        raise NotFoundError("Professor profile not found")
    return profile


def list_profiles(db: Session, search: str | None = None):
    return repository.list_profiles(db, search)
