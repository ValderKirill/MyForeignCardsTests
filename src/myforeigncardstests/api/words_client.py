from requests.cookies import RequestsCookieJar
from myforeigncardstests import endpoints
from myforeigncardstests.api import api_utils

import requests


class WordsClient:
    @staticmethod
    def add_word(
            word: str,
            translation: str,
            user_cookies: RequestsCookieJar,
            category_id: str | None = None,
            timeout: int | None = None,
            url: str | None = None) -> requests.Response:
        timeout, url = api_utils.check_timeout_and_url(endpoints.WORDS, timeout, url)

        req = {"text": word, "translation": translation}

        if category_id is not None:
            req['categoryId'] = category_id

        add_word_resp = requests.post(
            url,
            json=req,
            verify=False,
            timeout=timeout,
            cookies=user_cookies
        )

        return add_word_resp
