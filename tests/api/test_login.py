from myforeigncardstests.config import settings
from myforeigncardstests.api.login_client import LoginClient

import pytest

@pytest.mark.login
def test_authorization():
    response = LoginClient.login(settings.admin_login, settings.admin_password)
    assert response.status_code == 200

@pytest.mark.login
def test_authorization_wrong_password():
    response = LoginClient.login(settings.admin_login, settings.fake_password)
    assert response.status_code == 401
