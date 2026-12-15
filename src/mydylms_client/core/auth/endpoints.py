import httpx

from mydylms_client.core.auth.constants import LOGIN_PATH, LOGOUT_PATH
from mydylms_client.core.clients import HTTPClient


async def login(
    http: HTTPClient, *, username: str, password: str
) -> tuple[httpx.Response, dict[str, str]]:
    response = await http.request(
        "POST",
        LOGIN_PATH,
        data={
            "uname_static": username,
            "username": username,
            "uname": username,
            "password": password,
        },
        follow_redirects=False,
        idempotent=False,
    )
    cookies: dict[str, str] = dict(response.cookies)

    for _ in range(10):
        nxt = response.next_request
        if nxt is None:
            break
        response = await http.request(
            nxt.method,
            str(nxt.url),
            headers={"Cookie": "; ".join(f"{k}={v}" for k, v in cookies.items())},
            follow_redirects=False,
        )
        cookies.update(response.cookies)

    return response, cookies


async def logout(http: HTTPClient, *, session_key: str, token: str) -> httpx.Response:
    return await http.request(
        "GET",
        LOGOUT_PATH,
        params={"sesskey": session_key},
        headers={"Cookie": f"MoodleSession={token}"},
        follow_redirects=False,
    )
