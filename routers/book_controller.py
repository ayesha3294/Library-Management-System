from fastapi import APIRouter,status
from service.book_service import BookService
from schema import BookCreate

router = APIRouter(prefix="/books", tags=["books"])
@router.post("/books", status_code=status.HTTP_201_CREATED)
def addbook(book: BookCreate):
    book_service = BookService()
    return book_service.add_book(book)


