from fastapi import APIRouter, Cookie, Depends, Response

from mydylms_client.core import App
from mydylms_client.core.errors import InvalidResponse
from mydylms_client.interfaces.api.deps import get_app
from mydylms_client.interfaces.api.schema import (
    LoginRequest,
    LoginResponse,
    LogoutResponse,
)

router = APIRouter()


@router.post("/login", response_model=LoginResponse)
async def login(
    body: LoginRequest,
    response: Response,
    app: App = Depends(get_app),
    features_service_key: str | None = Cookie(default=None),
) -> LoginResponse:
    """Authenticate using a email and password, returning token and keys."""
    if features_service_key is not None:
        raise InvalidResponse("login: user already loggedin")
    login_response = await app.auth.login(
        username=body.username, password=body.password
    )
    if login_response.token is not None and login_response.session_key is not None:
        keys_response = await app.user.keys(
            session_key=login_response.session_key, token=login_response.token
        )
        credentials = {**login_response.model_dump(), **keys_response.model_dump()}
        for name, value in credentials.items():
            response.set_cookie(
                key=name,
                value=value,
                httponly=True,
                secure=True,
                samesite="lax",
                path="/",
            )
        response.headers["Cache-Control"] = "no-store"
        return LoginResponse(message="login successful")
    raise InvalidResponse(
        "login: username or password is invalid or failed to fetch keys"
    )


@router.get("/logout", response_model=LogoutResponse)
async def logout(
    response: Response,
    app: App = Depends(get_app),
    token: str | None = Cookie(default=None),
    session_key: str | None = Cookie(default=None),
) -> LogoutResponse:
    """Log out the user and clear auth cookies."""
    if token is not None and session_key is not None:
        await app.auth.logout(token=token, session_key=session_key)
    for name in (
        "token",
        "session_key",
        "user_id",
        "web_service_key",
        "features_service_key",
        "service_key",
    ):
        response.delete_cookie(
            key=name,
            httponly=True,
            secure=True,
            samesite="lax",
            path="/",
        )

    return LogoutResponse(message="logout successful")
