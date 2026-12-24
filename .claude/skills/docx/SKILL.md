---
name: docx
description: "Creates, inspects, formats and revises Microsoft Word (.docx) documents and manuscripts with python-docx and native OOXML (Track Changes, three-line tables, captions, 300 DPI figures). Use when generating or editing .docx files, compiling Markdown sections to Word, or producing tracked-changes manuscripts."
---

# Microsoft Word Authoring and Revisions (`docx`)

## When to Use

- Create, format or inspect a `.docx`.
- Compile Markdown sections into a Word manuscript.
- Turn revisions into native Word Track Changes that co-authors can accept or reject.

## Requirements

- Python package: `python-docx`. No LibreOffice or Pandoc needed.
- Run scripts from the repository root with the project's Python (`.venv` when it exists). `<skill-dir>` is the folder that holds this `SKILL.md`.

## 1. Tool Routing (`docx` vs. `markitdown-doc-converter`)

- **Reading / summarizing existing `.docx`:** Use `markitdown-doc-converter` for fast Markdown extraction, or run [inspect_docx.py](./scripts/inspect_docx.py) to audit paragraph/word counts, table dimensions, embedded media, comments, and `<w:ins>`/`<w:del>` Track Changes counts.
- **Creating new `.docx` manuscripts or reports:** Use `python-docx` (`from docx import Document`) following the academic layout standards below.
- **Applying native Word Track Changes (`<w:ins>` / `<w:del>`) or editing existing XML:** Unpack, edit `word/document.xml`, and repack/validate using [docx_ooxml_helpers.py](./scripts/docx_ooxml_helpers.py) and [ooxml_tracked_changes.md](./references/ooxml_tracked_changes.md).

## 2. Executable Helpers (`scripts/`)

```text
# Inspect paragraphs, words, tables, images, comments, and Track Changes in a .docx:
python <skill-dir>/scripts/inspect_docx.py <path/to/file.docx>

# Validate OOXML integrity and scan for accidentally leaked raw Markdown/HTML tags:
python <skill-dir>/scripts/docx_ooxml_helpers.py validate <path/to/file.docx>

# Unpack / repack a .docx archive when editing word/document.xml directly (use a temporary folder):
python <skill-dir>/scripts/docx_ooxml_helpers.py unpack <in.docx> <temp-dir>/unpacked
python <skill-dir>/scripts/docx_ooxml_helpers.py pack <temp-dir>/unpacked <out.docx>
```

## 3. Academic & Elsevier `.docx` Formatting Standards

1. **Page & Typography:**
   - Standard A4 or Letter margins (`2.54 cm` / `1 in`), single-column clean manuscript layout for Elsevier review (`Times New Roman` `12 pt` or `Arial` `11 pt`, `1.5` or `2.0` line spacing).
   - Never leave raw Markdown syntax (`**bold**`, `*italic*`, `` `code` ``, `# Heading`, `<mark>`, `<del>`) inside `.docx` runs—convert inline formatting into explicit `run.bold = True` / `run.italic = True` objects and always verify with `docx_ooxml_helpers.py validate`.
2. **Three-Line Scientific Tables (Booktabs / Elsevier Style):**
   - Editable Word tables only (never paste tables as images).
   - Top header rule, thin rule below header row, bottom rule—**no vertical borders** or heavy zebra fills.
   - Repeat table header across page breaks via `<w:tblHeader/>` on the header `<w:trPr>`.
3. **Figures & Captions:**
   - Embed `300 DPI` `.png` (RGB) previews sized to page text width (`~160 mm` in Word manuscript drafts) with sequential editable captions (`Figure 1. ...`) below figures and table captions (`Table 1. ...`) above tables.
4. **Native Word Track Changes:**
   - Read [ooxml_tracked_changes.md](./references/ooxml_tracked_changes.md) when converting `*_HIGHLIGHTED.md` diffs (`<del>...</del>` + `<mark>...</mark>`) or referee revisions into native Word `<w:del>` and `<w:ins>` revisions so co-authors and journal editors can *Accept/Reject* changes directly in Microsoft Word.

## Related Skills

- `markitdown-doc-converter`: fast text extraction from existing documents.
- `manuscript-qa`: red/yellow guides that feed the Track Changes.
- `q1-article`: text and caption content.
