from myforeigncardstests.config import settings
from db import db_words_request

import psycopg

class DbUtils:

    def get_connection(self):
        return psycopg.connect(settings.db_connection_string)

    def get_word_request(self, word_id: str):
        with (self.get_connection() as conn):
            return conn.execute(db_words_request.GET_WORD_QUERY, (word_id,)
                                ).fetchall()
