
class Member:

    def __init__(self, name, max_books):
        self.name = name
        self.max_books = max_books
        self.borrowed_books = []

    def borrow_book(self, book):
        if len(self.borrowed_books) < self.max_books and book.available:
            self.borrowed_books.append(book)
            book.available = False
            return True
        return False

    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            book.available = True
            return True
        return False
