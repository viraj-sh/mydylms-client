from mydylms_client.core.clients import HTTPClient
from mydylms_client.core.content.endpoints import sem
from mydylms_client.core.content.parsers import parse_sem
from mydylms_client.core.content.schema import Sem


class ContentService:
    def __init__(self, http: HTTPClient):
        self._http = http

    async def sem(self, *, user_id: str, wstoken: str) -> list[Sem]:
        response = await sem(self._http, user_id=user_id, wstoken=wstoken)
        return parse_sem(response)
