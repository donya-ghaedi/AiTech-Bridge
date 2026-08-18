from functools import lru_cache
from pathlib import Path
import os

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")


class Settings:
    app_name = os.getenv("APP_NAME", "AiBridge Storage API")
    app_version = os.getenv("APP_VERSION", "1.0.0")
    debug = os.getenv("DEBUG", "false").lower() == "true"
    db_server = os.getenv("DB_SERVER", "localhost")
    db_name = os.getenv("DB_NAME", "AiBridge")
    db_driver = os.getenv("DB_DRIVER", "ODBC Driver 17 for SQL Server")
    db_trust_certificate = os.getenv("DB_TRUST_CERTIFICATE", "yes")
    upload_dir = Path(os.getenv("UPLOAD_DIR", str(BASE_DIR / "uploads"))).resolve()
    student_role_titles = tuple(
        value.strip().casefold()
        for value in os.getenv("STUDENT_ROLE_TITLES", "student,دانشجو").split(",")
        if value.strip()
    )
    professor_role_titles = tuple(
        value.strip().casefold()
        for value in os.getenv("PROFESSOR_ROLE_TITLES", "professor,استاد").split(",")
        if value.strip()
    )

    @property
    def database_url(self) -> str:
        from urllib.parse import quote_plus

        connection = (
            f"DRIVER={{{self.db_driver}}};"
            f"SERVER={self.db_server};DATABASE={self.db_name};"
            "Trusted_Connection=yes;"
            f"TrustServerCertificate={self.db_trust_certificate};"
        )
        return f"mssql+pyodbc:///?odbc_connect={quote_plus(connection)}"


@lru_cache
def get_settings() -> Settings:
    return Settings()
