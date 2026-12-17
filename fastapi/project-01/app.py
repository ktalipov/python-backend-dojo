from fastapi import FastAPI

app = FastAPI()


BOOKS = [
    {
        "title": "A Brief History of Time",
        "author": "Stephen Hawking",
        "category": "science",
    },
    {
        "title": "The Selfish Gene",
        "author": "Richard Dawkins",
        "category": "science",
    },
    {
        "title": "Sapiens",
        "author": "Yuval Noah Harari",
        "category": "history",
    },
    {
        "title": "How Not to Be Wrong",
        "author": "Jordan Ellenberg",
        "category": "math",
    },
    {
        "title": "The Code Book",
        "author": "Simon Singh",
        "category": "math",
    },
]


@app.get("/books")
async def get_books():
    return BOOKS


@app.get("/books/{book_title}")
async def get_book_by_title(book_title):
    for book in BOOKS:
        if book["title"].casefold() == book_title.casefold():
            return book


@app.get("/books/")
async def get_book_by_query(category: str):
    books_to_return = []
    for book in BOOKS:
        print(book["category"])
        if book["category"].casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return


@app.get("/books/author/{book_author}")
async def get_books_by_author_and_category(book_author: str, category: str):
    books_to_return = []
    for book in BOOKS:
        if (
            book["author"].casefold() == book_author.casefold()
            and book["category"].casefold() == category.casefold()
        ):
            books_to_return.append(book)
    return books_to_return
