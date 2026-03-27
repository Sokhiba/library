import json
from models.library import Library
from models.book import Book
from models.user import User

DATA_FILE = "data/data.json"

class LibraryService:
    def __init__(self):
        self.library = Library()
        self.load_data()

    def load_data(self):
        try:
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
                self.library.books = [Book.from_dict(b) for b in data.get("books", [])]
                self.library.users = [User.from_dict(u) for u in data.get("users", [])]
        except FileNotFoundError:
            pass

    def save_data(self):
        data = {
            "books": [b.to_dict() for b in self.library.books],
            "users": [u.to_dict() for u in self.library.users]
        }
        with open(DATA_FILE, "w") as f:
            json.dump(data, f, indent=4)

    # -------- BOOK --------
    def add_book(self, title, author):
        book_id = len(self.library.books) + 1
        book = Book(title, author, book_id)
        self.library.add_book(book)
        self.save_data()
        print("Book added!")

    def show_books(self):
        for book in self.library.books:
            print(book)

    # -------- USER --------
    def add_user(self, name):
        user_id = len(self.library.users) + 1
        user = User(name, user_id)
        self.library.add_user(user)
        self.save_data()
        print("User added!")

    def show_users(self):
        for user in self.library.users:
            print(user)

    # -------- BORROW --------
    def borrow_book(self, user_id, book_id):
        user = self.library.find_user(user_id)
        book = self.library.find_book(book_id)

        if not user or not book:
            print("User or Book not found!")
            return

        if not book.is_available:
            print("Book already borrowed!")
            return

        book.is_available = False
        user.borrow_book(book_id)
        self.save_data()
        print("Book borrowed!")

    # -------- RETURN --------
    def return_book(self, user_id, book_id):
        user = self.library.find_user(user_id)
        book = self.library.find_book(book_id)

        if not user or not book:
            print("User or Book not found!")
            return

        book.is_available = True
        user.return_book(book_id)
        self.save_data()
        print("Book returned!")