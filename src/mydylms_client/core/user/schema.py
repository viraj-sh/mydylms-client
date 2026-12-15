from pydantic import BaseModel, ConfigDict, Field


class Keys(BaseModel):
    model_config = ConfigDict(frozen=True)

    web_service_key: str | None = Field(None)
    features_service_key: str | None = Field(None)
    service_key: str | None = Field(None)


class OldProfile(BaseModel):
    model_config = ConfigDict(frozen=True)

    user_name: str | None = Field(None)
    roll_no: str | None = Field(None)
    gender: str | None = Field(None)
    dob: str | None = Field(None)
    postal_code: str | None = Field(None)
    city: str | None = Field(None)
    country: str | None = Field(None)
    religion: str | None = Field(None)
    category: str | None = Field(None)
    father_name: str | None = Field(None)
    mother_name: str | None = Field(None)
    pmob_no: str | None = Field(None)
    femail_id: str | None = Field(None)
    address: str | None = Field(None)
