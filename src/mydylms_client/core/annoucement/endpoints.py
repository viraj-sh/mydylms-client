import httpx

from mydylms_client.core.annoucement.constants import ANNOUCEMENT_PATH
from mydylms_client.core.clients import HTTPClient


async def announcement(
    http: HTTPClient, *, user_id: str, wstoken: str
) -> httpx.Response:
    return await http.request(
        "GET",
        ANNOUCEMENT_PATH,
        params={
            "wstoken": wstoken,
            "moodlewsrestformat": "json",
            "wsfunction": "local_user_announcements_custom",
            "userid": user_id,
        },
    )


async def all_announcement(
    http: HTTPClient, *, user_id: str, wstoken: str
) -> httpx.Response:
    return await http.request(
        "GET",
        ANNOUCEMENT_PATH,
        params={
            "wstoken": wstoken,
            "moodlewsrestformat": "json",
            "wsfunction": "local_user_announcementsall_custom",
            "userid": user_id,
        },
    )
