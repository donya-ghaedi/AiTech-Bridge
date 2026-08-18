"""User and role management intentionally belongs to the registration system."""

from fastapi import APIRouter


router = APIRouter(include_in_schema=False)
