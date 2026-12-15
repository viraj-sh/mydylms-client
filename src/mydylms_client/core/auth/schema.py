from pydantic import BaseModel, ConfigDict, Field


class Login(BaseModel):
    model_config = ConfigDict(frozen=True)

    user_id: str | None = Field(None)
    token: str | None = Field(None)
    session_key: str | None = Field(None)
