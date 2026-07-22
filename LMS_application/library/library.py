from .book import Book
from .member import Member


class Library:
    def __init__(self, name: str):
        self.name = name
        self.books = {}   # {book_id: Book}
        self.members = {} # {member_id: Member}

    # ---------------- Book Management --------------------
    def add_book(self, book_id, title, author, quantity=1):
        if quantity < 1:
            raise ValueError("Quantity must be at least 1")

        if book_id in self.books:
            self.books[book_id].quantity += quantity
        else:
            self.books[book_id] = Book(book_id, title, author, quantity)

    def remove_book(self, book_id):
        return self.books.pop(book_id, None)

    def list_books(self):
        return list(self.books.values())

    def search_books(self, title_query):
        query = title_query.lower()
        return [
            book for book in self.books.values()
            if query in book.title.lower()
        ]

    # --------------------- Member management --------------------
    def add_member(self, member_id, name):
        if member_id not in self.members:
            self.members[member_id] = Member(member_id, name)

    def list_members(self):
        return list(self.members.values())

    def get_member(self, member_id):
        return self.members.get(member_id)

    def get_book(self, book_id):
        return self.books.get(book_id)

    # ------------------ Borrow / Return --------------------
    def borrow_book(self, member_id, book_id):
        member = self.get_member(member_id)
        book = self.get_book(book_id)

        if not member or not book:
            return False

        return member.borrow_book(book)

    def return_book(self, member_id, book_id):
        member = self.get_member(member_id)
        book = self.get_book(book_id)

        if not member or not book:
            return False

        return member.return_book(book)