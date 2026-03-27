from models.book import Book
from models.user import User

class Library:
    def __init__(self):
        self.books = []
        self.users = []

    # -------- BOOK METHODS --------
    def add_book(self, book):
        self.books.append(book)

    def find_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    # -------- USER METHODS --------
    def add_user(self, user):
        self.users.append(user)

    def find_user(self, user_id):
        for user in self.users:
            if user.user_id == user_id:
                return user
        return None