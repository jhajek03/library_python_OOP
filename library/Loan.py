from dataclasses import dataclass
from datetime import date
from . import User
from . import Book


@dataclass(frozen=True, slots=True)
class Loan:
    user: User
    book: Book
    date: date
