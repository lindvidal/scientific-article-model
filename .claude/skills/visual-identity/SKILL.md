---
name: visual-identity
description: "Defines the colour palette, data-chart palettes, typography (Geist, Fraunces, Geist Mono) and light and dark design tokens for HTML documentation and PowerPoint decks. Use when generating HTML pages, dashboards or .pptx presentations."
---

# Visual Identity and Design System (`visual-identity`)

## When to Use

- Generate HTML documentation, dashboards or pages.
- Create or restyle a `.pptx` presentation.

## Requirements

- Python package for slides: `python-pptx`.
- `tokens.css` loads the fonts from Google Fonts. For offline pages, remove the `@import` line and rely on the fallback fonts.

## 1. Aesthetic Direction
**Editorial Científico & Tecnológico**: Combines the rigor and clarity of modern technical documentation (`Geist`) with the warmth and editorial authority of high-contrast serif highlights (`Fraunces`), anchored by a deep slate/navy primary palette and warm terracotta/amber secondary accents.

## 2. Color Palette

### Light Mode (Default — Documentation & Standard Slides)
| Role | Token | HEX | RGB | Usage |
| :--- | :--- | :--- | :--- | :--- |
| **Primary** | `--color-primary` | `#0F172A` | `15, 23, 42` | Main headings, primary buttons, dark headers |
| **Primary Soft** | `--color-primary-soft` | `#1E293B` | `30, 41, 59` | Subheadings, secondary structural blocks |
| **Secondary (Accent)** | `--color-secondary` | `#C2410C` | `194, 65, 12` | Editorial highlights, Fraunces callouts, KPIs |
| **Secondary Soft** | `--color-secondary-soft` | `#D97706` | `217, 119, 6` | Warm highlights, chart accents, badges |
| **Tertiary (Tech/Data)** | `--color-tertiary` | `#0F766E` | `15, 118, 110` | Links, technical badges, secondary data series |
| **Background** | `--bg-page` | `#FAF9F6` | `250, 249, 246` | Warm off-white/paper canvas |
| **Surface / Card** | `--bg-surface` | `#FFFFFF` | `255, 255, 255` | Cards, tables, elevated containers |
| **Text Primary** | `--text-primary` | `#0F172A` | `15, 23, 42` | Body copy, primary labels |
| **Text Muted** | `--text-muted` | `#475569` | `71, 85, 105` | Captions, metadata, secondary text |
| **Border** | `--border-subtle` | `#E2E8F0` | `226, 232, 240` | Dividers, card borders, table rules |

### Dark Mode (Impact Slides & Dark HTML Toggle)
| Role | Token | HEX | RGB | Usage |
| :--- | :--- | :--- | :--- | :--- |
| **Primary** | `--color-primary` | `#F8FAFC` | `248, 250, 252` | Main headings, high-contrast text |
| **Secondary (Accent)** | `--color-secondary` | `#FB923C` | `251, 146, 60` | Editorial highlights, Fraunces callouts, KPIs |
| **Tertiary (Tech/Data)** | `--color-tertiary` | `#2DD4BF` | `45, 212, 191` | Links, technical badges, secondary data series |
| **Background** | `--bg-page` | `#0B1120` | `11, 17, 32` | Deep midnight slate canvas |
| **Surface / Card** | `--bg-surface` | `#1E293B` | `30, 41, 59` | Cards, elevated containers |
| **Text Primary** | `--text-primary` | `#F1F5F9` | `241, 245, 249` | Body copy |
| **Text Muted** | `--text-muted` | `#94A3B8` | `148, 163, 184` | Captions, metadata |
| **Border** | `--border-subtle` | `#334155` | `51, 65, 85` | Dividers, card borders |

### Data Palettes (charts, maps and figures)

| Use | Palette | Rule |
| :--- | :--- | :--- |
| **Precipitation amount** | `YlGnBu` | Light to dark: darker means more rain |
| **Precipitation anomaly or bias** | `BrBG` | Centred on zero: brown below, teal above. Both sides turn into similar greys in print, so also label the sign or use hatching |
| **Models, methods, regions** | 10 colours below | Use in this order |
| **Observed data** | `#000000` | Reserved; never a model colour |
| **Observed against one estimate** | `#000000` and `#D55E00` | |

Model colours, in order: `#0072B2`, `#E69F00`, `#009E73`, `#D55E00`, `#CC79A7`, `#56B4E9`, `#332288`, `#882255`, `#661100`, `#6F4E37`.

- The first six are Okabe–Ito. Colours 9 and 10 look alike, so use them only when needed.
- With more than six series, add markers or line styles. With more than ten, colour only the best ones and draw the rest in grey.
- These colours were chosen for light backgrounds. On dark backgrounds use only colours 1–6 and draw observed data in `#F8FAFC`.
- Do not use rainbow maps such as `jet`.

## 3. Typography

| Role | Web / HTML Font | PPTX Primary | PPTX Fallback | Usage |
| :--- | :--- | :--- | :--- | :--- |
| **Display / Highlight** | `Fraunces` | `Fraunces` | `Georgia` | Slide titles, H1/H2, pull quotes, KPI numbers |
| **Body / UI** | `Geist` | `Geist` | `Segoe UI` | Body text, subtitles, tables, bullet points |
| **Code / Mono** | `Geist Mono` | `Geist Mono` | `Consolas` | Code blocks, metrics, file paths, IDs |

### Typographic Rules
- Use **Fraunces** (weights `600`–`700`, optical size `opsz`) for main titles, editorial callouts, and key metrics.
- Use **Geist** (weights `400`, `500`, `600`) for all body copy, navigation, and UI elements.
- Maintain WCAG AA contrast ($\ge 4.5:1$ for body text, $\ge 3:1$ for large display text).

## 4. Assets
- **HTML/CSS**: Import [tokens.css](./assets/tokens.css) for ready-to-use CSS variables and Google Fonts imports.
- **PowerPoint (`python-pptx`)**: Import [pptx_theme.py](./assets/pptx_theme.py) for `RGBColor` constants and font helpers.

## Related Skills

- `scientific-dissemination`: content for outreach pages and slides.
- `elsevier-figures`: size, fonts and export of journal figures. The identity colours above are not used there; the data palettes are the same in both skills.
