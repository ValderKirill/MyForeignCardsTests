GET_WORD_QUERY = """
    SELECT text, translation, category_id
    FROM words 
    WHERE id = %s
"""