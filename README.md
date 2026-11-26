# Clippings

A small Python script for cleaning and grouping Kindle highlights exported from `My Clippings.txt`.

## What it does

The script reads the standard Kindle export (`My Clippings.txt`) and writes `Notes.txt`, with highlights grouped by book title.

For every entry in the export:

1. Entries are split on the Kindle separator `==========`.
2. The first non-empty line of an entry is the book title.
3. Metadata lines (`- Your Highlight ...`, `- Your Bookmark ...`, `- Your Note ...`) and empty lines are dropped.
4. The remaining lines are highlights/notes for that book.
5. Highlights are deduplicated within each book, preserving order.
6. Optionally, `--global-dedupe` removes highlights that already appeared in an earlier book.

No intermediate file is created: the script reads the input, parses it in memory, and writes the output in one pass.

## Requirements

- Python 3.7+
- No runtime dependencies (standard library only)

## Usage

1. Put `My Clippings.txt` next to `Clippings.py`.
2. Run:

   ```bash
   python Clippings.py
   ```

3. Read `Notes.txt`.

To also remove highlights that repeat across different books:

```bash
python Clippings.py --global-dedupe
```

## Input format

The script expects the classic Kindle `My Clippings.txt` format. Each entry starts with the book title and is separated by `==========`:

```text
Book Title (Author Name)
- Your Highlight on page 12 | Location 123-124 | Added on ...

Highlight text
==========
Book Title (Author Name)
- Your Highlight on page 13 | Location 125-126 | Added on ...

Another highlight
==========
```

The title is repeated for every clipping, as in the real Kindle export; the script merges those entries under one title.

## Output format

`Notes.txt` contains each book title followed by its highlights, with a blank line between books:

```text
Book Title (Author Name)
Highlight text
Another highlight

Another Book Title
A highlight
```

Books with no highlight text (for example, entries that contain only bookmarks) are omitted.

## Deduplication

- **Default**: duplicates are removed only within the same book.
- **`--global-dedupe`**: duplicates are also removed across books. The first occurrence wins, and a book whose highlights are all duplicates is omitted.

## Notes and bookmarks

- Bookmark entries have no text, so they do not produce output.
- Note entries keep their text, so a Kindle note appears in `Notes.txt` together with highlights. The metadata line is not preserved.

## Tests

Install the test dependency and run the suite:

```bash
pip install -r requirements-dev.txt
pytest
```

The tests cover the first entry, repeated titles, duplicates within and across books, bookmarks and notes, non-ASCII text, and output formatting.

## Project layout

```text
Clippings.py
README.md
requirements-dev.txt
.gitignore
sample/My Clippings.sample.txt
tests/conftest.py
tests/test_clippings.py
```

## Limitations

- Input and output file names are fixed: `My Clippings.txt` and `Notes.txt`.
- Metadata lines are recognized only by their English prefixes (`- Your Highlight`, `- Your Bookmark`, `- Your Note`). A Kindle set to another language may leave metadata in the output.
- Page, location, and date are not preserved.
- A literal `==========` line inside a highlight would be treated as an entry separator.
- There is no CLI option for input/output paths.
