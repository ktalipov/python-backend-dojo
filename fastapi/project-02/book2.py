from typing import Optional

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class Book:
    id: int
    title: str
    author: str
    description: str
    rating: int

    def __init__(
        self, id: int, title: str, author: str, description: str, rating: int
    ) -> None:
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating


class BookRequest(BaseModel):
    id: Optional[int] = Field(description="ID is not needed to create", default=None)
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    description: str = Field(min_length=1, max_length=100)
    rating: int = Field(gt=0, lt=6)

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "Title of book",
                "author": "Author of book",
                "description": "Description of book",
                "rating": 5,
            }
        }
    }


BOOKS = [
    Book(
        1,
        "Clean Code",
        "Robert C. Martin",
        "A guide to writing clean and maintainable code.",
        5,
    ),
    Book(
        2,
        "The Pragmatic Programmer",
        "Andrew Hunt",
        "Practical advice for software developers.",
        5,
    ),
    Book(
        3,
        "Design Patterns",
        "Erich Gamma et al.",
        "Common patterns in object-oriented software design.",
        4,
    ),
    Book(
        4, "Effective Java", "Joshua Bloch", "Best practices for Java programming.", 4
    ),
    Book(
        5,
        "Fluent Python",
        "Luciano Ramalho",
        "A guide to writing effective and idiomatic Python.",
        5,
    ),
]


@app.get("/books")
def get_all_books():
    return BOOKS


@app.get("/books/{book_id}")
def get_book_by_id(book_id: int):
    for book in BOOKS:
        if book.id == book_id:
            return book


@app.get("/books/")
def get_books_by_rating(book_rating: int):
    books_to_return = []
    for book in BOOKS:
        if book.rating == book_rating:
            books_to_return.append(book)
    return books_to_return


@app.post("/create-book")
def create_book(book_request: BookRequest):
    new_book = Book(**book_request.model_dump())
    BOOKS.append(find_book_id(new_book))
    return new_book


@app.put("/update_book")
def update_book(book: BookRequest):
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book.id:
            BOOKS[i] = Book(**book.model_dump())


def find_book_id(book: Book):
    book.id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1
    return book
