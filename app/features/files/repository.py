from datetime import date

from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.features.files.models import UploadedFile


def get(db: Session, file_id: int) -> UploadedFile | None:
    return db.get(UploadedFile, file_id)


def list_files(db: Session, search: str | None = None, owner_id: int | None = None) -> list[UploadedFile]:
    statement = select(UploadedFile).order_by(UploadedFile.id.desc())
    if owner_id is not None:
        statement = statement.where(UploadedFile.owner_id == owner_id)
    if search:
        term = f"%{search}%"
        statement = statement.where(or_(UploadedFile.original_name.ilike(term), UploadedFile.file_type.ilike(term)))
    return list(db.scalars(statement).all())


def create(db: Session, *, file_type: str, file_path: str, original_name: str | None, owner_type: str, owner_id: int) -> UploadedFile:
    item = UploadedFile(
        file_type=file_type,
        file_path=file_path,
        original_name=original_name,
        owner_type=owner_type,
        owner_id=owner_id,
        uploaded_at=date.today(),
        updated_at=None,
        deleted_at=None,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item
