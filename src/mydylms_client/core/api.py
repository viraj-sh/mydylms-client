from contextlib import AsyncExitStack

from mydylms_client.core import lifecycle
from mydylms_client.core.annoucement import AnnouncementService
from mydylms_client.core.attendance import AttendanceService
from mydylms_client.core.auth import AuthService
from mydylms_client.core.calendar import CalendarService
from mydylms_client.core.config import Settings
from mydylms_client.core.content import ContentService
from mydylms_client.core.errors import AppNotStarted
from mydylms_client.core.system import SystemService
from mydylms_client.core.user import UserService


class App:
    def __init__(self, config: Settings | None = None) -> None:
        self.config = config or Settings()
        self._stack = AsyncExitStack()
        self._started = False

        self._system: SystemService | None = None
        self._auth: AuthService | None = None
        self._user: UserService | None = None
        self._calendar: CalendarService
        self._attendance: AttendanceService | None = None
        self._announcement: AnnouncementService | None = None
        self._content: ContentService | None = None

    @property
    def system(self) -> SystemService:
        if not self._started or self._system is None:
            raise AppNotStarted("App not started")
        return self._system

    @property
    def auth(self) -> AuthService:
        if not self._started or self._auth is None:
            raise AppNotStarted("App not started")
        return self._auth

    @property
    def user(self) -> UserService:
        if not self._started or self._user is None:
            raise AppNotStarted("App not started")
        return self._user

    @property
    def calendar(self) -> CalendarService:
        if not self._started or self._calendar is None:
            raise AppNotStarted("App not started")
        return self._calendar

    @property
    def attendance(self) -> AttendanceService:
        if not self._started or self._attendance is None:
            raise AppNotStarted("App not started")
        return self._attendance

    @property
    def announcement(self) -> AnnouncementService:
        if not self._started or self._announcement is None:
            raise AppNotStarted("App not started")
        return self._announcement

    @property
    def content(self) -> ContentService:
        if not self._started or self._content is None:
            raise AppNotStarted("App not started")
        return self._content

    async def start(self) -> App:
        if self._started:
            return self
        else:
            try:
                res = await lifecycle.start(self.config, self._stack)
            except BaseException:
                await self._stack.aclose()
                raise

        self._http = res.http
        self._started = True

        self._system = SystemService(res.http, self._started)
        self._auth = AuthService(res.http)
        self._user = UserService(res.http)
        self._calendar = CalendarService(res.http)
        self._attendance = AttendanceService(res.http)
        self._announcement = AnnouncementService(res.http)
        self._content = ContentService(res.http)

        return self

    async def close(self) -> None:
        if self._started:
            self._started = False
            await self._stack.aclose()
