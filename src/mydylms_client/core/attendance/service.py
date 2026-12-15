from mydylms_client.core.attendance.endpoints import attendance
from mydylms_client.core.attendance.parsers import parse_attendance
from mydylms_client.core.attendance.schema import Attendance
from mydylms_client.core.clients import HTTPClient


class AttendanceService:
    def __init__(self, http: HTTPClient):
        self._http = http

    async def attendance(self, user_id: str, wstoken: str) -> list[Attendance]:
        response = await attendance(self._http, user_id=user_id, wstoken=wstoken)
        return parse_attendance(response)
