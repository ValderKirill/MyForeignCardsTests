from myforeigncardstests.config import settings
from myforeigncardstests import endpoints
from db.db_utils import DbUtils

import pytest
import requests
import random
import string

@pytest.mark.api
def test_duck():
    url = "https://api.duckduckgo.com/?q=python+programming&format=json"

    response = requests.get(url)
    body = response.json()

    assert response.status_code == 202
    assert 'Python' in body['AbstractText']

@pytest.mark.my_api
def test_authorization():
    url = settings.base_url + endpoints.LOGIN

    response = requests.post(
        url,
        json={"login": settings.admin_login, "password": settings.admin_password},
        verify=False,
        timeout=settings.request_timeout)

    assert response.status_code == 200

@pytest.mark.my_api
def test_authorization_wrong_password():
    url = settings.base_url + endpoints.LOGIN

    response = requests.post(
        url,
        json={"login": settings.admin_login, "password": "No_Admin"},
        verify=False,
        timeout=settings.request_timeout)

    assert response.status_code == 401

@pytest.mark.my_api
def test_add_word(authorization):
    url = settings.base_url + endpoints.WORDS

    word = ''.join(random.choices(string.ascii_letters, k=10))
    translation = ''.join(random.choices(string.ascii_letters, k=10))
    category_id = settings.base_category
    add_word_resp = requests.post(
        url,
        json={"text": word, "translation": translation, "categoryId": category_id},
        verify=False,
        timeout=settings.request_timeout,
        cookies=authorization.cookies
    )

    assert add_word_resp.status_code == 201, "Add word status"

    word_id = add_word_resp.headers['Location'].split('/')[-1]
    db_result = DbUtils().get_word_request(word_id)

    assert len(db_result) == 1, "Only one word in db is exist"
    assert db_result[0][1:3] == (word, translation), "Check word content"

# Авторизация под админом / получили ключ
# Добавление слова через апи / слово есть в бд
# Редактирование слова / слово поменялось
# Удаление слова / слово удалилось
