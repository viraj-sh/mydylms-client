from pydantic import BaseModel, ConfigDict, Field


class Attendance(BaseModel):
    model_config = ConfigDict(frozen=True)

    classcode: str | None = Field(None)
    totalclass: int | None = Field(None)
    total_present: int | None = Field(None)
    total_absent: int | None = Field(None)
    presentage: float | None = Field(None)
