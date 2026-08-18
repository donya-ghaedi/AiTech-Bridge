from typing import Annotated

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.dependencies.database import get_db
from app.features.profiles.professors import service
from app.features.profiles.professors.schema import ProfessorProfileCreate, ProfessorProfileRead


router = APIRouter(prefix="/professors", tags=["Professor profiles"])
Db = Annotated[Session, Depends(get_db)]


@router.post("", response_model=ProfessorProfileRead, status_code=status.HTTP_201_CREATED)
def create_professor_profile(data: ProfessorProfileCreate, db: Db):
    return service.create_profile(db, data)


@router.get("", response_model=list[ProfessorProfileRead])
def get_professor_profiles(db: Db, search: str | None = Query(default=None, max_length=200)):
    return service.list_profiles(db, search)


@router.get("/{profile_id}", response_model=ProfessorProfileRead)
def get_professor_profile(profile_id: int, db: Db):
    return service.get_profile(db, profile_id)
