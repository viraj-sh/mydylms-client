from fastapi import Request

from mydylms_client.core import App


def get_app(request: Request) -> App:
    return request.app.state.core
