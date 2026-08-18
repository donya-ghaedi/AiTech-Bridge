from pydantic import BaseModel, ConfigDict, Field


class StartupProfileCreate(BaseModel):
    company_name: str = Field(min_length=1)
    website_url: str | None = None
    team_size: int = Field(ge=0)
    description: str | None = None
    requirements: str | None = None


class StartupProfileRead(StartupProfileCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
