class Book:
    def _init_(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author

    def to_dict(self):
        return {
            "id": self.book_id,
            "title": self.title,
            "author": self.author
        }