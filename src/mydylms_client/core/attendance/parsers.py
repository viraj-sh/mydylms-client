import httpx

from mydylms_client.core.attendance.schema import Attendance
from mydylms_client.core.clients import read_json
from mydylms_client.core.errors import InvalidResponse


def parse_attendance(response: httpx.Response) -> list[Attendance]:
    data = read_json(response)

    if response.status_code == 200 and isinstance(data, list):
        return [Attendance.model_validate(item) for item in data]
    raise InvalidResponse("attendance: invalid or expired key, or no attendance data")
