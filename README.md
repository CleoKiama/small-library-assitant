# Smart Library Management System

- A console-based library manager.

## Structure

- `src/`: modules for Book, Member, Library, and CLI entry
- `data/`: JSON files for books and members

## Getting Started

- Python >= 3.10 recommended
- Optional: create a venv and install dev tools:
  - `python -m venv .venv && source .venv/bin/activate`
  - `pip install -r requirements.txt`

## Development

- Lint: `ruff check .`
- Type check: `mypy smart_library/src`
- Run CLI (placeholder): `python -m src.main`
