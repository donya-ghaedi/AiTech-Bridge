from sqlalchemy.orm import Session

from app.core.exception import NotFoundError, ValidationError
from app.features.users import repository


def require_user(db: Session, user_id: int):
    user = repository.get_user(db, user_id)
    if user is None:
        raise NotFoundError("User not found")
    return user


def require_any_role(db: Session, user_id: int, accepted_titles: tuple[str, ...], label: str) -> None:
    require_user(db, user_id)
    actual_titles = repository.get_user_role_titles(db, user_id)
    if not actual_titles.intersection(accepted_titles):
        raise ValidationError(f"کاربر نقش لازم برای پروفایل {label} را ندارد")
