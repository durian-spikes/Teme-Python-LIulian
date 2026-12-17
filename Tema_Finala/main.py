from typing import Literal

from fastapi import FastAPI, HTTPException, Query, Response
from pydantic import BaseModel, Field

app = FastAPI(title="Book API", version="1.0.0")


class BookCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    author: str = Field(min_length=1, max_length=200)
    year: int | None = Field(default=None, ge=1, le=2100)


class Book(BookCreate):
    id: int
    read: bool = False


class BookUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    author: str | None = Field(default=None, min_length=1, max_length=200)
    year: int | None = Field(default=None, ge=1, le=2100)
    read: bool | None = None


BOOKS: list[dict] = [
    {
        "id": 1,
        "title": "Dune",
        "author": "Frank Herbert",
        "year": 1965,
        "read": False,
    },
    {
        "id": 2,
        "title": "Neuromancer",
        "author": "William Gibson",
        "year": 1984,
        "read": True,
    },
    {
        "id": 3,
        "title": "Snow Crash",
        "author": "Neal Stephenson",
        "year": 1992,
        "read": True,
    },
]


# Find a book by ID

def find_book(book_id: int) -> dict:
    for book in BOOKS:
        if book["id"] == book_id:
            return book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )


# Task 1

@app.get("/")
def home():
    return {"message": "Book API"}


@app.get("/health")
def health():
    return {"status": "ok"}


# Task 2, 5

@app.get("/books", response_model=list[Book])
def list_books(
    author: str | None = None,
    q: str | None = None,
    read: bool | None = None,
    limit: int = Query(default=50, ge=1),
    sort: Literal["id", "title"] = "id",
):
    books = BOOKS.copy()

    if author is not None:
        author_text = author.casefold()

        books = [
            book for book in books
            if author_text in book["author"].casefold()
        ]

    if q is not None:
        search_text = q.casefold()

        books = [
            book for book in books
            if search_text in book["title"].casefold()
            or search_text in book["author"].casefold()
        ]

    if read is not None:
        books = [
            book for book in books
            if book["read"] is read
        ]

    if sort == "title":
        books.sort(key=lambda book: book["title"].casefold())
    else:
        books.sort(key=lambda book: book["id"])

    return books[:limit]


# Get one book

@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    return find_book(book_id)


# Task 3

@app.post("/books", response_model=Book, status_code=201)
def create_book(book_data: BookCreate, response: Response):

    next_id = max(
        (book["id"] for book in BOOKS),
        default=0
    ) + 1

    new_book = {
        "id": next_id,
        **book_data.model_dump(),
        "read": False,
    }

    BOOKS.append(new_book)

    response.headers["Location"] = f"/books/{next_id}"

    return new_book


# Task 4

@app.patch("/books/{book_id}", response_model=Book)
def update_book(book_id: int, changes_data: BookUpdate):

    book = find_book(book_id)

    changes = changes_data.model_dump(exclude_unset=True)

    # Task 6
    
    if not changes:
        raise HTTPException(
            status_code=400,
            detail="No fields to update"
        )

    for field in ("title", "author", "read"):
        if field in changes and changes[field] is None:
            raise HTTPException(
                status_code=422,
                detail=f"{field} cannot be null"
            )

    book.update(changes)

    return book


# Task 4

@app.delete("/books/{book_id}", status_code=204)
def delete_book(book_id: int):

    book = find_book(book_id)

    BOOKS.remove(book)

    return Response(status_code=204)


# Task 6

@app.get("/stats")
def get_stats():

    total = len(BOOKS)

    read_count = sum(
        book["read"] for book in BOOKS
    )

    return {
        "total": total,
        "read": read_count,
        "unread": total - read_count,
    }


# Task 6

@app.get("/about")
def about():
    return {
        "name": "Leonte Iulian",
        "project": "Book API",
    }
