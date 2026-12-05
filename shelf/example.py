"""Run `python3 -m shelf.example` to check the disposable fixture."""

from .catalog import Book, books_by_author
from .reading import bookmarks, reading_days


def sample_shelf() -> list[Book]:
    return [
        Book("Cloud Atlas Notes", "River Lane", 30),
        Book("A Small Garden", "River Lane", 45),
        Book("Paper Boats", "Alex Pine", 20),
    ]


if __name__ == "__main__":
    selection = books_by_author(sample_shelf(), "river lane")
    print(*bookmarks(selection), sep="\n")
    print(f"Days to read: {reading_days(selection, 20)}")
