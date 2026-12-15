
class Book:
    def __init__(self, title, author, pages, price):
        self.title = title
        self.author = author
        self.pages = pages
        self.price = price
        self._isAvailable = False

    @property
    def isAvailable(self):
        return self._isAvailable

    @isAvailable.setter
    def isAvailable(self, value):
        self._isAvailable = value