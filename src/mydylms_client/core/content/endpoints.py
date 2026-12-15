import httpx

from mydylms_client.core.clients import HTTPClient
from mydylms_client.core.content.constants import COURSE_PATH, DOCS_PATH, SEM_PATH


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


async def course(http: HTTPClient, *, user_id: str, wstoken: str) -> httpx.Response:
    return await http.request(
        "GET",
        COURSE_PATH,
        params={
            "wstoken": wstoken,
            "moodlewsrestformat": "json",
            "wsfunction": "core_enrol_get_users_courses",
            "userid": user_id,
        },
    )


async def docs(
    http: HTTPClient, *, course_id: str, wstoken: str, token: str
) -> httpx.Response:
    return await http.request(
        "GET",
        DOCS_PATH,
        params={
            "wstoken": wstoken,
            "moodlewsrestformat": "json",
            "wsfunction": "core_course_get_contents",
            "courseid": course_id,
        },
        headers={"Cookie": f"MoodleSession={token}"},
    )
