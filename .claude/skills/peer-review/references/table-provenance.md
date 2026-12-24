# Supplement table provenance and aggregate-column errors

Use when a supplement table disagrees with the text, or when a table has no generator in the repo.

## Diagnose before correcting
1. Locate the generator: `grep -rn "<table id>\|<column label>" scripts src`. No hit = hand-pasted table; treat every number as unverified.
2. Reproduce the OLD values from the data, column by column. Each wrong value usually has its own mechanism, e.g.:
   - share/percentage columns: NaN aggregates summed as zero in the numerator while the denominator keeps all rows (value deflated by ~valid/total rows);
   - mean/median columns: NaN rows dropped (mean barely moves, median shifts).
   Record each cause separately; a single blanket explanation ("NaN as zero") misleads whoever re-derives the distances.
3. Recompute the correct values from the most granular columns (per-neighbour/per-slot), not from precomputed aggregates that are NaN for filtered rows (e.g., Level 1 failures still have neighbours).
4. Cross-check against a second independent frame (e.g., ratio checkpoints) by a row-by-row join; state the scope (held-out only, etc.).
5. Check weighted region averages reproduce the ALL row; this validates arithmetic, not provenance.

## Gate for the corrected table
- Generator script writes a CSV in `docs/analysis/tables/` plus a `.meta.json` (frame counts, input SHA-256, column rules); markdown rows are rendered from the CSV.
- Not-applicable cells: NA in the CSV (column stays numeric), "—" only in markdown; never `0` (reads as "zero cases").
- Unit tests on a synthetic DataFrame (run in CI) + `@pytest.mark.integration` test on the real CSV (parquets are git-ignored); NA→"—" lives in a function separate from parquet loading.
- Caption: define the frame (n and what is excluded, and which tables use the other frame), the unit of a share's denominator (e.g., slots = 3n), what mean/median aggregate over, and the source CSV. Internal cross-checks and pipeline-version names go to an internal verification note, not the published caption.
- Do not claim how the old table was made ("typed by hand") unless verified; say "no generator in the repository; values reproduced by …" and cite the commit holding the old table.
- Independent review: recompute all rows from the parquets without importing the generator, and diff markdown vs CSV after formatting.
