from fastapi import APIRouter, Cookie, Depends

from mydylms_client.core import App
from mydylms_client.core.attendance import Attendance
from mydylms_client.core.errors import InvalidResponse
from mydylms_client.interfaces.api.deps import get_app

router = APIRouter()


@router.get("/attendance", response_model=list[Attendance])
async def fetch_attendance(
    app: App = Depends(get_app),
    features_service_key: str | None = Cookie(default=None),
    user_id: str | None = Cookie(default=None),
) -> list[Attendance]:
    """Return attendance records for the user."""
    if features_service_key is not None and user_id is not None:
        return await app.attendance.attendance(
            user_id=user_id, wstoken=features_service_key
        )
    raise InvalidResponse("attendance: invalid user_id or key")
