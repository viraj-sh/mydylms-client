from mydylms_client.interfaces.api.routes.auth import router as auth_router
from mydylms_client.interfaces.api.routes.system import router as system_router
from mydylms_client.interfaces.api.routes.user import router as user_router

__all__ = ["auth_router", "system_router", "user_router"]
