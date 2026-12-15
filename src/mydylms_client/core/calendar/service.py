from mydylms_client.core.calendar import Calendar
from mydylms_client.core.calendar.endpoints import calendar
from mydylms_client.core.calendar.parsers import parse_calendar
from mydylms_client.core.clients import HTTPClient


class CalendarService:
    def __init__(self, http: HTTPClient):
        self._http = http

    async def calendar(self, *, wstoken: str) -> list[Calendar]:
        response = await calendar(self._http, wstoken=wstoken)
        return parse_calendar(response)
