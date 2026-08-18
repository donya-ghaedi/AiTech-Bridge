from datetime import date

from sqlalchemy import Date, Integer, String, Unicode, UnicodeText
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class UploadedFile(Base):
    __tablename__ = "Uploaded_File"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    file_type: Mapped[str] = mapped_column(UnicodeText, nullable=False)
    file_path: Mapped[str] = mapped_column(String, nullable=False)
    original_name: Mapped[str | None] = mapped_column(UnicodeText, nullable=True)
    owner_type: Mapped[str] = mapped_column(Unicode(50), nullable=False)
    owner_id: Mapped[int] = mapped_column(Integer, nullable=False)
    uploaded_at: Mapped[date] = mapped_column(Date, nullable=False)
    updated_at: Mapped[date | None] = mapped_column(Date, nullable=True)
    deleted_at: Mapped[date | None] = mapped_column(Date, nullable=True)
