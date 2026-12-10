from repository.book_repository import BookRepository
from schema import BookCreate
from model.books import Books
class BookService:
    def __init__(self):
        self.book_repository = BookRepository()

    def add_book(self, book: BookCreate):
        model = Books(**book.model_dump())
        self.book_repository.addbook(model)
        return model