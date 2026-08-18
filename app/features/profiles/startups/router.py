from typing import Annotated

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.dependencies.database import get_db
from app.features.profiles.startups import service
from app.features.profiles.startups.schema import StartupProfileCreate, StartupProfileRead


router = APIRouter(prefix="/startups", tags=["Startup profiles"])
Db = Annotated[Session, Depends(get_db)]


@router.post("", response_model=StartupProfileRead, status_code=status.HTTP_201_CREATED)
def create_startup_profile(data: StartupProfileCreate, db: Db):
    return service.create_profile(db, data)


@router.get("", response_model=list[StartupProfileRead])
def get_startup_profiles(db: Db, search: str | None = Query(default=None, max_length=200)):
    return service.list_profiles(db, search)


@router.get("/{profile_id}", response_model=StartupProfileRead)
def get_startup_profile(profile_id: int, db: Db):
    return service.get_profile(db, profile_id)
