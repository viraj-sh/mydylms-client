from mydylms_client.core.clients import HTTPClient
from mydylms_client.core.system.schema import Health


class SystemService:
    def __init__(self, http: HTTPClient, started: bool = False):
        self._started = started
        self._http = http

    async def health(self) -> Health:
        http_ok = self._started and self._http.is_started
        return Health(http=http_ok)
