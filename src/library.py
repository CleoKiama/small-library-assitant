"""Library coordination logic and JSON persistence stubs."""
from __future__ import annotations
from pathlib import Path
from typing import Optional
import json

from .book import Book
from .member import Member


class Library:
    """Coordinates books and members and persists data to JSON files."""

    def __init__(self, data_dir: Optional[Path] = None) -> None:
        """Initialize library with data directory."""
        base = Path(__file__).parent.parent
        self.data_dir = data_dir or (base / "data")
        self.books_path = self.data_dir / "books.json"
        self.members_path = self.data_dir / "members.json"
        self.books: list[Book] = []
        self.members: list[Member] = []

    def load_data(self) -> None:
        """Load books and members from JSON files into memory."""
        # Load books
        self.books = []
        if self.books_path.exists():
            try:
                with open(self.books_path, "r") as f:
                    books_data = json.load(f)
                    for book_dict in books_data:
                        self.books.append(Book.from_dict(book_dict))
            except (json.JSONDecodeError, KeyError) as e:
                print(f"Warning: Could not load books data: {e}")

        # Load members
        self.members = []
        if self.members_path.exists():
            try:
                with open(self.members_path, "r") as f:
                    members_data = json.load(f)
                    for member_dict in members_data:
                        self.members.append(Member.from_dict(member_dict))
            except (json.JSONDecodeError, KeyError) as e:
                print(f"Warning: Could not load members data: {e}")

    def save_data(self) -> None:
        """Persist books and members to JSON files."""
        # Ensure data directory exists
        self.data_dir.mkdir(exist_ok=True)

        # Save books
        books_data = [book.to_dict() for book in self.books]
        with open(self.books_path, "w") as f:
            json.dump(books_data, f, indent=2)

        # Save members
        members_data = [member.to_dict() for member in self.members]
        with open(self.members_path, "w") as f:
            json.dump(members_data, f, indent=2)

    def add_book(self, book: Book) -> None:
        """Add a book to the collection."""
        if self.get_book(book.id) is not None:
            raise ValueError(f"Book with ID '{book.id}' already exists")
        self.books.append(book)

    def add_member(self, member: Member) -> None:
        """Register a new member."""
        if self.get_member(member.id) is not None:
            raise ValueError(f"Member with ID '{member.id}' already exists")
        self.members.append(member)

    def get_book(self, book_id: str) -> Optional[Book]:
        """Get a book by ID."""
        for book in self.books:
            if book.id == book_id:
                return book
        return None

    def get_member(self, member_id: str) -> Optional[Member]:
        """Get a member by ID."""
        for member in self.members:
            if member.id == member_id:
                return member
        return None

    def borrow_book(self, book_id: str, member_id: str) -> None:
        """Lend a book to a member."""
        book = self.get_book(book_id)
        if book is None:
            raise ValueError(f"Book with ID '{book_id}' not found")
        
        member = self.get_member(member_id)
        if member is None:
            raise ValueError(f"Member with ID '{member_id}' not found")
        
        book.checkout(member_id)
        member.borrow_book(book_id)

    def return_book(self, book_id: str) -> None:
        """Process return of a book."""
        book = self.get_book(book_id)
        if book is None:
            raise ValueError(f"Book with ID '{book_id}' not found")
        
        if book.borrower_id is None:
            raise ValueError(f"Book '{book.title}' is not checked out")
        
        member = self.get_member(book.borrower_id)
        if member is not None:
            member.return_book(book_id)
        
        book.return_book()

    def list_books(self) -> list[Book]:
        """Return the in-memory list of books."""
        return self.books.copy()

    def list_members(self) -> list[Member]:
        """Return the in-memory list of members."""
        return self.members.copy()