import httpx

from mydylms_client.core.annoucement.schema import Announcement
from mydylms_client.core.clients import read_json
from mydylms_client.core.errors import InvalidResponse


def parse_announcement(response: httpx.Response) -> list[Announcement]:
    data = read_json(response)

    if response.status_code == 200 and isinstance(data, list):
        return [Announcement.model_validate(item) for item in data]
    raise InvalidResponse(
        "annoucement: invalid or expired key, or no announcement data"
    )
