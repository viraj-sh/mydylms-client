import httpx

from mydylms_client.core.calendar.schema import Calendar
from mydylms_client.core.clients import read_json
from mydylms_client.core.errors import InvalidResponse


def parse_calendar(response: httpx.Response) -> list[Calendar]:
    data = read_json(response)

    if (
        response.status_code == 200
        and isinstance(data, dict)
        and isinstance(data.get("events"), list)
    ):
        return [Calendar.model_validate(e) for e in data["events"]]
    raise InvalidResponse("calendar: invalid or expired key, or no events data")
