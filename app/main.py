from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text

from app.core.config import get_settings
from app.core.exception import register_exception_handlers
from app.db.session import engine
from app.features.files.router import router as files_router
from app.features.profiles.professors.router import router as professors_router
from app.features.profiles.startups.router import router as startups_router
from app.features.profiles.students.router import router as students_router


@asynccontextmanager
async def lifespan(_: FastAPI):
    get_settings().upload_dir.mkdir(parents=True, exist_ok=True)
    yield


settings = get_settings()
app = FastAPI(title=settings.app_name, version=settings.app_version, debug=settings.debug, lifespan=lifespan)
register_exception_handlers(app)
app.include_router(students_router)
app.include_router(professors_router)
app.include_router(startups_router)
app.include_router(files_router)


@app.get("/health", tags=["System"])
def health_check() -> dict[str, str]:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return {"status": "ok", "database": "connected"}
