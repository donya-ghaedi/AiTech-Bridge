from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.features.users.models import Role, User, UserRole


def get_user(db: Session, user_id: int) -> User | None:
    return db.get(User, user_id)


def get_user_role_titles(db: Session, user_id: int) -> set[str]:
    statement = (
        select(Role.title)
        .join(UserRole, UserRole.role_id == Role.id)
        .where(UserRole.user_id == user_id)
    )
    return {title.casefold() for title in db.scalars(statement).all()}


def role_exists(db: Session, title: str) -> bool:
    statement = select(Role.id).where(func.lower(Role.title) == title.casefold())
    return db.scalar(statement) is not None
