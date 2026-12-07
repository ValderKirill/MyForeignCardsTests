from myforeigncardstests import endpoints
from myforeigncardstests.api import api_utils

import requests


class LoginClient:
    @staticmethod
    def login(login: str,
            password: str,
            timeout: int | None = None,
            url: str | None = None) -> requests.Response:
        timeout, url = api_utils.check_timeout_and_url(endpoints.LOGIN, timeout, url)

        response = requests.post(
            url,
            json={"login": login,
                  "password": password},
            verify=False,
            timeout=timeout)

        return response