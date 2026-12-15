import httpx

from mydylms_client.core.clients import HTTPClient
from mydylms_client.core.user.constants import KEY_PATH


async def keys(http: HTTPClient, *, session_key: str, token: str) -> httpx.Response:
    return await http.request(
        "GET",
        KEY_PATH,
        params={"sesskey": session_key},
        headers={"Cookie": f"MoodleSession={token}"},
        follow_redirects=False,
    )
