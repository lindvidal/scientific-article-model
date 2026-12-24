"""Measure the real text sizes in exported figure PDFs.

``audit_figures.py`` checks width, DPI, colour mode and compression but does not
measure text. This script reads every text span of every ``*.pdf`` with PyMuPDF
(the size actually written in the PDF, so mathtext superscripts and inherited
default sizes are included) and reports, per file: page width (mm), minimum size
(pt), share of characters below 6 pt and below the floor, embedded fonts, and
sample spans below the floor.

There is deliberately NO exception list: with ``--strict`` any visible text span
below ``--floor`` fails the audit (exit code 1). Fix the figure instead (e.g.
plain tick labels instead of ``10^n`` mathtext on log axes).

Measurement rule (identical to the reviewer's original audit, 2026-12-20): a span
counts if its stripped text is non-empty; its size is rounded to 0.1 pt; shares
are weighted by character count.

Usage:
    python pdf_font_sizes.py [--floor 7.0] [--strict] [PATH ...]
PATH may be PDF files or directories (default: outputs/figures/manuscript).
Requires ``pymupdf``.
"""

from __future__ import annotations

import argparse
import collections
import sys
from pathlib import Path

DEFAULT_DIR = Path("outputs") / "figures" / "manuscript"  # relative to the repository root
DEFAULT_FLOOR = 7.0  # pt; use the project's own floor when it defines one


def measure_pdf(path: Path) -> dict:
    """Return width_mm, size histogram (chars per 0.1 pt), fonts and spans per size."""
    import pymupdf as fitz

    sizes: collections.Counter = collections.Counter()
    spans: dict[float, list[str]] = collections.defaultdict(list)
    fonts: set[str] = set()
    width_mm = 0.0
    with fitz.open(path) as doc:
        for page in doc:
            width_mm = page.rect.width * 25.4 / 72
            for block in page.get_text("dict")["blocks"]:
                for line in block.get("lines", []):
                    for span in line["spans"]:
                        text = span["text"].strip()
                        if not text:
                            continue
                        size = round(span["size"], 1)
                        sizes[size] += len(text)
                        spans[size].append(text[:18])
                        fonts.add(span["font"])
    return {"width_mm": width_mm, "sizes": sizes, "spans": spans, "fonts": fonts}


def _collect(paths: list[Path]) -> list[Path]:
    out: list[Path] = []
    for p in paths:
        out.extend(sorted(p.glob("*.pdf")) if p.is_dir() else [p])
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("paths", nargs="*", type=Path, default=[DEFAULT_DIR])
    ap.add_argument("--floor", type=float, default=DEFAULT_FLOOR, help="minimum text size in pt")
    ap.add_argument("--strict", action="store_true", help="exit 1 if any text span is below --floor")
    args = ap.parse_args(argv)

    try:
        import pymupdf  # noqa: F401
    except ImportError:
        print("ERROR: pymupdf is not installed (pip install pymupdf).", file=sys.stderr)
        return 2

    pdfs = _collect(args.paths)
    if not pdfs:
        print("ERROR: no PDF found in " + ", ".join(map(str, args.paths)), file=sys.stderr)
        return 2

    failing = []
    for pdf in pdfs:
        m = measure_pdf(pdf)
        sizes = m["sizes"]
        total = max(sum(sizes.values()), 1)
        lt6 = sum(v for k, v in sizes.items() if k < 6.0)
        below = sum(v for k, v in sizes.items() if k < args.floor)
        min_size = min(sizes) if sizes else None
        status = "FAIL" if below else "PASS"
        print(
            f"[{status}] {pdf.name:55s} w={m['width_mm']:.0f}mm min={min_size}pt "
            f"<6pt={100 * lt6 / total:.0f}% <{args.floor:g}pt={100 * below / total:.0f}% "
            f"fonts={sorted(m['fonts'])}"
        )
        if below:
            failing.append(pdf.name)
            examples = [(k, t) for k in sorted(m["spans"]) if k < args.floor for t in m["spans"][k]]
            print(f"    below {args.floor:g} pt (first 8):", examples[:8])

    print(f"\nMeasured {len(pdfs)} PDF(s); {len(failing)} with text below {args.floor:g} pt.")
    return 1 if (args.strict and failing) else 0


if __name__ == "__main__":
    raise SystemExit(main())
