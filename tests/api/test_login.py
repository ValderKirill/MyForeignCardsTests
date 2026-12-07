import allure

from myforeigncardstests.config import settings
from myforeigncardstests.api.login_client import LoginClient

import pytest


pytestmark = [
    pytest.mark.login,
    allure.parent_suite("API"),
    allure.epic("Login"),
]


@allure.title("Login with good creds")
def test_login():
    with allure.step("[API] Login"):
        response = LoginClient.login(settings.admin_login, settings.admin_password)

        with allure.step("[ASSERT] Check response code"):
            assert response.status_code == 200

@allure.title("Login with wrong password")
def test_login_wrong_password():
    with allure.step("[API] Login with wrong password"):
        response = LoginClient.login(settings.admin_login, settings.fake_password)

        with allure.step("[ASSERT] Check response code"):
            assert response.status_code == 401
