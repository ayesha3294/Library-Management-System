from pydantic import BaseModel
from typing import Optional

class BookCreate(BaseModel):
    name: str
    isbn: str
    category: str
    count: int

class BookUpdate(BaseModel):
    name: Optional[str]
    category: Optional[str]
    count: Optional[int]

class BookResponse(BookCreate):
    id: int

    class Config:
        from_attributes = True

