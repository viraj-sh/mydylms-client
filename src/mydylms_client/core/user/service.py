from mydylms_client.core.clients import HTTPClient
from mydylms_client.core.user.endpoints import keys, old_profile, profile
from mydylms_client.core.user.parsers import (
    parse_keys,
    parse_old_profile,
    parse_profile,
)
from mydylms_client.core.user.schema import Keys, OldProfile, Profile


class UserService:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def keys(self, *, session_key: str, token: str) -> Keys:
        response = await keys(self._http, session_key=session_key, token=token)
        return parse_keys(response)

    async def old_profile(self, *, user_id: str, token: str) -> OldProfile:
        response = await old_profile(self._http, user_id=user_id, token=token)
        return parse_old_profile(response)

    async def profile(self, *, wstoken: str, user_id: str, token: str) -> Profile:
        response = await profile(
            self._http, wstoken=wstoken, user_id=user_id, token=token
        )
        return parse_profile(response)
