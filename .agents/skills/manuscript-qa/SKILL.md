---
name: manuscript-qa
description: "Use when editing, auditing or finalizing manuscript sections (ms_*.md) or their *_HIGHLIGHTED.md Word guides: figure links, numbering, citations, variable names and Word parity."
---

# Manuscript QA and Word sync

## When to Use

- Edit, audit or finalize sections under `docs/manuscript/sections/` or their Word-edit guides.

Read `.agents/rules/manuscript.md` first when it exists. It holds the project's rules and prevails over this skill.

## Run before committing a manuscript change

From the repository root (`<skill-dir>` is the folder that holds this `SKILL.md`), with the project's Python (`.venv\Scripts\python.exe` when `.venv` exists):

```powershell
python <skill-dir>/scripts/validate_manuscript.py --strict
```

The validator reads `docs/manuscript/sections/clean/` or, without it, `docs/manuscript/sections/`. Optional settings go in `.agents/rules/manuscript.json`. If it cannot run, do the checks by hand and say so.

## Checks

1. **Figure links** resolve on disk; the figure number in the caption matches the file name.
2. **Captions** run in sequence, at most 45 words. Supplementary figures use their own S series.
3. **Citations:** same-author years ascending with commas, groups alphabetical, `and` instead of `&`, diacritics preserved, no bold narrative citations.
4. **Punctuation:** no en or em dashes in the body of `ms_*.md`.
5. **Tables** keep the same number of columns in every row. Highlights, when present, are 1 to 5 bullets of up to 85 characters.
6. **Highlighted guides:** stripping deletions and styling gives `ms_*.md` exactly. See [word_diff_standard.md](./references/word_diff_standard.md).
7. **References:** every section ends with `---` and its verified reference list, 1-to-1 with the text.

Before changing a symbol, term or number in many places, read [bulk_edits.md](./references/bulk_edits.md).

Never invent metrics, DOIs or impact factors.

Pair with `q1-article`, `elsevier-figures`, `peer-review` and `docx`.
