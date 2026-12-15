import httpx

from mydylms_client.core.clients import HTTPClient
from mydylms_client.core.content.constants import SEM_PATH


async def sem(http: HTTPClient, *, user_id: str, wstoken: str) -> httpx.Response:
    return await http.request(
        "GET",
        SEM_PATH,
        params={
            "wstoken": wstoken,
            "moodlewsrestformat": "json",
            "wsfunction": "local_user_courses_custom",
            "userid": user_id,
        },
    )
