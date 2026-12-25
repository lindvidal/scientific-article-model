"""Run notebooks headless and save the executed copies apart from the originals.

Usage, from the repository root with the project's Python:
    python run_notebooks.py 1.1 2.1 [--notebooks notebooks] [--out temp/nb_validation]

Each argument is the start of a notebook file name and must match exactly one file.
Prints one OK or FAIL line per notebook. Exit code: 0 all passed, 1 a notebook
failed, 2 wrong arguments or missing packages.
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path


def find_notebook(folder: Path, prefix: str) -> Path:
    """Return the only notebook in ``folder`` whose name starts with ``prefix``."""
    found = sorted(p for p in folder.glob("*.ipynb") if p.name.startswith(prefix))
    if len(found) != 1:
        raise ValueError(f"'{prefix}' matches {len(found)} notebooks in {folder}")
    return found[0]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("prefixes", nargs="+", help="start of each notebook file name")
    parser.add_argument("--notebooks", type=Path, default=Path("notebooks"))
    parser.add_argument("--out", type=Path, default=Path("temp") / "nb_validation")
    parser.add_argument("--timeout", type=int, default=1200, help="seconds allowed per cell")
    args = parser.parse_args(argv)

    try:
        paths = [find_notebook(args.notebooks, p) for p in args.prefixes]
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    if args.out.resolve() == args.notebooks.resolve():
        print("ERROR: --out must not be the notebooks folder", file=sys.stderr)
        return 2
    try:
        import nbformat
        from nbclient import NotebookClient
    except ImportError as exc:
        print(f"ERROR: {exc.name} is not installed", file=sys.stderr)
        return 2

    args.out.mkdir(parents=True, exist_ok=True)
    failed = 0
    for path in paths:
        notebook = nbformat.read(path, as_version=4)
        start = time.time()
        try:
            NotebookClient(
                notebook, timeout=args.timeout, resources={"metadata": {"path": str(path.parent)}}
            ).execute()
            print(f"[OK] {path.name} ({time.time() - start:.0f} s)", flush=True)
        except Exception as exc:  # report every notebook, then exit 1
            failed += 1
            print(f"[FAIL] {path.name} ({time.time() - start:.0f} s): {str(exc)[-1500:]}", flush=True)
        nbformat.write(notebook, args.out / path.name)
    print(f"{len(paths) - failed} of {len(paths)} notebooks passed. Executed copies: {args.out}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
