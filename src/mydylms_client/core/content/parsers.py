import httpx

from mydylms_client.core.clients import read_json
from mydylms_client.core.content.schema import Course, Docs, Sem
from mydylms_client.core.errors import InvalidResponse


def parse_sem(response: httpx.Response) -> list[Sem]:
    data = read_json(response)

    if response.status_code == 200 and isinstance(data, list):
        return [Sem.model_validate(item) for item in data]
    raise InvalidResponse("sem: invalid or expired key, or no semester data")


def parse_course(response: httpx.Response) -> list[Course]:
    data = read_json(response)

    if response.status_code == 200 and isinstance(data, list):
        return [Course.model_validate(item) for item in data]
    raise InvalidResponse("course: invalid or expired key, or no course data")


def parse_docs(response: httpx.Response) -> list[Docs]:
    data = read_json(response)

    if response.status_code == 200 and isinstance(data, list):
        return [Docs.model_validate(item) for item in data]
    raise InvalidResponse("docs: invalid or expired key, or no course docs")
