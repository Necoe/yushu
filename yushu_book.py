from https import HTTP


class YuShuBook:
    isbn_url = 'https://openlibrary.org/isbn/{}.json'
    keyword_url = 'https://openlibrary.org/search.json?q={}'


    @classmethod
    def search_by_isbn(cls, isbn):
        url = YuShuBook.isbn_url.format(isbn)
        result = HTTP.get(url)
        # url = self.isbn_url
        return result
    
    @classmethod
    def search_by_keyword(cls, keyword):
        url = YuShuBook.isbn_url.format(keyword)
        result = HTTP.get(url)
        # url = self.isbn_url
        return result