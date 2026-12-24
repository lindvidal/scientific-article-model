---
name: markitdown-doc-converter
description: "Converts DOCX, PPTX, XLSX, HTML and text-heavy PDF files into structured Markdown with Microsoft MarkItDown (MCP tool or command line). Use before analysing or summarizing a rich document."
---

# Document to Markdown (`markitdown-doc-converter`)

## When to Use

- Read or summarize a `.docx`, `.pptx`, `.html`, `.xlsx` or multi-page `.pdf`.
- Turn a binary document into Markdown for another step.

## Requirements

- The `markitdown` MCP server or the `markitdown` command.

## Choose the right tool

- **MarkItDown:** `.docx`, `.pptx`, `.html`, structural `.xlsx` previews and multi-page `.pdf` files when you mainly need text, headings or Markdown tables.
- **`pandas` / `openpyxl`:** `.xlsx` workbooks that need exact cell precision, formula values or multi-sheet numeric audits.
- **The agent's own image or PDF viewer:** images and PDF pages where figure layout, colour scales, equations, charts or diagrams matter.

## Workflow

1. **Prefer the MCP tool** when the agent has a `markitdown` server: call `convert_to_markdown` with `uri` set to the file, for example `file:///C:/path/to/documento.docx`.
2. **Otherwise use the command line:**
   ```text
   markitdown "<path/to/document.ext>" -o "<temp-dir>/<name>.md"
   ```
   Without an installed `markitdown`, `uvx "markitdown[all]"` runs the same command.
3. **Large documents:** save the output in a temporary folder outside the repository and read it in limited line ranges instead of loading the whole document.
4. **Check the conversion:** compare headings and table row counts with the original. MarkItDown does not run OCR, so an empty result usually means a scanned PDF (use `pdf`).
5. Delete the temporary file when finished.

## Related Skills

- `pdf`: PDF page operations and OCR.
- `docx`: create or revise Word files.
