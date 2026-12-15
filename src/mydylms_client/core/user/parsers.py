import re

import httpx

from mydylms_client.core.errors import InvalidResponse
from mydylms_client.core.user.schema import Keys

KEY_PATTERN = re.compile(r"[a-fA-F0-9]{32}")


def parse_keys(response: httpx.Response) -> Keys:
    found = KEY_PATTERN.findall(response.text)
    key = (found + [None] * 3)[:3]

    if response.status_code == 200 and any(key):
        return Keys(
            web_service_key=key[0],
            features_service_key=key[1],
            service_key=key[2],
        )
    raise InvalidResponse("keys: no security keys found")
