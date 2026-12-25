# Text Size, Regeneration and Checking of Figures

Read this when figure text is too small, when several figures must be regenerated, or when someone doubts a plotted value.

## 1. What a clean `audit_figures.py` does not prove

It checks width, height, DPI, colour mode, compression and Type 3 fonts. Check these apart, and report them apart from the PASS count:

| Item | How to check |
|---|---|
| Text size | `pdf_font_sizes.py` on the exported PDFs. A search for `fontsize=` misses inherited sizes, tick formatters and mathtext exponents |
| Palette | Compare the colour constants in the code with the project palette |
| Titles inside the figure | Search the builders for `suptitle` and `set_title` |
| Old exports | Compare the dates of the figures with those of the builders and data |
| Glyph fallback | Embedded fonts listed by `pdf_font_sizes.py`: any font besides the chosen family means a missing glyph |

## 2. Minimum text size

Use the project's floor. Without one, 7.0 pt as the hard minimum and 7.5 pt as the target work well for dense 190 mm figures. Keep no exception list: fix the figure.

1. Measure the PDFs first and keep the table as the baseline.
2. Put a guard in the shared export function. It draws the canvas (tick labels are empty before that), reads every visible `Text`, and raises an error below the floor. Count mathtext with `^` or `_` at 70% of its size.
3. On log axes, replace the default `10^n` labels, which print at about 70% of the text size: `FuncFormatter(lambda v, _: f"{v:g}")` on the major ticks and `NullFormatter` on the minor ones.
4. Set explicit sizes on labels that inherit a small default.
5. Regenerate, measure the PDFs again and look at every changed figure. Larger text breaks dense layouts.

| Symptom | Fix |
|---|---|
| Crowded category labels | One line with `rotation=35, ha="right", rotation_mode="anchor"` |
| Value label hidden by the taller neighbour bar | Anchor it at the outer edge of its own bar; keep zeros centred |
| Value label wider than its bar | Write it vertically inside the bar, on a solid box of the bar colour |
| Note or legend over data | Add headroom with the axis limits and use the emptied corner; do not trust `loc="best"` |
| Label reaching the next panel | Raise `wspace` |
| Label cut at the page edge | Widen the margins; dark pixels in the outer 3 rows or columns of the PNG show the cut |

Do not shrink text to make it fit. Shorten the label, widen the layout or split the line.

## 3. Symbols

- Readers see `≥ ≤ μ × Δ`, an en dash in numeric ranges and a true minus sign. Data keys, CSV columns and CSV values stay ASCII. Convert only the displayed string, never the key.
- `axes.unicode_minus` changes tick labels only. A number formatted in an annotation keeps the hyphen.
- Check the font for each symbol. Arial often lacks U+2082 (subscript 2) and U+207B (superscript minus), and Matplotlib then changes font silently. Write "base-2 log" or use another form.

## 4. Regenerating safely

1. Say which figures and copies will be rewritten. Builders can also update mirrored PNGs and tables.
2. Copy the current figures and builders to the project's temporary folder and hash the result tables.
3. Regenerate, then compare the hashes. A layout change must not change any table.
4. After renaming a shared constant or file, run the builders: tests often do not import them.
5. Report which figures changed and which were viewed.

## 5. Checking a plotted value

1. Find the expression in the builder: denominator, row filter and unit.
2. Read the path that the loader opens. A docstring or caption can name an old file.
3. Recompute with the project's Python, importing the loader instead of rewriting it.
4. Compare with the displayed value. Reading a bar height from the image only catches gross errors.
5. Name the denominator of each series in the axis label or legend when they differ.

A claim that a figure is "probably wrong" stays a hypothesis until step 4 is done.
