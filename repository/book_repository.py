from database import sessionLocal
from schema import BookCreate, BookUpdate, BookResponse
from model.books import Books



class BookRepository:
    def __init__(self):
        self.sessionLocal = sessionLocal()

    def addbook(self, book: BookCreate):
        self.sessionLocal.add(book)
        self.sessionLocal.commit()
        self.sessionLocal.flush()
        return self.sessionLocal.refresh(book)

    # def updatebook(self,isbn: str, book_dict: dict):
    #     book_obj = self.sessionLocal.query(Books).filter(Books.isbn == isbn).first()
    #     if not book_obj:
    #         return
    #     for key, value in book_dict.items():
    #         setattr(book_obj, key, value)
    #     self.sessionLocal.commit()
    #     self.sessionLocal.flush()
    #     return book_obj
