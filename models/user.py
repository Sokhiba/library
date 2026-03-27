class User:
    def __init__(self, name, user_id, borrowed_books=None):
        self.name = name
        self.user_id = user_id
        self.borrowed_books = borrowed_books or []

    def borrow_book(self, book_id):
        self.borrowed_books.append(book_id)

    def return_book(self, book_id):
        if book_id in self.borrowed_books:
            self.borrowed_books.remove(book_id)

    def to_dict(self):
        return {
            "name": self.name,
            "user_id": self.user_id,
            "borrowed_books": self.borrowed_books
        }

    @staticmethod
    def from_dict(data):
        return User(
            data["name"],
            data["user_id"],
            data["borrowed_books"]
        )

    def __str__(self):
        return f"[{self.user_id}] {self.name} | Books: {len(self.borrowed_books)}"