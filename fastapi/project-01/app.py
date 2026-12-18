from fastapi import FastAPI, Body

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


@app.get("/books/category/")
async def get_books_by_category(category: str):
    books_to_return = []
    for book in BOOKS:
        if book["category"].casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return


@app.get("/books/author/")
async def get_books_by_author(author: str):
    books_to_return = []
    for book in BOOKS:
        if book["author"].casefold() == author.casefold():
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


@app.post("/books/create_book")
async def create_book(new_book=Body()):
    BOOKS.append(new_book)
    return new_book


@app.put("/books/update_book")
async def update_book(updated_book=Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i]["title"].casefold() == updated_book["title"].casefold():
            BOOKS[i] = updated_book
    return updated_book


@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i]["title"].casefold() == book_title.casefold():
            BOOKS.pop(i)
            break
