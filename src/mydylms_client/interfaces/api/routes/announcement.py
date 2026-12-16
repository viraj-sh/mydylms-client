from fastapi import APIRouter, Cookie, Depends

from mydylms_client.core import App
from mydylms_client.core.annoucement import Announcement
from mydylms_client.core.errors import InvalidResponse
from mydylms_client.interfaces.api.deps import get_app

router = APIRouter()


@router.get("/announcement", response_model=list[Announcement])
async def fetch_announcement(
    app: App = Depends(get_app),
    user_id: str | None = Cookie(default=None),
    features_service_key: str | None = Cookie(default=None),
) -> list[Announcement]:
    """Return announcements for the user."""
    if user_id is not None and features_service_key is not None:
        return await app.announcement.announcement(
            user_id=user_id, wstoken=features_service_key
        )
    raise InvalidResponse("annoucement: invalid user_id or key")


@router.get("/announcement/all", response_model=list[Announcement])
async def fetch_all_announcement(
    app: App = Depends(get_app),
    user_id: str | None = Cookie(default=None),
    features_service_key: str | None = Cookie(default=None),
) -> list[Announcement]:
    """Return all announcements for the user."""
    if user_id is not None and features_service_key is not None:
        return await app.announcement.all_announcement(
            user_id=user_id, wstoken=features_service_key
        )
    raise InvalidResponse("annoucement: invalid user_id or key")
