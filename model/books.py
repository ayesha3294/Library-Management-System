from sqlalchemy import Integer, String, Column
from database import Base
class Books(Base):
    __tablename__ = 'books'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50))
    isbn = Column(String(50), unique=True, nullable=False)
    category = Column(String(100))
    count = Column(Integer)