from myforeigncardstests.api.login_client import LoginClient
from myforeigncardstests.config import settings

import pytest
import requests

@pytest.fixture()
def login() -> requests.Response:
    response = LoginClient.login(settings.admin_login, settings.admin_password)
    assert response.status_code == 200, "Authorization"
    return response