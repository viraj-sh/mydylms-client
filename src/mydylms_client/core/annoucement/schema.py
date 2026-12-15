from pydantic import BaseModel, ConfigDict, Field


class Announcement(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: str | None = Field(None, validation_alias="postid")
    title: str | None = Field(None, validation_alias="subject")
    message: str | None = Field(None, validation_alias="message")
    author: str | None = Field(None, validation_alias="postuser_name")
    created_at: str | None = Field(None, validation_alias="created_date")
