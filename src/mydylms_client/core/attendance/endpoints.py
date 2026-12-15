import httpx

from mydylms_client.core.attendance.constants import ATTENDANCE_PATH
from mydylms_client.core.clients import HTTPClient


async def attendance(http: HTTPClient, *, user_id: str, wstoken: str) -> httpx.Response:
    return await http.request(
        "GET",
        ATTENDANCE_PATH,
        params={
            "wstoken": wstoken,
            "moodlewsrestformat": "json",
            "wsfunction": "local_user_attendence_custom",
            "userid": user_id,
        },
    )
