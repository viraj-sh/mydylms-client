import httpx

from mydylms_client.core.calendar.constants import CALENDAR_PATH
from mydylms_client.core.clients import HTTPClient


async def calendar(http: HTTPClient, *, wstoken: str) -> httpx.Response:
    return await http.request(
        "GET",
        CALENDAR_PATH,
        params={
            "wstoken": wstoken,
            "moodlewsrestformat": "json",
            "wsfunction": "core_calendar_get_calendar_events",
        },
    )
