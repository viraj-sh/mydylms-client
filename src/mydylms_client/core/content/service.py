from mydylms_client.core.clients import HTTPClient
from mydylms_client.core.content.endpoints import course, docs, sem
from mydylms_client.core.content.parsers import parse_course, parse_docs, parse_sem
from mydylms_client.core.content.schema import Course, Docs, Sem


class ContentService:
    def __init__(self, http: HTTPClient):
        self._http = http

    async def sem(self, *, user_id: str, wstoken: str) -> list[Sem]:
        response = await sem(self._http, user_id=user_id, wstoken=wstoken)
        return parse_sem(response)

    async def course(self, *, user_id: str, wstoken: str) -> list[Course]:
        response = await course(self._http, user_id=user_id, wstoken=wstoken)
        return parse_course(response)

    async def docs(self, *, course_id: str, wstoken: str, token: str) -> list[Docs]:
        response = await docs(
            self._http, course_id=course_id, wstoken=wstoken, token=token
        )
        print(response.json())
        return parse_docs(response)
