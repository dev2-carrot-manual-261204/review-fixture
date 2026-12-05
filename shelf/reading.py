"""Plan a reading schedule from the shelf catalog."""

from .catalog import Book, total_pages


def reading_days(books: list[Book], pages_per_day: int) -> int:
    if pages_per_day < 1:
        raise ValueError("Pages per day must be positive")
    pages = total_pages(books)
    return (pages + pages_per_day - 1) // pages_per_day


def bookmarks(books: list[Book]) -> list[str]:
    return [f"{book.author} — {book.title}" for book in books]
