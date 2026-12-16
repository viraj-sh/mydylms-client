from fastapi import APIRouter, Cookie, Depends

from mydylms_client.core import App
from mydylms_client.core.errors import InvalidResponse
from mydylms_client.core.user import Profile
from mydylms_client.interfaces.api.deps import get_app

router = APIRouter()


@router.get("/profile", response_model=Profile)
async def fetch_profile(
    app: App = Depends(get_app),
    features_service_key: str | None = Cookie(default=None),
    user_id: str | None = Cookie(default=None),
) -> Profile:
    """Return the user's profile using cookie credentials."""
    if features_service_key is not None and user_id is not None:
        return await app.user.profile(wstoken=features_service_key, user_id=user_id)
    raise InvalidResponse("profile: invalid user id or key")
