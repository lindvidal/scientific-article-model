# File formats

House format, all Times New Roman, black text. Replace with the journal's rule when it has one.

## Manuscript
- A4, 2.5 cm margins, body 10 pt, justified, **double-spaced**; title 12 pt; references 10 pt at 1.15.
- **Continuous line numbers** (Layout > Line Numbers > Continuous; `w:lnNumType w:countBy="1" w:restart="continuous"`) in every section, and **page numbers** in the footer.
- Order: title; authors with superscript affiliation letters and `*` for the corresponding author; affiliations; corresponding author's contact; **ABSTRACT:** in the same paragraph as the text; **Keywords**; 1. Introduction; 2. Study area; 3. Materials and methods; 4. Results and discussion; 5. Conclusions; Data access; Acknowledgements (funders with grant numbers); References.
- **No images or tables inside.** Near the first mention put a centred bold marker and the caption below it:

  `INSERT FIG. 1 HERE`
  **Fig. 1** (a) First panel; (b) second panel.

  `INSERT TABLE 1 HERE`
  **Table 1** Caption text.

- Caption label is bold, with no full stop after the number, in all captions.
- Equations are native Word equations, number at the right margin (borderless two-column table or tab), numbered in order.
- British or American spelling, one of them throughout.

## Abstract
Own file, 10 pt, double-spaced: `ABSTRACT:` one paragraph, no citations, then `Keywords:`. Same text as the manuscript. The model paper used 250 words and 5 keywords; check the journal's limit.

## Highlights
Heading `HIGHLIGHTS`, then 3 to 5 bullets, **each 85 characters at most including spaces** (Elsevier general rule). One finding per bullet, no undefined acronyms. Count again after every edit, and in any response letter that quotes them.

## Cover letter
One page. Heading centred, bold, 12 pt, 1.5: `COVER LETTER FOR SUBMISSION TO <JOURNAL>`. Sender block right-aligned, single-spaced. Date, salutation and body 10 pt, justified, 1.15.

```
Dear Dr [editor's name / Editor-in-Chief],

We are pleased to submit the manuscript entitled "[title]" to be considered for publication in [journal]. It is original and is not under consideration by any other journal.

[Gap: what is missing in the literature, 1-2 sentences.]
[What we did and what is new, 2-3 sentences.]
[Main results with 2-3 numbers from the tables.]
[Data or code: repository and DOI.]
[Why this journal's readers would care.]

We state that all authors have no conflicts of interest to declare.

Sincerely,
[corresponding author, on behalf of all authors; affiliation; e-mail]
```

Start from this template, **not from an old letter**: the model folder had a letter that still carried another paper's title and results. State "no conflicts" only after the authors confirm it.

## CRediT
12 pt, 1.5. `CRediT authorship contribution statement` in bold, then **Name:** roles, in author order. Use only the 14 official roles: conceptualization, data curation, formal analysis, funding acquisition, investigation, methodology, project administration, resources, software, supervision, validation, visualization, writing - original draft, writing - review & editing.

## Declaration of interest
Elsevier's own template or the journal's declaration tool. Tick one option and remove the other if the template allows.

## Tables
One Word file per table, editable (never an image). A4, caption above in 10 pt, bold label. Cells centred, 1.15. Horizontal rules only: top, below the header, bottom. Units in the header, same number of decimals per variable. Notes below.

## Figures
One file per figure, `Fig_N.tif`. No title inside the figure and no caption.

| Item | Elsevier general rule |
|---|---|
| Width | 90, 140 or 190 mm (30 minimum) at final size |
| Photo or map | 300 dpi |
| Line with shading | 500 dpi |
| Pure line art | 1000 dpi |
| Text at final size | about 7 pt; sub/superscript 6 pt or more |

Save RGB without transparency, LZW compression, correct dpi tag. Changing only the dpi tag fixes metadata, not resolution: check pixels = mm / 25.4 x dpi.

## Graphical abstract
Flow of inputs, method and output, built in PowerPoint and exported. At least 1328 x 531 px (width x height), ratio about 5:2, readable small. No heading "Graphical abstract". Default PowerPoint export is 96 dpi and too small: set the slide to 5:2 and export at higher resolution, then check the pixels.

## Supplementary material
`Supplementary material for`, title, authors, affiliations, then items `Fig. S1`, `Table S1` with captions. All cited in the manuscript. Upload large data to a repository, not here.

## Before upload
Accept tracked changes, delete comments, and remove author metadata if review is anonymous (File > Info > Inspect Document, on a copy).
