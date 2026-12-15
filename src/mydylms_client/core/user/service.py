from mydylms_client.core.clients import HTTPClient
from mydylms_client.core.user.endpoints import keys
from mydylms_client.core.user.parsers import parse_keys
from mydylms_client.core.user.schema import Keys


class UserService:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def keys(self, *, session_key: str, token: str) -> Keys:
        response = await keys(self._http, session_key=session_key, token=token)
        return parse_keys(response)
