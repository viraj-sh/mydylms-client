from mydylms_client.core.auth.endpoints import login, logout
from mydylms_client.core.auth.parsers import parse_login
from mydylms_client.core.auth.schemas import Login
from mydylms_client.core.clients import HTTPClient


class AuthService:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def login(self, *, username: str, password: str) -> Login:
        response, cookies = await login(
            self._http, username=username, password=password
        )
        return parse_login(response, cookies)

    async def logout(self, *, session_key: str, token: str) -> bool:
        await logout(self._http, session_key=session_key, token=token)
        return True
