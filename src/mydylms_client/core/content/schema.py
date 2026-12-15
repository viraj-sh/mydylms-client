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


class Doc(BaseModel):
    model_config = ConfigDict(frozen=True)

    doc_type: str | None = Field(None, validation_alias="type")
    doc_title: str | None = Field(None, validation_alias="filename")
    doc_size: int | None = Field(None, validation_alias="filesize")
    doc_url: str | None = Field(None, validation_alias="fileurl")
    teacher_name: str | None = Field(None, validation_alias="author")
    created_at: int | None = Field(None, validation_alias="timecreated")
    modified_at: int | None = Field(None, validation_alias="timemodified")


class Module(BaseModel):
    model_config = ConfigDict(frozen=True)

    module_id: int | None = Field(None, validation_alias="id")
    module_title: str | None = Field(None, validation_alias="name")
    module_type: str | None = Field(None, validation_alias="modname")
    docs: list[Doc] = Field(validation_alias="contents", default_factory=list)


class Docs(BaseModel):
    model_config = ConfigDict(frozen=True)

    week_id: int | None = Field(None, validation_alias="id")
    week_title: str | None = Field(None, validation_alias="name")
    modules: list[Module] = Field(default_factory=list)
