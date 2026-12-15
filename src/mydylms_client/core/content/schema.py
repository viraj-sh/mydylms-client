from pydantic import BaseModel, ConfigDict, Field


class Sem(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: int | None = Field(None)
    sub_code: str | None = Field(None, validation_alias="shortname")
    sub_title: str | None = Field(None, validation_alias="fullname")
    instructor_name: str | None = Field(None, validation_alias="instructorname")
    sem_title: str | None = Field(None, validation_alias="planname")
    sem_period: str | None = Field(None, validation_alias="semesterperiod")


class Course(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: int | None = Field(None)
    sub_code: str | None = Field(None, validation_alias="shortname")
    sub_title: str | None = Field(None, validation_alias="fullname")
    enrolled_users: int | None = Field(None, validation_alias="enrolledusercount")
