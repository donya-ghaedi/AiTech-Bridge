from sqlalchemy import BigInteger, ForeignKey, Integer, Unicode, UnicodeText
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class StudentProfile(Base):
    __tablename__ = "Student_Profile"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("Users.id"), nullable=False)
    university_name: Mapped[str] = mapped_column(UnicodeText, nullable=False)
    student_number: Mapped[int] = mapped_column(BigInteger, nullable=False)
    field_of_study: Mapped[str] = mapped_column(UnicodeText, nullable=False)
    educational_level: Mapped[str] = mapped_column(Unicode(50), nullable=False)
