"""Domain model for a library member."""
from __future__ import annotations
from typing import Any, Mapping


class Member:
    """Represents a library member."""

    def __init__(self, member_id: str, name: str) -> None:
        """Initialize a new member."""
        self.id = member_id
        self.name = name
        self.borrowed_book_ids: list[str] = []

    def borrow_book(self, book_id: str) -> None:
        """Record that the member borrowed a book."""
        if book_id in self.borrowed_book_ids:
            raise ValueError(f"Member '{self.name}' already has book '{book_id}' checked out")
        self.borrowed_book_ids.append(book_id)

    def return_book(self, book_id: str) -> None:
        """Record that the member returned a book."""
        if book_id not in self.borrowed_book_ids:
            raise ValueError(f"Member '{self.name}' does not have book '{book_id}' checked out")
        self.borrowed_book_ids.remove(book_id)

    def to_dict(self) -> dict[str, Any]:
        """Serialize the member to a JSON-serializable dict."""
        return {
            "id": self.id,
            "name": self.name,
            "borrowed_book_ids": self.borrowed_book_ids.copy(),
        }

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "Member":
        """Create a Member from a mapping produced by to_dict."""
        member = cls(
            member_id=data["id"],
            name=data["name"],
        )
        member.borrowed_book_ids = list(data.get("borrowed_book_ids", []))
        return member