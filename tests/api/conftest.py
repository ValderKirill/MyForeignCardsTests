import allure

from myforeigncardstests.api.login_client import LoginClient
from myforeigncardstests.config import settings

import pytest
import requests


@pytest.fixture()
def login() -> requests.Response:
    with allure.step("[PREPARE] Login"):
        response = LoginClient.login(settings.admin_login, settings.admin_password)

        with allure.step("[ASSERT] Check response code"):
            assert response.status_code == 200, "Authorization"

        return response