from fastapi import APIRouter, Depends

from mydylms_client.core import App
from mydylms_client.core.system import Health
from mydylms_client.interfaces.api.deps import get_app

router = APIRouter()


@router.get("/health", response_model=Health)
async def health(app: App = Depends(get_app)) -> Health:
    """Report the health of the application's shared clients"""
    return await app.system.health()
