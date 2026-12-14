import re

import httpx

from mydylms_client.core.auth.schemas import Login
from mydylms_client.core.errors import InvalidResponse


def parse_login(response: httpx.Response, cookies: dict[str, str]) -> Login:
    if (
        "Invalid login, please try again" not in response.text
        or "Academic Status" in response.text
    ):
        user_id = (
            m.group(1)
            if (m := re.search(r"/user/profile\.php\?id=(\d+)", response.text))
            else None
        )
        sesskey = (
            m.group(1)
            if (m := re.search(r'sesskey["\'=:\s>]+([a-zA-Z0-9]{8,})', response.text))
            else None
        )
        session_token = cookies.get("MoodleSession")

        if user_id is not None and sesskey is not None and session_token is not None:
            return Login(
                user_id=user_id, session_key=sesskey, session_token=session_token
            )
    raise InvalidResponse("login: invalid username or password")
