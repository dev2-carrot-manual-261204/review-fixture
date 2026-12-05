"""A small, in-memory library catalog for the dev trial fixture."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Book:
    title: str
    author: str
    pages: int


def books_by_author(books: list[Book], author: str) -> list[Book]:
    name = author.strip().casefold()
    return sorted(
        (book for book in books if book.author.casefold() == name),
        key=lambda book: book.title.casefold(),
    )


def total_pages(books: list[Book]) -> int:
    return sum(book.pages for book in books)
