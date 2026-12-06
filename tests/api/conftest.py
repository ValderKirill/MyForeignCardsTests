from myforeigncardstests.config import settings
from myforeigncardstests import endpoints

import pytest
import requests

@pytest.fixture()
def authorization():
    url = settings.base_url + endpoints.LOGIN

    response = requests.post(
        url,
        json={"login": settings.admin_login,
              "password": settings.admin_password},
        verify=False,
        timeout=settings.request_timeout)

    assert response.status_code == 200, "Authorization"
    return response