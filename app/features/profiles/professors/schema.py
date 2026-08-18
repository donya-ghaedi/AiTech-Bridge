from pydantic import BaseModel, ConfigDict, Field


class ProfessorProfileCreate(BaseModel):
    user_id: int = Field(gt=0)
    university_name: str | None = None
    academic_rank: str | None = Field(default=None, max_length=50)
    department: str | None = Field(default=None, max_length=50)


class ProfessorProfileRead(ProfessorProfileCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
