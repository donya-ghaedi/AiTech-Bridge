from typing import Annotated

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.dependencies.database import get_db
from app.features.profiles.students import service
from app.features.profiles.students.schema import StudentProfileCreate, StudentProfileRead


router = APIRouter(prefix="/students", tags=["Student profiles"])
Db = Annotated[Session, Depends(get_db)]


@router.post("", response_model=StudentProfileRead, status_code=status.HTTP_201_CREATED)
def create_student_profile(data: StudentProfileCreate, db: Db):
    return service.create_profile(db, data)


@router.get("", response_model=list[StudentProfileRead])
def get_student_profiles(db: Db, search: str | None = Query(default=None, max_length=200)):
    return service.list_profiles(db, search)


@router.get("/{profile_id}", response_model=StudentProfileRead)
def get_student_profile(profile_id: int, db: Db):
    return service.get_profile(db, profile_id)
