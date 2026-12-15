from . import Library
from . import Loan
from . import Book

class User:
    def __init__(self, library: Library, name: str, born: int, email: str, phone_number: str):
        self.library = library
        self.name = name
        self.born = born
        self.email = email
        self.phone_number = phone_number
        self.loaned_books = []

    def add_loaned_book(self, loan: Loan):
        if sum(self.loaned_books) >= 3:
            print("the limit for loaned books exceeded.")
            return False

        if not loan.book.isAvailable():
            print("Book is already loaned.")
            return False

        self.loaned_books.append(loan)
        return True

    def return_rented_book(self, book: Book) -> bool:
        removed = False

        for loan in self.loaned_books:
            if loan.book == book:
                self.loaned_books.remove(loan)
                removed = True
                break

        if removed:
            print("Book successfully returned")

        return removed

    #printloanedbooks


