from sqlalchemy import Integer, String, Text, UnicodeText
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class StartupProfile(Base):
    __tablename__ = "Startup_profile"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    company_name: Mapped[str] = mapped_column(UnicodeText, nullable=False)
    website_url: Mapped[str | None] = mapped_column(String, nullable=True)
    team_size: Mapped[int] = mapped_column(Integer, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    requirements: Mapped[str | None] = mapped_column(Text, nullable=True)
