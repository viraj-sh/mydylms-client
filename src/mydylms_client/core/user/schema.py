from pydantic import BaseModel, ConfigDict, Field


class Keys(BaseModel):
    model_config = ConfigDict(frozen=True)

    web_service_key: str | None = Field(None)
    features_service_key: str | None = Field(None)
    service_key: str | None = Field(None)
