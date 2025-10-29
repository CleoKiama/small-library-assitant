"""Basic menu-driven CLI for the Smart Library."""

from __future__ import annotations

from .library import Library
from .book import Book
from .member import Member


def main() -> None:
    """Main CLI entry point."""
    lib = Library()

    # Load existing data
    try:
        lib.load_data()
        print(f"Loaded {len(lib.books)} books and {len(lib.members)} members")
    except Exception as e:
        print(f"Error loading data: {e}")

    while True:
        print("\nSmart Library Management")
        print("1. List books")
        print("2. List members")
        print("3. Add book")
        print("4. Add member")
        print("5. Borrow book")
        print("6. Return book")
        print("0. Exit")

        choice = input("Select an option: ").strip()

        try:
            if choice == "0":
                print("Goodbye!")
                break
            elif choice == "1":
                list_books(lib)
            elif choice == "2":
                list_members(lib)
            elif choice == "3":
                add_book(lib)
            elif choice == "4":
                add_member(lib)
            elif choice == "5":
                borrow_book(lib)
            elif choice == "6":
                return_book(lib)
            else:
                print("Invalid option. Please try again.")
        except Exception as e:
            print(f"Error: {e}")


def list_books(lib: Library) -> None:
    """Display all books."""
    books = lib.list_books()
    if not books:
        print("No books in the library.")
        return

    print(f"\n{len(books)} books in the library:")
    for book in books:
        status = "Available" if book.available else f"Checked out to {book.borrower_id}"
        print(f"  [{book.id}] {book.title} by {book.author} - {status}")


def list_members(lib: Library) -> None:
    """Display all members."""
    members = lib.list_members()
    if not members:
        print("No members registered.")
        return

    print(f"\n{len(members)} registered members:")
    for member in members:
        borrowed_count = len(member.borrowed_book_ids)
        borrowed_info = (
            f" ({borrowed_count} books borrowed)" if borrowed_count > 0 else ""
        )
        print(f"  [{member.id}] {member.name}{borrowed_info}")


def add_book(lib: Library) -> None:
    """Add a new book."""
    book_id = input("Enter book ID: ").strip()
    if not book_id:
        print("Book ID cannot be empty.")
        return

    title = input("Enter book title: ").strip()
    if not title:
        print("Book title cannot be empty.")
        return

    author = input("Enter book author: ").strip()
    if not author:
        print("Book author cannot be empty.")
        return

    book = Book(book_id, title, author)
    lib.add_book(book)
    lib.save_data()
    print(f"Book '{title}' added successfully!")


def add_member(lib: Library) -> None:
    """Add a new member."""
    member_id = input("Enter member ID: ").strip()
    if not member_id:
        print("Member ID cannot be empty.")
        return

    name = input("Enter member name: ").strip()
    if not name:
        print("Member name cannot be empty.")
        return

    member = Member(member_id, name)
    lib.add_member(member)
    lib.save_data()
    print(f"Member '{name}' registered successfully!")


def borrow_book(lib: Library) -> None:
    """Process book borrowing."""
    book_id = input("Enter book ID to borrow: ").strip()
    if not book_id:
        print("Book ID cannot be empty.")
        return

    member_id = input("Enter member ID: ").strip()
    if not member_id:
        print("Member ID cannot be empty.")
        return

    lib.borrow_book(book_id, member_id)
    lib.save_data()
    print(f"Book '{book_id}' borrowed by member '{member_id}' successfully!")


def return_book(lib: Library) -> None:
    """Process book return."""
    book_id = input("Enter book ID to return: ").strip()
    if not book_id:
        print("Book ID cannot be empty.")
        return

    lib.return_book(book_id)
    lib.save_data()
    print(f"Book '{book_id}' returned successfully!")


if __name__ == "__main__":
    main()

