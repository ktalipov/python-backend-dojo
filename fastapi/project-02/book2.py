from fastapi import FastAPI, Body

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


@app.post("/create-book")
def create_book(book_request=Body()):
    BOOKS.append(book_request)
    return book_request
