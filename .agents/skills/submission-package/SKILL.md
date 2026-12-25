---
name: submission-package
description: Builds and checks the full set of files for a journal submission or revision round (Elsevier, Editorial Manager), in the group's house format - manuscript with line numbers, abstract, highlights, cover letter, CRediT, declaration of interest, tables, figures, graphical abstract, supplementary material and one response file per reviewer. Use when preparing, checking or updating a submission package, a resubmission to another journal, or a response to reviewers.
example-prompt: Prepare the submission package for this manuscript for the Journal of Hydrology and tell me what is missing.
---

# Submission package

Outcome: a folder of separate, editable, consistent files that can be uploaded one by one, plus a short list of what is missing or needs the authors' decision.

The format comes from a paper that went through two journals, one major revision and acceptance (Elsevier, 2025). It is the group's habit, not a journal rule. **The journal's current Guide for Authors always wins.**

## Limits

- Prepare files only. Never upload, submit, or e-mail editors or co-authors without the user's explicit approval of that action.
- Never invent author roles, funding numbers, DOIs, line numbers, editor names or declarations. Leave `[TO CONFIRM: ...]` and list it.
- Keep originals. Work on copies, in the submission folder.
- Do not put phone numbers or personal addresses in notes or chat; they belong only in the files that need them.

## Workflow

1. **Set the case**: target journal, article type, first submission / resubmission elsewhere / revision round, and the source of truth for text and numbers.
2. **Read the current Guide for Authors.** Record the limits for abstract, keywords, highlights, figures, declarations, data statement, AI-use statement, title page and anonymity. If the site refuses automated access, ask the user for the page or PDF; mark those limits "not verified" and do not guess.
3. **Create the folder** (layout below).
4. **Produce each file** following [file-formats.md](references/file-formats.md).
5. **Revision round only**: follow [revision-round.md](references/revision-round.md).
6. **Run the checker**: `python scripts/check_package.py <folder> [--journal "Name"] [--old-journal "Name"] [--abstract-max N]`. It only reads. Needs `python-docx` and `Pillow`.
7. **Do the manual checks** below; the script cannot judge meaning.
8. **Deliver**: file list in upload order, failures fixed, items for the authors, limits not verified.

## Folder layout

```
<Paper>/
  Submission_<Journal>_<YYYYMM>/
    01_Cover_Letter.docx
    02_Highlights.docx
    03_Abstract.docx
    04_Graphical_Abstract.tif
    05_Manuscript.docx
    06_Figures/Fig_1.tif ...
    07_Tables/Table_1.docx ...
    08_Declaration_of_Interest.docx
    09_CRediT.docx
    10_Supplementary_Material.docx
  Revision_<N>_<YYYYMM>/        same files, plus:
    00_Response_Reviewer_1.docx ...
    05a_Manuscript_Highlighted.docx
    05b_Manuscript_Clean.docx
```

Numbers follow the usual order in the Editorial Manager PDF: cover letter, highlights, abstract, graphical abstract, manuscript, figures, tables, declaration. Keep an existing project's layout if it already has one. Drop files the journal does not ask for. Never mix old versions into this folder.

Also give the user the text typed into the portal: title, article type, section, abstract, keywords, author order, corresponding author, funders, data statement.

## Manual checks

- **Numbers**: every number in the abstract, highlights, cover letter and conclusions matches a table. Test the wording at the boundary: "smaller than 6.3" is false if the table has 6.3 or -6.7 (compare absolute values).
- **Names**: author names, order and affiliations are identical in manuscript, CRediT, supplementary file and portal. Ask each co-author to confirm spelling.
- **Dataset or method name**: one spelling and capitalisation everywhere.
- **Data statement**: manuscript, cover letter and portal say the same thing. An open repository and "available on request" contradict each other.
- **Declarations**: exactly one option is ticked; it agrees with the cover letter.
- **Figures and tables**: cited in order, each marker has its caption, each file exists, figures are readable at print width.
- **Editor PDF**: after upload the author opens the PDF the portal builds and checks equations, figure order and line numbers before approving it.

## Related skills

Use when installed: `q1-article` (text and journal limits), `elsevier-figures` (artwork), `docx` (Word editing), `manuscript-qa` (numbering, citations), `peer-review` (response strategy), `scientific-dissemination` (graphical abstract), `lindemberg-vidal-profile` (affiliation and statement templates), `pdf`.
