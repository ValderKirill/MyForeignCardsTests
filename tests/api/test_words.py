from myforeigncardstests.api.words_client import WordsClient
from myforeigncardstests.db.db_client import DbClient
from myforeigncardstests.utils import string_utils

import pytest
import allure


pytestmark = [
    pytest.mark.word,
    allure.parent_suite("API"),
    allure.epic("Vocabulary"),
    allure.feature("Word management"),
    allure.story("Adding words")
]


@allure.title("Add word without category")
def test_add_word_without_category(login):

    with allure.step("Generate data"):
        word = string_utils.get_random_string(10)
        translation = string_utils.get_random_string(10)

        allure.attach(
            f"Word: {word}\nTranslation: {translation}",
            name="Generated word",
            attachment_type=allure.attachment_type.TEXT
        )

    with allure.step("[API] Add word"):
        add_word_resp = WordsClient.add_word(word, translation, login.cookies)

        with allure.step("[ASSERT] Check response status"):
            assert add_word_resp.status_code == 201, "Add word status"

        word_id = add_word_resp.headers['Location'].split('/')[-1]

    with allure.step("[DB] Check added word"):
        db_result = DbClient().get_word_by_id(word_id)

        with allure.step("[ASSERT] Check word in BD"):
            assert len(db_result) == 1, "Expected exactly one word in the database"
            assert db_result[0] == (word, translation, None), "Check word content"