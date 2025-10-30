"""Domain model for a book in the library."""
from __future__ import annotations
from typing import Any, Mapping, Optional


class Book:
    """Represents a single book record."""

    def __init__(
        self,
        book_id: str,
        title: str,
        author: str,
        available: bool = True,
        borrower_id: Optional[str] = None,
    ) -> None:
        """Initialize a new book."""
        self.id = book_id
        self.title = title
        self.author = author
        self.available = available
        self.borrower_id = borrower_id

    def checkout(self, member_id: str) -> None:
        """Mark the book as checked out by the given member."""
        if not self.available:
            raise ValueError(f"Book '{self.title}' is already checked out")
        self.available = False
        self.borrower_id = member_id

    def return_book(self) -> None:
        """Mark the book as returned to the library."""
        if self.available:
            raise ValueError(f"Book '{self.title}' is not checked out")
        self.available = True
        self.borrower_id = None

    def to_dict(self) -> dict[str, Any]:
        """Serialize the book to a JSON-serializable dict."""
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "available": self.available,
            "borrower_id": self.borrower_id,
        }

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "Book":
        """Create a Book from a mapping produced by to_dict."""
        return cls(
            book_id=data["id"],
            title=data["title"],
            author=data["author"],
            available=data.get("available", True),
            borrower_id=data.get("borrower_id"),
        )