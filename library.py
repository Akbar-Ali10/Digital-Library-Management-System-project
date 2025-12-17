from book import Book
from user import User

class Library:
    def __init__(self):
        self.books = []
        self.users = []

    def add_book(self, title, author, book_id, total_copies):
        book = Book(title, author, book_id, total_copies)
        self.books.append(book)

    def add_user(self, name, user_id):
        user = User(name, user_id)
        self.users.append(user)

    def search_by_title(self, title):
        return [book for book in self.books if title.lower() in book.title.lower()]

    def search_by_author(self, author):
        return [book for book in self.books if author.lower() in book.author.lower()]

    def borrow_book(self, user_id, book_id):
        user = next((u for u in self.users if u.user_id == user_id), None)
        book = next((b for b in self.books if b.book_id == book_id), None)
        if user and book and book.available_copies > 0:
            user.borrow_book(book)
            return True
        return False

    def return_book(self, user_id, book_id):
        user = next((u for u in self.users if u.user_id == user_id), None)
        book = next((b for b in self.books if b.book_id == book_id), None)
        if user and book:
            user.return_book(book)
            return True
        return False

    def view_all_books(self):
        return self.books

    def check_availability(self, book_id):
        book = next((b for b in self.books if b.book_id == book_id), None)
        return book.available_copies if book else 0