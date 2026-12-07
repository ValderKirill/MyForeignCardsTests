from myforeigncardstests.config import settings


def check_timeout_and_url(
        endpoint: str,
        timeout: int | None = None,
        url: str | None = None) -> tuple[int, str]:
    if timeout is None:
        timeout = settings.request_timeout

    if url is None:
        url = settings.base_url + endpoint

    return timeout, url
