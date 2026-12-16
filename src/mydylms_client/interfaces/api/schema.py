from pydantic import BaseModel, ConfigDict


class LoginRequest(BaseModel):
    model_config = ConfigDict(frozen=True)

    username: str
    password: str


class Message(BaseModel):
    model_config = ConfigDict(frozen=True)
    message: str


class LoginResponse(Message):
    model_config = ConfigDict(frozen=True)


class LogoutResponse(Message):
    model_config = ConfigDict(frozen=True)
