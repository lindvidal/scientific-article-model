---
name: elsevier-figures
description: "Applies Elsevier electronic artwork standards (90/140/190 mm widths, DPI and format rules, embedded fonts, colorblind-safe RGB palettes, no in-plot titles, visual QA). Use when creating, refactoring or auditing scientific plots, maps and diagrams."
---

# Elsevier Figure Patterns (`elsevier-figures`)

## When to Use

- Create, refactor or audit plots, maps and diagrams for a paper.
- Check exported `.tiff`, `.pdf` or `.png` files before submission.

## Requirements

- Python packages: `Pillow` (`audit_figures.py`) and `pymupdf` (`pdf_font_sizes.py`).
- Run scripts from the repository root with the project's Python (`.venv` when it exists). `<skill-dir>` is the folder that holds this `SKILL.md`.

Project rules come first: when the repository has stricter figure rules (for example `.agents/rules/visualization.md`), follow them.

Read [elsevier_specs_and_presets.md](./references/elsevier_specs_and_presets.md) for the full specification tables, Matplotlib and Seaborn presets, and multi-panel layouts.

Read [map_figures.md](./references/map_figures.md) for any map: panel layout, insets, scale bar, north arrow, region colours and legend.

Read [typography_and_regeneration.md](./references/typography_and_regeneration.md) when text is too small, when several figures must be regenerated, or to check a plotted value.

## Workflow

### 1. Size to Final Print Column Width
Design figures at their target publication dimensions rather than scaling oversized plots down later (`1 in = 25.4 mm`):
- **Single column:** `90 mm` (`3.54 in`)
- **1.5 column:** `140 mm` (`5.51 in`)
- **Double column (full page width):** `190 mm` (`7.48 in`)
- Keep minimum element width `>= 30 mm` (`1.18 in`) and maximum figure height `<= 240 mm` (`9.45 in`) so space remains for the manuscript caption.

### 2. Enforce Typography, Line Weights, and Clean Framing
- **Fonts:** Use a single standard font family across every figure in a manuscript—**Arial / Helvetica** (Elsevier default sans-serif) or **Times New Roman / Times** (serif when required by workspace or journal template).
- **Legible sizing at final print scale:** Set axis labels and panel tags `(a)`, `(b)` to **8–10 pt**, tick labels and legends to **7–9 pt**, and subscripts/annotations to **>= 6 pt**.
- **Line weights & markers:** Keep data lines and axes **>= 0.5–0.75 pt** (avoid hairlines `< 0.25 pt`); size markers (`3–5 pt`) to remain distinct after printing.
- **No global in-plot titles or embedded captions:** Never use `plt.suptitle()`, single-panel `ax.set_title()`, or figure captions inside the artwork file. Place titles and context in the manuscript caption via `q1-article`.
- **Multi-panel labels:** Use compact, consistent lowercase panel identifiers `(a)`, `(b)`, `(c)` (or canonical model names when comparing models in grids), aligned cleanly across panels.
- **Axes & legends:** Label every axis with explicit physical/SI units in square brackets (`Precipitation [mm]`), so that units are not confused with panel tags or counts in parentheses. Write degrees as a word (`Latitude [degrees]`), not as a symbol. Use the same form in every figure of the paper. Never let legends overlap data—place them outside the axes or in verified empty space.

### 3. Select Colorblind-Safe RGB Palettes
- Export in **RGB** color space (Elsevier's online standard) while avoiding hyper-saturated neon hues that shift badly during print CMYK conversion.
- **Models and methods:** use `MODEL_PALETTE` from the preset, in order (six Okabe–Ito colours, then four dark ones). Black is reserved for observed data.
- **Precipitation:** `YlGnBu` for amounts; `BrBG` centred on zero for anomalies and bias (brown below, teal above).
- **Other variables:** perceptually uniform colormaps (`viridis`, `cividis`, `plasma`) for sequential values and zero-centred diverging colormaps (`coolwarm`, `RdBu_r`) for bias/anomalies.
- With more than six series, add markers or line styles; with more than ten, colour only the best ones and draw the rest in grey.
- Pair color differences with redundant encoding (marker shapes, line styles, or hatching) so plots remain interpretable in grayscale print.

### 4. Export at Required Resolution and Format
Choose the format matching the artwork category (and honor stricter workspace export targets when defined):
- **Vector charts, graphs, diagrams:** **PDF** or **EPS** with embedded TrueType fonts (`pdf.fonttype = 42`, `ps.fonttype = 42`) or outlined text.
- **Combination art** (raster maps/halftones + vector text/overlays): **TIFF** (LZW) at **>= 500–600 DPI** (or hybrid vector PDF).
- **Halftones / photographs:** **TIFF** or high-quality **JPEG** at **>= 300 DPI**.
- **Raster-only line art:** **TIFF** at **>= 1000 DPI**.
- **Working/notebook previews:** PNG at **300 DPI** (`bbox_inches="tight"`, minimal outer whitespace).

### 5. Mandatory Technical & Visual Audit Before Finishing
- Measure the width on the saved file: `bbox_inches="tight"` changes it.
- Check that fixed axis limits still contain the data and that signs and labels are computed, not typed in.
- Report what was checked and what was not.
1. Run [audit_figures.py](./scripts/audit_figures.py) on the exported `.tiff`, `.pdf`, and `.png` files to deterministically verify pixel dimensions, column width (`90 / 140 / 190 mm`), DPI (`>= 500–600` TIFF, `>= 300` PNG), `RGB` mode, LZW compression, and absence of PDF Type 3 bitmap fonts. A clean result does not cover text size, palette, titles or old exports.
2. Run [pdf_font_sizes.py](./scripts/pdf_font_sizes.py) on the exported PDFs to measure the text sizes really written in the file: `python <skill-dir>/scripts/pdf_font_sizes.py outputs/figures/manuscript --floor 6`. Set `--floor` to the project's own minimum when it is stricter; add `--strict` to fail on any smaller text.
3. Always inspect the rendered figure directly (open the exported image or rendered page in the agent's image viewer) before completing the task:
   - Confirm zero clipped labels, overlapping tick text, occluded data points, or cramped subplots.
   - For maps, go through the checklist in `map_figures.md`.
   - Confirm text remains crisp and readable at its intended `90 / 140 / 190 mm` column width.
   - Confirm file naming (`Fig1.tiff`, `Fig1.pdf`, or repository-standard paths) and coordinate with `q1-article` for caption & alt-text synchronization.

## Related Skills

- `q1-article`: captions and alt text.
- `visual-identity`: identity colours for slides and HTML, not for journal figures; its data palettes match step 3.
