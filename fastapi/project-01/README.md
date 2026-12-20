# Project 01 — Book API with FastAPI

This small API lets you browse, add, update, and delete books. All eight routes live in [book1.py](book1.py). The app starts with five books in a Python list called `BOOKS`. Restarting the server resets the list, including when you save a code change with automatic reload enabled.

## Run the app

From the `project-01` directory, activate the existing virtual environment on macOS or Linux.

```bash
source ../.venv/bin/activate
```

If you are starting from a fresh checkout, create an environment and install the dependencies instead.

```bash
python3 -m venv ../.venv
source ../.venv/bin/activate
python -m pip install fastapi uvicorn
```

Start the development server.

```bash
python -m uvicorn book1:app --reload
```

In `book1:app`, `book1` refers to the file `book1.py`. `app` refers to the variable created by `app = FastAPI()`.

Open [Swagger UI](http://127.0.0.1:8000/docs), expand **GET /books**, click **Try it out**, then **Execute**. You should see a JSON array of five books. Press Ctrl+C in the terminal to stop the server.

## Explore the routes

| Method | Example path and query | Result |
| --- | --- | --- |
| GET | `/books` | All books |
| GET | `/books/Sapiens` | First book with this title |
| GET | `/books/category/?category=math` | Books in the math category |
| GET | `/books/author/?author=Simon%20Singh` | Books by Simon Singh |
| GET | `/books/author/Simon%20Singh?category=math` | Books matching both filters |
| POST | `/books/create_book` | Adds the book from the request body |
| PUT | `/books/update_book` | Replaces every book with the submitted title |
| DELETE | `/books/delete_book/Sapiens` | Removes the first book with this title |

Searches use `.casefold()` for case-insensitive exact matches. For example, `sapiens` matches `Sapiens`, but `sap` does not.

**Keep the slash before `?` in the two single-filter URLs.** Without it, FastAPI matches `/books/category` or `/books/author` against `/books/{book_title}` and looks for a book titled “category” or “author”.

## How FastAPI reads a request

Try this request in a second terminal while the server is running.

```bash
curl 'http://127.0.0.1:8000/books/author/Simon%20Singh?category=math'
```

Find the matching route in [book1.py](book1.py).

```python
@app.get("/books/author/{book_author}")
async def get_books_by_author_and_category(book_author: str, category: str):
    ...
```

- **Path parameter** — FastAPI takes `book_author` from the URL segment marked by `{book_author}`. The encoded space `%20` becomes a space in `Simon Singh`.
- **Query parameter** — FastAPI reads `category` from `?category=math`. It is required because the function gives it no default value. Remove the query string and try again to see a `422` validation error.
- **Request body** — The POST and PUT handlers use `Body()` to read JSON. The examples below send a book as the request body.

The first request returns a list, even though only one book matches.

```json
[
  {
    "title": "The Code Book",
    "author": "Simon Singh",
    "category": "math"
  }
]
```

## Practice creating, reading, updating, and deleting a book

Run these commands in order. Keep the title unchanged during the update because the app uses it to find the book.

```bash
base=http://127.0.0.1:8000/books

# Create a book
curl -X POST "$base/create_book" \
  -H 'Content-Type: application/json' \
  -d '{"title":"Cosmos","author":"Carl Sagan","category":"science"}'

# Read it using a lowercase title
curl "$base/cosmos"

# Replace the book and check its new category
curl -X PUT "$base/update_book" \
  -H 'Content-Type: application/json' \
  -d '{"title":"Cosmos","author":"Carl Sagan","category":"astronomy"}'
curl "$base/Cosmos"

# Delete it and check that the lookup now returns null
curl -X DELETE "$base/delete_book/Cosmos"
curl "$base/Cosmos"
```

## What to watch for

- A missing title returns `200 OK` with `null`. A filter with no matches returns `[]`.
- PUT returns the submitted JSON even if no title matched. DELETE returns `null` whether or not it removed a book. Use GET to check the result.
- The app accepts duplicate titles. The request body has no Pydantic model, so missing fields can cause errors during later searches. Include `title`, `author`, and `category` as strings.

For a next exercise, define a Pydantic `Book` model with those three fields. Use it in the POST and PUT handlers, then try submitting a book without an author in Swagger UI and inspect the validation response.
