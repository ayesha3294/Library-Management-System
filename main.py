from fastapi import FastAPI
from model.books import Books
from database import engine,Base
from routers.book_controller import router

Base.metadata.create_all(engine)
app = FastAPI(title="Library Management System")

app.include_router(router)
