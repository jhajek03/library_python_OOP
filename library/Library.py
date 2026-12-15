from datetime import date
from . import Book
from . import User
from . import Loan


class Library:
    def __init__(self):
        self.books = []
        self.users = []

    def add_book(self, title: str, author: str, pages: int, price: float):
        book = Book(title, author, pages, price)
        self.books.append(book)

    def add_user(self, user: User):
        self.users.append(user)

    def get_book(self, title: str):
        for book in self.books:
            if book.title == title:
                return book

        return False

    def loan_book(self, book: Book, user: User):
        if book in self.books and book.isAvailable:
            curr_date = date.today()
            loan = Loan(user, book, curr_date)

            if (user.add_loaned_book(loan)):
                book.isAvailable = False
        else:
            print("Book not available.")

    def return_book(self, book: Book, user: User):
        if book in self.books:
            if user.return_rented_book(book):
                book.isAvailable = True
        else:
            print("Something went wrong.")



