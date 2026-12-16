from fastapi import APIRouter, Cookie, Depends

from mydylms_client.core import App
from mydylms_client.core.content import Course, Sem
from mydylms_client.core.errors import InvalidResponse
from mydylms_client.interfaces.api.deps import get_app

router = APIRouter()


@router.get("/current-course", response_model=list[Sem])
async def fetch_current_course(
    app: App = Depends(get_app),
    user_id: str | None = Cookie(default=None),
    features_service_key: str | None = Cookie(default=None),
) -> list[Sem]:
    if user_id is not None and features_service_key is not None:
        return await app.content.sem(user_id=user_id, wstoken=features_service_key)
    raise InvalidResponse("current_course: invalid user id or key")


@router.get("/course", response_model=list[Course])
async def fetch_course(
    app: App = Depends(get_app),
    user_id: str | None = Cookie(default=None),
    features_service_key: str | None = Cookie(default=None),
) -> list[Course]:
    if user_id is not None and features_service_key is not None:
        return await app.content.course(user_id=user_id, wstoken=features_service_key)
    raise InvalidResponse("course: invalid user_id or key")
