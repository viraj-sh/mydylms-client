from mydylms_client.core.clients import HTTPClient
from mydylms_client.core.content.endpoints import course, sem
from mydylms_client.core.content.parsers import parse_course, parse_sem
from mydylms_client.core.content.schema import Course, Sem


class ContentService:
    def __init__(self, http: HTTPClient):
        self._http = http

    async def sem(self, *, user_id: str, wstoken: str) -> list[Sem]:
        response = await sem(self._http, user_id=user_id, wstoken=wstoken)
        return parse_sem(response)

    async def course(self, *, user_id: str, wstoken: str) -> list[Course]:
        response = await course(self._http, user_id=user_id, wstoken=wstoken)
        return parse_course(response)
