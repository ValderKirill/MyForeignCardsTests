from myforeigncardstests.api.words_client import WordsClient
from myforeigncardstests.db.db_client import DbClient
from myforeigncardstests.utils import string_utils

import pytest

@pytest.mark.word
def test_add_word_without_category(login):
    word = string_utils.get_random_string(10)
    translation = string_utils.get_random_string(10)

    add_word_resp = WordsClient.add_word(word, translation, login.cookies)
    assert add_word_resp.status_code == 201, "Add word status"

    word_id = add_word_resp.headers['Location'].split('/')[-1]
    db_result = DbClient().get_word_by_id(word_id)

    assert len(db_result) == 1, "Expected exactly one word in the database"
    assert db_result[0] == (word, translation, None), "Check word content"