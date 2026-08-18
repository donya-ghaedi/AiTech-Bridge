from datetime import date

from pydantic import BaseModel, ConfigDict, computed_field


class UploadedFileRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    file_type: str
    file_path: str
    original_name: str | None
    owner_type: str
    owner_id: int
    uploaded_at: date
    updated_at: date | None
    deleted_at: date | None

    @computed_field
    @property
    def is_deleted(self) -> bool:
        return self.deleted_at is not None
