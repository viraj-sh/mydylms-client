from mydylms_client.core.annoucement.endpoints import announcement
from mydylms_client.core.annoucement.parsers import parse_announcement
from mydylms_client.core.annoucement.schema import Announcement
from mydylms_client.core.clients import HTTPClient


class AnnouncementService:
    def __init__(self, http: HTTPClient):
        self._http = http

    async def announcement(self, user_id: str, wstoken: str) -> list[Announcement]:
        response = await announcement(self._http, user_id=user_id, wstoken=wstoken)
        return parse_announcement(response)
