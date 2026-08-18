from typing import Annotated

from fastapi import APIRouter, Depends, File, Form, Query, UploadFile, status
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.dependencies.database import get_db
from app.features.files import service
from app.features.files.schema import UploadedFileRead


router = APIRouter(prefix="/files", tags=["Files"])
Db = Annotated[Session, Depends(get_db)]


@router.post("", response_model=UploadedFileRead, status_code=status.HTTP_201_CREATED)
def upload_file(
    db: Db,
    file: UploadFile = File(...),
    file_type: str = Form(...),
    owner_type: str = Form(...),
    owner_id: int = Form(..., gt=0),
):
    return service.store_file(db, file, file_type, owner_type, owner_id)


@router.get("", response_model=list[UploadedFileRead])
def get_files(
    db: Db,
    search: str | None = Query(default=None, max_length=200),
    owner_id: int | None = Query(default=None, gt=0),
):
    return service.list_files(db, search, owner_id)


@router.get("/{file_id}", response_model=UploadedFileRead)
def get_file(file_id: int, db: Db):
    return service.get_file(db, file_id)


@router.get("/{file_id}/download", response_class=FileResponse)
def download_file(file_id: int, db: Db):
    path, original_name = service.get_download_path(db, file_id)
    return FileResponse(path=path, filename=original_name)
