import sys


def run() -> None:
    try:
        import uvicorn
    except ModuleNotFoundError as exc:
        if exc.name == "uvicorn":
            sys.exit(
                "Missing API server dependency. Install: "
                "uv pip install 'mydylms-client[api]' uvicorn"
            )
        raise
    try:
        from mydylms_client.core.config import Settings
        from mydylms_client.interfaces.api.app import app
    except ModuleNotFoundError as exc:
        if exc.name == "uvicorn":
            sys.exit(
                "Missing API server dependency. Install: "
                "uv pip install 'mydylms-client[api]'"
            )
        raise

    settings = Settings()
    uvicorn.run(app, host=settings.api_host, port=settings.api_port)
