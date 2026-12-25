# Rule: Scientific Visualization Protocol (Q1 / Elsevier Standards)

All figures exported by repository scripts or notebooks must follow Q1 publication standards (`src/project_pkg/utils/plots.py`):
- **Target Column Widths:** Design directly at Elsevier print widths (`90 mm` single column, `140 mm` 1.5-column, `190 mm` double column; height `<= 240 mm`).
- **No Global In-Plot Titles:** NEVER use `plt.suptitle()` or single-panel `ax.set_title()`. Place titles and methodological descriptions in the manuscript caption. Multi-panel grids may use compact lowercase panel identifiers `(a)`, `(b)`, `(c)`.
- **Legend Placement:** Legends must NEVER occlude plotted data. Place them outside the axes (`bbox_to_anchor`) or in verified open space.
- **Color Palettes** (colorblind-safe):
  - Models/methods, in this order: `#0072B2 #E69F00 #009E73 #D55E00 #CC79A7 #56B4E9 #332288 #882255 #661100 #6F4E37` (`CB_PALETTE` must match this list).
  - Observed data: `#000000`, reserved for it. Observed vs. a single estimate: `#000000` and `#D55E00`.
  - More than 6 series: add markers or line styles. More than 10: colour only the best ones and draw the rest in grey.
  - Precipitation amount: `YlGnBu`. Precipitation anomaly or bias: `BrBG` centred on zero (brown below, teal above); also mark the sign with labels or hatching, because both sides look alike in grayscale.
  - Other variables: `viridis`/`cividis`/`plasma` (sequential) and `coolwarm`/`RdBu_r` (diverging). Never `jet`.
- **Typography & Export Formats:** Use a consistent sans-serif family (`Arial`/`Helvetica`, `7.5-9.5 pt` at target width), explicit axis labels with parenthesized physical units, `pdf.fonttype = 42`, and export **600 DPI RGB LZW `.tiff`**, **vector `.pdf`**, and **300 DPI `.png`** previews.
