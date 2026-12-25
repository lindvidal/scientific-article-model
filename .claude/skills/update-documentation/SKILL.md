---
name: update-documentation
description: "Audits and synchronizes repository documentation (README.md, GEMINI.md, requirements.txt, methodology guides, notebook summaries and telemetry) and manuscript and figure QA. Use when the user invokes /update-documentation or asks to bring project documentation up to date."
---

# Documentation Synchronization (`/update-documentation`)

## When to Use

- The user invokes `/update-documentation` or asks to update project documentation.
- Code, notebooks, dependencies, manuscript sections or figures changed and the docs must follow.

## Requirements

- Python standard library. The figure audit also needs `Pillow`, and `run_notebooks.py` needs `nbformat`, `nbclient` and `ipykernel`.
- Run scripts from the repository root with the project's Python (`.venv` when it exists). `<skill-dir>` is the folder that holds this `SKILL.md`.

## Workflow

Read `.agents/rules/documentation.md` first when it exists; it prevails over this skill.

### 1. Run the automated audit

From the repository root:

```text
python <skill-dir>/scripts/audit_docs_sync.py --compile-nbs
```

The script inspects the active repository and runs each check that applies:
1. `scripts/compile_nbs.py` exists: recompiles `notebooks/*.ipynb` code cells into `docs/telemetry/nb_compiled_phase_*.txt` (only with `--compile-nbs`).
2. `requirements.txt` and a `### Dependencies` block in `README.md` exist: verifies 1-to-1 package parity.
3. `notebooks/*.ipynb` exists: verifies that every notebook is listed in `README.md` and has a `docs/summary/*_summary.txt` when that folder exists.
4. Code inventory: lists `scripts/*.py`, `src/*/utils/*.py` and `tests/test_*.py` missing from `README.md`. A warning, or an error when `.agents/rules/documentation.md` exists.
5. The project has its own manuscript validator (`.agents/skills/*/scripts/validate_manuscript.py`): runs it (with `--strict` when `.agents/rules/manuscript.json` exists), then rebuilds the submission `.docx` when a section or figure is newer, then audits the figures with `elsevier-figures`.

Use `--check-only` to report problems without writing anything (no notebook compilation, no `.docx` rebuild).

When `scripts/github_logger.py` exists, also refresh the git log export (`docs/telemetry/log_github_lastrun.csv` and `.docx`) with `python scripts/github_logger.py`. The export lists commits that already exist, so the commit that saves it appears only in the next export. Do not amend a commit to include its own log entry: amending changes the hash that was just logged.

To run the notebooks again as a check, read [notebook_runs.md](./references/notebook_runs.md) first; it uses [run_notebooks.py](./scripts/run_notebooks.py).

### 2. Synchronize dependencies

If new third-party imports were introduced in `src/` or `notebooks/`:
1. Add the package to `requirements.txt`, and to `pyproject.toml` if dependencies are declared there.
2. Mirror the exact entry in `README.md` under `### Dependencies` (when present).
3. If the project has a Colab bootstrap (for example `src/*/utils/env.py`), update its package list when needed.

### 3. Synchronize architecture and methodology

Inspect `git status --short` and the recent `git diff` across `src/`, `scripts/`, `notebooks/` and `.agents/`:
1. **Modules and scripts:** reflect new or refactored modules and CLI scripts in `GEMINI.md` and `README.md` (`Repository Structure`).
2. **Notebooks:** make the workflow descriptions in `README.md`, `docs/planning/methodological_guide.md` and `docs/summary/*_summary.txt` match the current implementation and metrics.
3. **Agent files (`.agents/rules/`, `.agents/skills/`):** keep their description in `README.md` and `GEMINI.md` current.

### 4. Synchronize manuscript, figures and literature (when present)

When a manuscript section, reference or publication figure changed:
1. **Literature catalogue (`scientific-literature-research`):** verify that every cited reference with a DOI is in APA style and synced in the literature catalogue (`docs/references/references.md` or `.txt`; if both exist, use the one named in the project's literature rule).
2. **Word red/yellow guides (`manuscript-qa`):** when `docs/manuscript/sections/highlighted/*_HIGHLIGHTED.md` exists, update the matching guide.
3. **Word budgets (`q1-article`):** after substantial edits, run `python <q1-article-dir>/scripts/manuscript_metrics.py docs/manuscript/sections` (or its `clean/` subfolder).
4. **Figure specifications (`elsevier-figures`):** after adding or regenerating figures, run `python <elsevier-figures-dir>/scripts/audit_figures.py outputs/figures/manuscript`.

### 5. Verify

Run the audit again without `--compile-nbs` and confirm zero errors. Report what was updated and what still fails. In chat tools with a `/compact` command, only the user can run it; suggest it once if the conversation is long.

## Related Skills

- `manuscript-qa`: manuscript validator.
- `elsevier-figures`: figure audit.
- `q1-article`: word budgets.
- `scientific-literature-research`: reference catalogue.
- `visual-identity`: `tokens.css` for HTML documentation.
- `commit`: saves the result.
