"""Format Kindle highlights from ``My Clippings.txt`` into ``Notes.txt``."""

from __future__ import annotations

import argparse

INPUT_FILE = "My Clippings.txt"
OUTPUT_FILE = "Notes.txt"
SEPARATOR = "=========="
METADATA_PREFIXES = (
    "- Your Highlight",
    "- Your Bookmark",
    "- Your Note",
)


def parse_clippings(text: str) -> dict[str, list[str]]:
    """Parse a Kindle clippings export into ``{title: [highlights]}``.

    Entries are separated by ``==========``. The first non-empty line of an
    entry is the book title; metadata lines and empty lines are dropped.
    Highlights are deduplicated within each book, preserving order.
    """
    books: dict[str, list[str]] = {}

    for block in text.split(SEPARATOR):
        lines = [line.strip() for line in block.splitlines()]
        lines = [
            line
            for line in lines
            if line and not line.startswith(METADATA_PREFIXES)
        ]
        if not lines:
            continue

        title, highlights = lines[0], lines[1:]
        bucket = books.setdefault(title, [])
        seen = set(bucket)
        for highlight in highlights:
            if highlight not in seen:
                seen.add(highlight)
                bucket.append(highlight)

    return books


def dedupe_global(books: dict[str, list[str]]) -> dict[str, list[str]]:
    """Remove highlights that already appeared in an earlier book."""
    seen: set[str] = set()
    result: dict[str, list[str]] = {}

    for title, highlights in books.items():
        unique = []
        for highlight in highlights:
            if highlight not in seen:
                seen.add(highlight)
                unique.append(highlight)
        if unique:
            result[title] = unique

    return result


def format_notes(books: dict[str, list[str]]) -> str:
    """Render parsed books as the final ``Notes.txt`` content."""
    blocks = [
        "\n".join([title, *highlights])
        for title, highlights in books.items()
        if highlights
    ]
    return "\n\n".join(blocks) + ("\n" if blocks else "")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Format Kindle highlights from My Clippings.txt into Notes.txt."
    )
    parser.add_argument(
        "--global-dedupe",
        action="store_true",
        help="remove highlights that already appeared in an earlier book",
    )
    args = parser.parse_args(argv)

    with open(INPUT_FILE, "r", encoding="utf-8-sig") as input_file:
        text = input_file.read()

    books = parse_clippings(text)
    if args.global_dedupe:
        books = dedupe_global(books)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as output_file:
        output_file.write(format_notes(books))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
