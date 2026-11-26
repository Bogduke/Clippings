# Clippings

A small Python script for cleaning and grouping Kindle highlights exported from `My Clippings.txt`.

## What it does

The script reads the standard Kindle export file (`My Clippings.txt`) and generates a `Notes.txt` file where highlights are grouped by book title.

In practice, the script:

1. **Reads** `My Clippings.txt`.
2. **Removes metadata lines** that start with:
   - `- Your Highlight`
   - `- Your Bookmark`
   - `- Your Note`
3. **Writes an intermediate file** named `Clippings.txt` with the filtered content.
4. **Parses entries** using the Kindle `==========` separator.
5. **Groups highlights by title** (the first line after a separator is treated as the book title).
6. **Removes duplicates**:
   - within the same title;
   - then in a second global pass over `Notes.txt`.
7. **Writes the final result** to `Notes.txt`.

## Requirements

- Python 3.x
- No external dependencies (standard library only)

## Usage

1. Place `My Clippings.txt` in the same directory as `Clippings.py`.
2. Run the script:

   ```bash
   python Clippings.py
   ```

3. Check the generated files:
   - `Clippings.txt` — intermediate filtered file
   - `Notes.txt` — final output grouped by title

## Input format

The script expects the classic Kindle `My Clippings.txt` format, where entries are separated by `==========`, for example:

```text
Book Title (Author Name)
- Your Highlight on page 12 | Location 123-124 | Added on ...
Highlight text
==========
```

## Output format

`Notes.txt` contains the book title followed by its highlights, with a blank line between books:

```text
Book Title (Author Name)
Highlight text
Another highlight text

Another Book Title
Highlight text
```

## Limitations / current behavior

- File names are hardcoded: `My Clippings.txt`, `Clippings.txt`, `Notes.txt`.
- The script removes Kindle metadata lines, so information such as page, location, or date is not preserved in the output.
- The title is taken as the first line after the `==========` separator; the script assumes this format.
- An intermediate `Clippings.txt` file is created on every run.
- Deduplication may remove identical lines that appear in different contexts (during the second global pass).
- There is no CLI interface for specifying input/output files.
