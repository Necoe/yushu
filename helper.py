

def is_isbn_or_key(word):
    """
    判断isbn or key
    """
    isbn_or_key = 'key'
    if len(word) == 13 and word.isdigit():
        isbn_or_key = 'isbn'
    unique_word = word.replace('-', '')
    if '-' in word and len(unique_word) == 10 and unique_word.isdigit():
        isbn_or_key = 'isbn'
    return isbn_or_key