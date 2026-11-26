from Clippings import dedupe_global, format_notes, parse_clippings

SAMPLE = """\
Book A (Author)
- Your Highlight on page 12 | Location 123-124 | Added on Monday, January 1, 2024 10:00:00 AM

Highlight one
==========
Book A (Author)
- Your Highlight on page 13 | Location 125-126 | Added on Monday, January 1, 2024 10:01:00 AM

Highlight two
==========
Book B (Author)
- Your Highlight on page 1 | Location 1-2 | Added on Monday, January 2, 2024 10:00:00 AM

Another highlight
==========
"""


def test_single_book_file_is_parsed():
    text = """\
Only Book
- Your Highlight on page 1 | Location 1 | Added on ...

Some highlight
==========
"""
    assert parse_clippings(text) == {"Only Book": ["Some highlight"]}


def test_first_entry_is_kept():
    books = parse_clippings(SAMPLE)
    assert books["Book A (Author)"] == ["Highlight one", "Highlight two"]


def test_repeated_title_blocks_are_merged():
    books = parse_clippings(SAMPLE)
    assert list(books) == ["Book A (Author)", "Book B (Author)"]


def test_titles_are_not_added_as_highlights():
    books = parse_clippings(SAMPLE)
    assert "Book A (Author)" not in books["Book A (Author)"]
    assert "Book B (Author)" not in books["Book B (Author)"]


def test_blank_lines_are_dropped():
    books = parse_clippings(SAMPLE)
    assert all(line.strip() for highlights in books.values() for line in highlights)


def test_metadata_lines_are_removed():
    books = parse_clippings(SAMPLE)
    assert not any(
        highlight.startswith("- Your ")
        for highlights in books.values()
        for highlight in highlights
    )


def test_duplicates_within_a_book_are_removed():
    text = """\
Book A
- Your Highlight on page 1 | Location 1 | Added on ...

Same highlight
==========
Book A
- Your Highlight on page 2 | Location 2 | Added on ...

Same highlight
==========
"""
    assert parse_clippings(text) == {"Book A": ["Same highlight"]}


def test_duplicates_across_books_are_kept_by_default():
    text = """\
Book A
- Your Highlight on page 1 | Location 1 | Added on ...

Shared text
==========
Book B
- Your Highlight on page 2 | Location 2 | Added on ...

Shared text
==========
"""
    books = parse_clippings(text)
    assert books["Book A"] == ["Shared text"]
    assert books["Book B"] == ["Shared text"]


def test_global_dedupe_removes_cross_book_duplicates():
    text = """\
Book A
- Your Highlight on page 1 | Location 1 | Added on ...

Shared text
==========
Book B
- Your Highlight on page 2 | Location 2 | Added on ...

Shared text
==========
"""
    books = dedupe_global(parse_clippings(text))
    assert books == {"Book A": ["Shared text"]}


def test_bookmarks_are_ignored():
    text = """\
Book A
- Your Bookmark on page 1 | Location 1 | Added on ...

==========
Book A
- Your Highlight on page 2 | Location 2 | Added on ...

Real highlight
==========
"""
    assert parse_clippings(text) == {"Book A": ["Real highlight"]}


def test_note_text_is_kept():
    text = """\
Book A
- Your Note on page 1 | Location 1 | Added on ...

A personal note
==========
"""
    assert parse_clippings(text) == {"Book A": ["A personal note"]}


def test_non_ascii_text_is_preserved():
    text = """\
Carte
- Your Highlight on page 1 | Location 1 | Added on ...

Ăâîșț și diacritice
==========
"""
    assert parse_clippings(text) == {"Carte": ["Ăâîșț și diacritice"]}


def test_format_notes():
    books = {"Book A": ["One", "Two"], "Book B": ["Three"]}
    assert format_notes(books) == "Book A\nOne\nTwo\n\nBook B\nThree\n"


def test_format_notes_skips_empty_books():
    books = {"Book A": [], "Book B": ["Three"]}
    assert format_notes(books) == "Book B\nThree\n"


def test_format_notes_empty():
    assert format_notes({}) == ""
