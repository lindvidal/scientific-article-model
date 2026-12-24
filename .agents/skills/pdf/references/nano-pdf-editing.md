# Natural-Language PDF Text Editing (nano-pdf)

Edit PDFs using natural-language instructions. Point it at a page and describe what to change. For structural PDF work (merge, split, forms, watermarks, creation), see [SKILL.md](../SKILL.md); for text extraction from scans, see [ocr-extraction.md](./ocr-extraction.md).

## Prerequisites

```bash
# Install with uv (recommended)
uv pip install nano-pdf

# Or with pip
pip install nano-pdf
```

## Usage

```bash
nano-pdf edit <file.pdf> <page_number> "<instruction>"
```

## Examples

```bash
# Change a title on page 1
nano-pdf edit deck.pdf 1 "Change the title to 'Q3 Results' and fix the typo in the subtitle"

# Update a date on a specific page
nano-pdf edit report.pdf 3 "Update the date from January to February 2026"

# Fix content
nano-pdf edit contract.pdf 2 "Change the client name from 'Acme Corp' to 'Acme Industries'"
```

## Notes

- Page numbers may be 0-based or 1-based depending on version — if the edit hits the wrong page, retry with ±1
- Always verify the output PDF after editing (open it and check the page)
- The tool sends the page to an outside AI service and needs an API key (see `nano-pdf --help`). Ask the user before sending an unpublished manuscript.
- Works well for text changes; complex layout modifications may need a different approach
