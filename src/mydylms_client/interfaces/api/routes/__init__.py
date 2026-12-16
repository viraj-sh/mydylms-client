from mydylms_client.interfaces.api.routes.announcement import router as ann_router
from mydylms_client.interfaces.api.routes.attendance import router as attendance_router
from mydylms_client.interfaces.api.routes.auth import router as auth_router
from mydylms_client.interfaces.api.routes.content import router as content_router
from mydylms_client.interfaces.api.routes.system import router as system_router
from mydylms_client.interfaces.api.routes.user import router as user_router

__all__ = [
    "attendance_router",
    "auth_router",
    "content_router",
    "system_router",
    "user_router",
]
