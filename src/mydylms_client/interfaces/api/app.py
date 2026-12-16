from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from mydylms_client import __version__
from mydylms_client.core import App, Settings
from mydylms_client.interfaces.api.errors import register_exception_handlers
from mydylms_client.interfaces.api.routes import (
    ann_router,
    attendance_router,
    auth_router,
    content_router,
    system_router,
    user_router,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    core = App(Settings())
    await core.start()
    app.state.core = core
    try:
        yield
    finally:
        await core.close()


def create_app() -> FastAPI:
    app = FastAPI(title="mydylms-client", version=__version__, lifespan=lifespan)
    app.add_middleware(
        CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
    )
    register_exception_handlers(app)
    app.include_router(system_router, prefix="/api", tags=["system"])
    app.include_router(auth_router, prefix="/api/auth", tags=["auth"])
    app.include_router(user_router, prefix="/api/user", tags=["user"])
    app.include_router(attendance_router, prefix="/api", tags=["attendance"])
    app.include_router(content_router, prefix="/api/content", tags=["content"])
    app.include_router(ann_router, prefix="/api", tags=["announcement"])
    return app


app = create_app()
