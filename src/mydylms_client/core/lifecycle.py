from contextlib import AsyncExitStack
from dataclasses import dataclass

from mydylms_client.core.clients import HTTPClient
from mydylms_client.core.config import Settings


@dataclass
class Resources:
    http: HTTPClient


async def start(config: Settings, stack: AsyncExitStack) -> Resources:
    http = HTTPClient(config)
    await http.start()
    stack.push_async_callback(http.close)
    return Resources(http=http)
