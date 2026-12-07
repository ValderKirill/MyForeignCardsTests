from myforeigncardstests.config import settings
from myforeigncardstests.db import db_words_request

import psycopg


class DbClient:
    @staticmethod
    def get_connection() -> psycopg.Connection:
        return psycopg.connect(settings.db_connection_string)

    def get_word_by_id(self, word_id: str) -> list[tuple]:
        with (self.get_connection() as conn):
            return conn.execute(db_words_request.GET_WORD_QUERY, (word_id,)
                                ).fetchall()
