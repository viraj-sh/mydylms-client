import re

import httpx

from mydylms_client.core.clients import read_json
from mydylms_client.core.errors import InvalidResponse
from mydylms_client.core.user.schema import Keys, OldProfile, Profile

KEY_PATTERN = re.compile(r"[a-fA-F0-9]{32}")
PROFILE_SPAN = re.compile(r'<span\s+class=["\']profile_td2["\']>([^<]*)</span>')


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


def parse_old_profile(response: httpx.Response) -> OldProfile:
    values = [v.strip() for v in PROFILE_SPAN.findall(response.text)]
    fields = list(OldProfile.model_fields)[: len(values)]

    if any(values[: len(fields)]):
        return OldProfile(**dict(zip(fields, values)))
    raise InvalidResponse("old profile: no profile data found")


def parse_profile(response: httpx.Response) -> Profile:
    data = read_json(response)

    if (
        response.status_code == 200
        and isinstance(data, list)
        and data
        and isinstance(data[-1], dict)
    ):
        return Profile.model_validate(data[-1])
    raise InvalidResponse("profile: invalid or expired key, or no profile data")
