from pydantic import BaseModel, ConfigDict, Field


class Calendar(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: int | None = Field(None, validation_alias="id")
    event_title: str | None = Field(None, validation_alias="name")
    date: int | None = Field(None, validation_alias="timestart")
    created_at: int | None = Field(None, validation_alias="timemodified")
