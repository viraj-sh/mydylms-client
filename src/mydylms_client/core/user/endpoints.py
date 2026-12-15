import httpx

from mydylms_client.core.clients import HTTPClient
from mydylms_client.core.user.constants import KEY_PATH, OLD_PROFILE_PATH, PROFILE_PATH


async def keys(http: HTTPClient, *, session_key: str, token: str) -> httpx.Response:
    return await http.request(
        "GET",
        KEY_PATH,
        params={"sesskey": session_key},
        headers={"Cookie": f"MoodleSession={token}"},
        follow_redirects=False,
    )


async def old_profile(http: HTTPClient, *, user_id: str, token: str) -> httpx.Response:
    return await http.request(
        "GET",
        OLD_PROFILE_PATH,
        params={"id": user_id},
        headers={"Cookie": f"MoodleSession={token}"},
    )


async def profile(
    http: HTTPClient, *, wstoken: str, user_id: str, token: str
) -> httpx.Response:
    return await http.request(
        "GET",
        PROFILE_PATH,
        params={
            "wstoken": wstoken,
            "moodlewsrestformat": "json",
            "wsfunction": "local_user_details_custom",
            "userid": user_id,
        },
        headers={"Cookie": f"MoodleSession={token}"},
    )
