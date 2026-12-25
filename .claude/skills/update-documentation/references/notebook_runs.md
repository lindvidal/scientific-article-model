# Running Notebooks as a Check

Read this when a notebook must be run again, or when someone asks whether the notebooks still work.

## Design

Keep the pipeline in `scripts/` and `src/`. A notebook only starts the scripts and checks their outputs, so that the same code runs everywhere. Save notebooks without outputs.

## Run

A run can rewrite data, tables and figures. Start it only when the user asked for it; a question about readiness is not a request to run.

1. Check `git status` and copy to the project's temporary folder the outputs that will be rewritten.
2. Hash the result tables.
3. Run from the repository root with the project's Python (needs `nbformat`, `nbclient` and `ipykernel`):
   ```text
   python <skill-dir>/scripts/run_notebooks.py 1.1 1.2
   ```
   The executed copies go to `temp/nb_validation/`; the original notebooks do not change.
4. Require one `OK` line per notebook and exit code 0. Unchanged tables alone prove nothing: a run that never started also leaves them unchanged.
5. Compare the tables by value and read the checks printed in the executed copies. Quote counts from that output, never from memory.

## Pitfalls

- A saved notebook without outputs does not show whether it was run. Look at the dates of the outputs or run it again.
- If a notebook compares tables before and after, run a changed generator once before it. Otherwise the expected change is reported as an error.
- After a rename, run the figure notebook too: tests often do not import the figure builders.
