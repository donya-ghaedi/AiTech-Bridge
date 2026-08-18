from pathlib import Path
import shutil
from uuid import uuid4

from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.exception import NotFoundError, ValidationError
from app.features.files import repository
from app.features.users.service import require_user


def _safe_suffix(filename: str | None) -> str:
    suffix = Path(filename or "").suffix
    return suffix[:20] if suffix and all(ch.isalnum() or ch == "." for ch in suffix) else ""


def store_file(db: Session, upload: UploadFile, file_type: str, owner_type: str, owner_id: int):
    require_user(db, owner_id)
    if not file_type.strip() or not owner_type.strip():
        raise ValidationError("file_type and owner_type are required")

    settings = get_settings()
    settings.upload_dir.mkdir(parents=True, exist_ok=True)
    stored_name = f"{uuid4().hex}{_safe_suffix(upload.filename)}"
    destination = settings.upload_dir / stored_name
    try:
        with destination.open("wb") as output:
            shutil.copyfileobj(upload.file, output)
        return repository.create(
            db,
            file_type=file_type.strip(),
            file_path=stored_name,
            original_name=upload.filename,
            owner_type=owner_type.strip(),
            owner_id=owner_id,
        )
    except Exception:
        db.rollback()
        destination.unlink(missing_ok=True)
        raise
    finally:
        upload.file.close()


def get_file(db: Session, file_id: int):
    item = repository.get(db, file_id)
    if item is None:
        raise NotFoundError("File record not found")
    return item


def list_files(db: Session, search: str | None = None, owner_id: int | None = None):
    return repository.list_files(db, search, owner_id)


def get_download_path(db: Session, file_id: int) -> tuple[Path, str]:
    item = get_file(db, file_id)
    path = (get_settings().upload_dir / item.file_path).resolve()
    upload_root = get_settings().upload_dir.resolve()
    if upload_root not in path.parents or not path.is_file():
        raise NotFoundError("Stored file not found")
    return path, item.original_name or path.name
