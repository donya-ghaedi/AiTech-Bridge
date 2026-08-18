from pydantic import BaseModel, ConfigDict, Field


class StudentProfileCreate(BaseModel):
    user_id: int = Field(gt=0)
    university_name: str = Field(min_length=1)
    student_number: int = Field(gt=0)
    field_of_study: str = Field(min_length=1)
    educational_level: str = Field(min_length=1, max_length=50)


class StudentProfileRead(StudentProfileCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
