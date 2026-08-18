from sqlalchemy import ForeignKey, Integer, Unicode, UnicodeText
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class ProfessorProfile(Base):
    __tablename__ = "Professor_Profile"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("Users.id"), nullable=False)
    university_name: Mapped[str | None] = mapped_column(UnicodeText, nullable=True)
    academic_rank: Mapped[str | None] = mapped_column(Unicode(50), nullable=True)
    department: Mapped[str | None] = mapped_column(Unicode(50), nullable=True)
